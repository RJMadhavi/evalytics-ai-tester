"""Fail-closed browser setup for approved Evalytics tenant testing."""
import datetime
import json
import os
import pathlib
import warnings
from urllib.parse import urlparse

import pytest

from common.preflight import blockers, input_values
from common.authorization import require_authorization
from common.live_safety import live_window_problems
from common.configuration import load_tenant_profile
from common.guardrails import (
    GuardrailError,
    Throttle,
    kill_switch_active,
    load_allowed_hosts,
    redact_sensitive,
    host_allowed,
    require_host_allowed,
    tracker_hosts,
    write_allowed,
)

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPO_ROOT = ROOT.parent
AUTH = REPO_ROOT / "docs" / "governance" / "AUTHORIZATION.md"
PROFILE = ROOT / "config" / "tenant_profiles" / "functional.toml"
ALLOWED = load_allowed_hosts(ROOT / "config" / "allowed-hosts.json")
RUN = {"versions": set(), "seen_hosts": set(), "blocked": []}


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_setup(item):
    # Before session fixtures, including Playwright and secret lookup.
    if os.environ.get("EVA_LIVE_TESTS_ENABLED") == "1" and blockers(item.nodeid):
        pytest.exit("Live case blocked by pilot preflight", returncode=2)


def pytest_addoption(parser):
    parser.addoption("--eva-action-delay-ms", action="store", type=int, default=500)


@pytest.fixture(scope="session")
def tenant_profile():
    return load_tenant_profile(PROFILE, ALLOWED)


@pytest.fixture(scope="session")
def base_url(tenant_profile):
    if os.environ.get("EVA_LIVE_TESTS_ENABLED") != "1":
        pytest.skip("Live Evalytics tests are disabled. No application URL was contacted.")
    preflight = live_window_problems()
    if preflight:
        raise pytest.UsageError("Live execution preflight blocked:\\n- " + "\\n- ".join(preflight))
    if kill_switch_active():
        pytest.exit("Kill switch is on. Stopping before browser setup.", returncode=2)
    configured_base_url = input_values(os.environ, REPO_ROOT)["EVALYTICS_BASE_URL"]
    if configured_base_url != tenant_profile.base_url:
        raise pytest.UsageError(
            "EVALYTICS_BASE_URL does not match the canonical origin in the approved tenant profile"
        )
    require_host_allowed(configured_base_url, ALLOWED)
    try:
        require_authorization(
            AUTH, configured_base_url, ["Automated UI testing"], allowed_hosts=ALLOWED
        )
    except GuardrailError as exc:
        raise pytest.UsageError(str(exc)) from exc
    return configured_base_url


@pytest.fixture(scope="session")
def navigation_throttle():
    """Share the navigation interval across all scenarios in this pytest session."""
    return Throttle(max(2.0, float(os.environ.get("EVA_MIN_INTERVAL", "2.0"))))


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args, request):
    delay = request.config.getoption("--eva-action-delay-ms")
    if delay < 0:
        raise pytest.UsageError("--eva-action-delay-ms cannot be negative")
    args = dict(browser_type_launch_args)
    args["slow_mo"] = max(500, delay)
    return args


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
    page.on(
        "console",
        lambda message: errors.append(f"console: {message.text}")
        if message.type == "error"
        else None,
    )
    return errors


