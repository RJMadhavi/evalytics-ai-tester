"""Browser-test safety gates. UI tests are disabled unless explicitly enabled."""

import datetime
import json
import os
import pathlib
import warnings
from urllib.parse import urlsplit

import pytest

from common.guardrails import (
    GuardrailError,
    Throttle,
    load_allowed_hosts,
    kill_switch_active,
    redact_sensitive,
    require_host_allowed,
    require_https,
    safe_url,
    tracker_hosts,
    write_allowed,
)

ROOT = pathlib.Path(__file__).resolve().parents[2]
ALLOWED = load_allowed_hosts()
try:
    REQUESTED_INTERVAL = float(os.environ.get("EVA_MIN_INTERVAL", "2.0"))
except ValueError as exc:
    raise pytest.UsageError("EVA_MIN_INTERVAL must be a number of seconds.") from exc
THROTTLE = Throttle(REQUESTED_INTERVAL)
RUN = {"versions": set(), "seen_hosts": set(), "blocked": []}


def pytest_configure(config):
    """Reject parallel workers so the suite stays sequential and single-browser."""
    if os.environ.get("PYTEST_XDIST_WORKER") or os.environ.get("PYTEST_XDIST_WORKER_COUNT"):
        raise pytest.UsageError("Parallel pytest workers are disabled for Evalytics. Run tests sequentially.")
    if config.pluginmanager.hasplugin("xdist"):
        try:
            workers = config.getoption("numprocesses")
        except (ValueError, AttributeError):
            workers = 0
        if workers not in (0, None, "0"):
            raise pytest.UsageError("Parallel pytest workers are disabled for Evalytics. Do not use pytest -n.")


@pytest.fixture(scope="session")
def base_url():
    """No default target: live tests require an explicit two-part opt-in."""
    if os.environ.get("EVA_LIVE_TESTS_ENABLED") != "1":
        pytest.skip("Live Evalytics tests are disabled. No application URL was contacted.")
    target = os.environ.get("EVA_BASE_URL", "").strip()
    if not target:
        raise pytest.UsageError("EVA_BASE_URL is required when EVA_LIVE_TESTS_ENABLED=1.")
    require_https(target)
    require_host_allowed(target, ALLOWED)
    return target.rstrip("/")


@pytest.fixture
def run_notes():
    return RUN


@pytest.fixture
def seen_hosts():
    return set()


@pytest.fixture
def console_errors(page):
    errors = []
    page.on("pageerror", lambda error: errors.append(f"pageerror: {error}"))
    page.on("console", lambda message: errors.append(f"console: {message.text}") if message.type == "error" else None)
    return errors


@pytest.fixture(autouse=True)
def guardrails(request, context, base_url, seen_hosts):
    if kill_switch_active():
        pytest.exit("Kill switch is on (EVA_KILL=1 or .local/KILL). Stopping.", returncode=2)

    require_https(base_url)
    require_host_allowed(base_url, ALLOWED)

    marked_for_writes = request.node.get_closest_marker("writes_ok") is not None
    allow_writes = marked_for_writes and os.environ.get("EVA_ALLOW_WRITES") == "1"
    blocked_writes = []
    blocked_off_host = []
    blocked_navigations = []

    def handler(route):
        req = route.request
        parsed = urlsplit(req.url)
        host = (parsed.hostname or "").lower()
        seen_hosts.add(host)
        safe_request_url = safe_url(req.url)

        # The tenant allow-list applies to every request, not just top-level pages.
        if host not in ALLOWED:
            blocked_off_host.append(safe_request_url)
            if req.resource_type == "document":
                blocked_navigations.append(safe_request_url)
            route.abort()
            return

        if not write_allowed(req.method, allow_writes):
            blocked_writes.append(f"{req.method} {safe_request_url}")
            route.abort()
            return

        if req.resource_type == "document":
            THROTTLE.wait()
        route.continue_()

    context.route("**/*", handler)
    yield

    RUN["seen_hosts"] |= seen_hosts
    RUN["blocked"].extend(blocked_writes + [f"OFF_HOST {url}" for url in blocked_off_host])
    if blocked_writes:
        warnings.warn(f"Blocked {len(blocked_writes)} write request(s).")
    if blocked_off_host:
        warnings.warn(f"Blocked {len(blocked_off_host)} request(s) to hosts outside the exact tenant allow-list.")
    if blocked_navigations:
        pytest.fail(f"Navigation outside the tenant allow-list was blocked: {blocked_navigations[:3]}")


def pytest_sessionfinish(session, exitstatus):
    if not RUN["versions"] and not RUN["seen_hosts"] and not RUN["blocked"]:
        return
    try:
        output_dir = ROOT / "reports" / "runs" / datetime.date.today().isoformat()
        output_dir.mkdir(parents=True, exist_ok=True)
        summary = {
            "date": datetime.date.today().isoformat(),
            "sut_versions_seen": sorted(RUN["versions"]),
            "hosts_seen": sorted(RUN["seen_hosts"]),
            "known_tracker_hosts": tracker_hosts(RUN["seen_hosts"]),
            "blocked_requests": RUN["blocked"],
            "exit_status": int(exitstatus),
        }
        safe_summary = redact_sensitive(summary)
        (output_dir / "ui-summary.json").write_text(json.dumps(safe_summary, indent=2), encoding="utf-8")
    except OSError:
        pass
