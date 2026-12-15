"""Shared, fail-closed safety rules for Evalytics automation."""
import json
import os
import pathlib
import re
import time
from collections.abc import Mapping
from urllib.parse import urlparse, urlsplit, urlunsplit

SAFE_METHODS = frozenset({"GET", "HEAD", "OPTIONS"})
KILL_FILE = pathlib.Path(".local/KILL")
_HOST = re.compile(r"^(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$")
SENSITIVE_KEY = re.compile(r"(password|passwd|token|secret|authorization|api[_-]?key|client[_-]?secret)", re.IGNORECASE)

KNOWN_TRACKERS = (
    "google-analytics.com", "googletagmanager.com", "doubleclick.net",
    "facebook.net", "facebook.com", "connect.facebook.net", "hotjar.com",
    "clarity.ms", "mixpanel.com", "segment.com", "segment.io", "fullstory.com",
    "amplitude.com", "heap.io", "intercom.io", "sentry.io",
)


class GuardrailError(RuntimeError):
    """Raised when an automation action would break a safety rule."""


def parse_hosts(hosts=None):
    """Normalize an explicit list of exact hostnames; never add defaults."""
    if hosts is None:
        return ()
    values = hosts.split(",") if isinstance(hosts, str) else list(hosts)
    result = []
    for value in values:
        host = str(value).strip().lower().rstrip(".")
        if not host:
            continue
        if not _HOST.fullmatch(host):
            raise GuardrailError(f"Invalid exact hostname in allow-list: {value!r}")
        if host not in result:
            result.append(host)
    return tuple(result)


def load_allowed_hosts(path=None):
    """Load exact hosts from the checked-in JSON allow-list."""
    config = pathlib.Path(path) if path else (
        pathlib.Path(__file__).resolve().parents[1] / "config" / "allowed-hosts.json"
    )
    try:
        data = json.loads(config.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise GuardrailError(f"Cannot read host allow-list: {config}") from exc
    hosts = data.get("hosts") if isinstance(data, dict) else None
    if not isinstance(hosts, list):
        raise GuardrailError("Host allow-list must contain a 'hosts' array")
    parsed = parse_hosts(hosts)
    if not parsed:
        raise GuardrailError("Host allow-list is empty; refusing all browser targets")
    if any(host == "evalytics.in" or not host.endswith(".evalytics.in") for host in parsed):
        raise GuardrailError("Only exact Evalytics tenant subdomains may appear in the host allow-list")
    return parsed


def host_allowed(url, hosts):
    parsed = urlparse(str(url))
    host = (parsed.hostname or "").lower()
    try:
        valid_port = parsed.port in (None, 443)
    except ValueError:
        valid_port = False
    return (
        parsed.scheme.lower() == "https"
        and host in hosts
        and parsed.username is None
        and parsed.password is None
        and valid_port
    )


def require_host_allowed(url, hosts):
    if not host_allowed(url, hosts):
        allowed = ", ".join(hosts) or "<none>"
        raise GuardrailError(f"Target is not an allowed HTTPS origin: {safe_url(url)} (allowed hosts: {allowed})")


def safe_url(url):
    """Remove user-info, query strings and fragments before reporting a URL."""
    try:
        parsed = urlsplit(str(url))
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
    environ = os.environ if environ is None else environ
    path = KILL_FILE if path is None else pathlib.Path(path)
    return environ.get("EVA_KILL", "") == "1" or path.exists()


def write_allowed(
    method,
    *,
    allow_login_submit=False,
    request_path=None,
    allowed_login_path=None,
):
    """Allow safe methods, or one explicitly configured login POST only.

    The login path must be established and supplied exactly; a test marker alone
    never grants general POST, PUT, PATCH, or DELETE permission.
    """
    method = str(method).upper()
    if method in SAFE_METHODS:
        return True
    if method != "POST" or not allow_login_submit:
        return False
    if not isinstance(allowed_login_path, str) or not allowed_login_path.startswith("/"):
        return False
    if allowed_login_path.startswith("//") or any(char in allowed_login_path for char in "?#"):
        return False
    if any(segment == ".." for segment in allowed_login_path.split("/")):
        return False
    return bool(request_path) and request_path == allowed_login_path


def tracker_hosts(hosts):
    found = []
    for host in sorted(hosts):
        host = host.lower()
        if any(host == tracker or host.endswith("." + tracker) for tracker in KNOWN_TRACKERS):
            found.append(host)
    return found


class Throttle:
    """Ensure a minimum interval between selected automation actions."""
    def __init__(self, min_interval=1.0, clock=time.monotonic, sleep=time.sleep):
        requested_interval = float(min_interval)
        if requested_interval < 0:
            raise ValueError("min_interval cannot be negative")
        self.min_interval = max(2.0, requested_interval)
        self._clock, self._sleep, self._last = clock, sleep, None

    def wait(self):
        now = self._clock()
        if self._last is not None:
            gap = self.min_interval - (now - self._last)
            if gap > 0:
                self._sleep(gap)
                now = self._clock()
        self._last = now


_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
_SUBDOMAIN = re.compile(r"^[a-z0-9-]+$")


def academy_form_problems(name, subdomain, your_name, email, password, confirm):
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
    problems = academy_form_problems(*fields)
    if not problems:
        raise GuardrailError("Refusing to submit: the form looks valid and could create a real academy.")
    return problems
