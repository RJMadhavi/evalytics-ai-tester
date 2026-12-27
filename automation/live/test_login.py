"""Run only through the manual workflow. Never retain browser artifacts."""
import os
from pathlib import Path

import pytest
from pytest_bdd import given, scenario, then, when

from common.configuration import load_tenant_profile
from common.preflight import ROOT, blockers, input_values
from live.session import Session


@scenario(str(Path(__file__).parents[1] / "bdd/features/live_login.feature"),
          "Owner signs in and reaches the academy dashboard")
def test_owner_login():
    pass


@pytest.fixture
def session(request, playwright):
    def check():
        if blockers(request.node.nodeid):
            raise RuntimeError("Live preflight blocked")

    check()
    engine = os.environ["EVA_BROWSER"]
    if engine not in ("chromium", "firefox", "webkit"):
        pytest.fail("Unsupported browser")
    origin = input_values(os.environ, ROOT)["EVALYTICS_BASE_URL"]
    with getattr(playwright, engine).launch() as browser:
        context = browser.new_context(java_script_enabled=False, service_workers="block",
                                      accept_downloads=False)
        try:
            yield Session(context.new_page(), origin, check)
        finally:
            context.close()


@given("the approved academy login form is ready")
def ready(session):
    session.open()


@when("the synthetic owner submits the credentials once")
def submit(session):
    values = input_values(os.environ, ROOT)
    session.submit(values["EVALYTICS_USERNAME"], values["EVALYTICS_PASSWORD"])


@then("the login redirects to the expected academy teacher dashboard")
def landing(session):
    profile = load_tenant_profile(ROOT / "automation/config/tenant_profiles/functional.toml",
                                  ("madhavis-academy.evalytics.in",))
    session.verify(profile.academy_name)