@pytest.fixture(autouse=True)
def guardrails(request, base_url, context, page, seen_hosts, navigation_throttle):
    if kill_switch_active():
        pytest.exit("Kill switch is on. Stopping.", returncode=2)
    if request.node.get_closest_marker("client_validation") is not None:
        pytest.skip("TC0106 input-validation automation is preparation-only: owner authorization classifies input-validation security checks as manual-only.")
    if blockers(request.node.nodeid):
        pytest.exit("Pilot checks failed before case", returncode=2)
    page.set_default_navigation_timeout(5000)
    login_submit = request.node.get_closest_marker("login_submit_ok") is not None
    auth_negative = request.node.get_closest_marker("auth_negative") is not None
    unregistered_identity = request.node.get_closest_marker("unregistered_identity") is not None
    if (auth_negative or unregistered_identity) and not login_submit:
        raise pytest.UsageError(
            "Negative authentication scenarios must declare login_submit_ok and pass the applicable authorization checks."
        )
    scopes = ["Automated UI testing"]
    if login_submit:
        scopes.append("Functional and exploratory testing")
    if auth_negative:
        scopes.append("Security testing, authentication and lockout")
    if unregistered_identity:
        scopes.append("Security testing, authentication and account enumeration")
    if request.node.get_closest_marker("academy_registration") is not None:
        scopes.append("Academy registration")
    try:
        require_authorization(AUTH, base_url, scopes, allowed_hosts=ALLOWED)
    except GuardrailError as exc:
        raise pytest.UsageError(str(exc)) from exc

    blocked = []

    def stop_on_server_error(response):
        parsed_response = urlparse(response.url)
        if (parsed_response.hostname or "").lower() in ALLOWED and 500 <= response.status < 600:
            pytest.exit("HTTP 5xx response from the approved tenant; stopping immediately.", returncode=2)

    page.on("response", stop_on_server_error)

    def handler(route):
        req = route.request
        parsed = urlparse(req.url)
        host = (parsed.hostname or "").lower()
        seen_hosts.add(host)
        reason = None
        if not host_allowed(req.url, ALLOWED):
            reason = "origin-not-allow-listed"
        elif not write_allowed(
            req.method,
            allow_login_submit=login_submit,
            request_path=parsed.path,
            allowed_login_path=os.environ.get("EVA_LOGIN_POST_PATH"),
        ):
            reason = "write-method-not-authorized"
        if reason:
            blocked.append(
                {
                    "method": req.method,
                    "host": host,
                    "resource_type": req.resource_type,
                    "reason": reason,
                }
            )
            route.abort()
            return
        if req.resource_type == "document":
            navigation_throttle.wait()
        if blockers(request.node.nodeid):
            route.abort()
            pytest.exit("Pilot checks failed before request", returncode=2)
        route.continue_()

    context.route("**/*", handler)
    yield
    RUN["seen_hosts"] |= seen_hosts
    RUN["blocked"].extend(blocked)
    if blocked:
        warnings.warn(
            f"Blocked {len(blocked)} request(s); summary omits paths and credentials."
        )
        pytest.fail(f"Safety guardrails blocked {len(blocked)} request(s).")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.failed and "Timeout" in str(report.longrepr):
        pytest.exit("Browser timeout observed; stopping the live session under the 5-second stop rule.", returncode=2)


def pytest_sessionstart(session):
    if os.environ.get("PYTEST_XDIST_WORKER") or os.environ.get("PYTEST_XDIST_WORKER_COUNT"):
        raise pytest.UsageError("Parallel browser execution is disabled.")
    if session.config.pluginmanager.hasplugin("xdist"):
        try:
            workers = session.config.getoption("numprocesses")
        except (ValueError, AttributeError):
            workers = 0
        if workers not in (0, None, "0"):
            raise pytest.UsageError("Parallel browser execution is disabled.")


def pytest_sessionfinish(session, exitstatus):
    if not RUN["versions"] and not RUN["seen_hosts"] and not RUN["blocked"]:
        return
    try:
        out = ROOT / "reports" / "runs" / datetime.date.today().isoformat()
        out.mkdir(parents=True, exist_ok=True)
        data = {
            "date": datetime.date.today().isoformat(),
            "sut_versions_seen": sorted(RUN["versions"]),
            "hosts_contacted": sorted(RUN["seen_hosts"]),
            "known_tracker_hosts": tracker_hosts(RUN["seen_hosts"]),
            "blocked_requests": RUN["blocked"],
            "exit_status": int(exitstatus),
        }
        (out / "ui-summary.json").write_text(
            json.dumps(redact_sensitive(data), indent=2), encoding="utf-8"
        )
    except OSError:
        pass
