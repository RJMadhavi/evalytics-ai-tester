"""Shared, network-free safety rules for Evalytics automation."""

import json
import os
import pathlib
import re
import time
from collections.abc import Mapping
from urllib.parse import urlsplit, urlunsplit

SAFE_METHODS = frozenset({"GET", "HEAD", "OPTIONS"})
KILL_FILE = pathlib.Path(".local/KILL")
DEFAULT_HOSTS_FILE = pathlib.Path(__file__).resolve().parents[1] / "config" / "allowed-hosts.json"
SENSITIVE_KEY = re.compile(
    r"(password|passwd|token|secret|authorization|api[_-]?key|client[_-]?secret)",
    re.IGNORECASE,
)


class GuardrailError(RuntimeError):
    """Raised when an automation safety rule would be broken."""


def load_allowed_hosts(path=None):
    """Load exact tenant hostnames from the repository-controlled JSON file.

    Environment variables cannot add hosts. This prevents a workflow variable
    from silently expanding the permitted application scope.
    """
    config_path = pathlib.Path(path) if path is not None else DEFAULT_HOSTS_FILE
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise GuardrailError(f"Cannot read the approved-host configuration: {config_path}") from exc

    hosts = config.get("hosts") if isinstance(config, dict) else None
    if not isinstance(hosts, list) or not hosts:
        raise GuardrailError("The approved-host configuration must contain a non-empty 'hosts' list.")

    validated = []
    for host in hosts:
        if not isinstance(host, str):
            raise GuardrailError("Every approved host must be a string.")
        normalized = host.strip().lower()
        if (
            not normalized
            or normalized != host
            or "*" in normalized
            or "/" in normalized
            or ":" in normalized
            or normalized == "evalytics.in"
            or not normalized.endswith(".evalytics.in")
        ):
            raise GuardrailError(f"Invalid approved tenant hostname: {host!r}")
        validated.append(normalized)

    return tuple(dict.fromkeys(validated))


def parse_hosts(extra=None):
    """Compatibility wrapper; host additions through environment are disabled."""
    if extra:
        raise GuardrailError("EVA_ALLOWED_HOSTS overrides are disabled; edit the reviewed JSON allow-list.")
    return load_allowed_hosts()


def host_allowed(url, hosts):
    """Return True only when the URL hostname exactly matches an allowed host."""
    try:
        host = (urlsplit(url).hostname or "").lower()
    except ValueError:
        return False
    return bool(host) and host in hosts


def require_host_allowed(url, hosts):
    if not host_allowed(url, hosts):
        raise GuardrailError(f"Host is not on the exact tenant allow-list: {safe_url(url)}")


def require_https(url):
    try:
        parsed = urlsplit(url)
    except ValueError as exc:
        raise GuardrailError("The target URL is invalid.") from exc
    if parsed.scheme.lower() != "https" or not parsed.hostname:
        raise GuardrailError("The target must be a valid HTTPS URL.")


def safe_url(url):
    """Remove credentials, query parameters, and fragments before reporting a URL."""
    try:
        parsed = urlsplit(url)
        host = parsed.hostname or ""
        if parsed.port:
            host = f"{host}:{parsed.port}"
        return urlunsplit((parsed.scheme, host, parsed.path, "", ""))
    except ValueError:
        return "[invalid-url]"


def redact_sensitive(value):
    """Recursively redact values stored under credential-like dictionary keys."""
    if isinstance(value, Mapping):
        return {
            key: "[REDACTED]" if SENSITIVE_KEY.search(str(key)) else redact_sensitive(item)
            for key, item in value.items()
        }
    if isinstance(value, list):
        return [redact_sensitive(item) for item in value]
    if isinstance(value, tuple):
        return tuple(redact_sensitive(item) for item in value)
    return value


def kill_switch_active(environ=None, path=None):
    """True if EVA_KILL=1 is set or the local .local/KILL file exists."""
    environ = os.environ if environ is None else environ
    kill_path = KILL_FILE if path is None else pathlib.Path(path)
    return environ.get("EVA_KILL", "") == "1" or kill_path.exists()


def write_allowed(method, allow_writes):
    """Permit safe methods; writes require both a test marker and explicit opt-in."""
    return method.upper() in SAFE_METHODS or bool(allow_writes)


def tracker_hosts(hosts):
    known = (
        "google-analytics.com", "googletagmanager.com", "doubleclick.net",
        "facebook.net", "facebook.com", "connect.facebook.net", "hotjar.com",
        "clarity.ms", "mixpanel.com", "segment.com", "segment.io", "fullstory.com",
        "amplitude.com", "heap.io", "intercom.io", "sentry.io",
    )
    found = []
    for host in sorted(hosts):
        normalized = host.lower()
        if any(normalized == item or normalized.endswith("." + item) for item in known):
            found.append(normalized)
    return found


class Throttle:
    """Ensure a minimum number of seconds between guarded page navigations."""

    def __init__(self, min_interval=2.0, clock=time.monotonic, sleep=time.sleep):
        self.min_interval = max(2.0, float(min_interval))
        self._clock = clock
        self._sleep = sleep
        self._last = None

    def wait(self):
        now = self._clock()
        if self._last is not None:
            gap = self.min_interval - (now - self._last)
            if gap > 0:
                self._sleep(gap)
                now = self._clock()
        self._last = now


_EMAIL = re.compile(r"^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$")
_SUBDOMAIN = re.compile(r"^[a-z0-9-]+$")


def academy_form_problems(name, subdomain, your_name, email, password, confirm):
    """Return reasons a create-academy form should be rejected."""
    problems = []
    if not name.strip():
        problems.append("academy name is empty")
    if not subdomain or not _SUBDOMAIN.match(subdomain):
        problems.append("subdomain is empty or has characters other than a-z, 0-9 and hyphen")
    if not your_name.strip():
        problems.append("your name is empty")
    if not _EMAIL.match(email or ""):
        problems.append("email is not a valid address")
    if not password:
        problems.append("password is empty")
    if password != confirm:
        problems.append("password and confirmation differ")
    return problems


def require_invalid_academy_form(*fields):
    """Refuse to submit a negative test if the form looks valid."""
    problems = academy_form_problems(*fields)
    if not problems:
        raise GuardrailError("Refusing to submit: the form looks valid and could create a real academy.")
    return problems
