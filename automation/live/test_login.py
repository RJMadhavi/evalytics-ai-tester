"""Run only through the manual workflow. Never retain browser artifacts."""
import os
from pathlib import Path

import pytest
from pytest_bdd import given, scenario, then, when

from common.configuration import load_tenant_profile
from common.preflight import ROOT, blockers, input_values
from live.session import Session
from live.catalog import SUBJECT, BATCH, SUITES
from ui.pages.creation_page import CreationPage

FEATURE = str(Path(__file__).parents[1] / "bdd/features/live_login.feature")


@scenario(FEATURE,
          "Owner signs in and reaches the academy dashboard")
def test_owner_login():
    pass


@scenario(FEATURE, "Inspect the new subject form without saving")
def test_subject_form():
    pass


@scenario(FEATURE, "Inspect batch management without creating a batch")
def test_batch_page():
    pass


@pytest.fixture(scope="module")
def session(request, playwright):
    selected = SUITES[os.environ.get("EVA_SUITE", "Login")]
    if tuple(item.nodeid for item in request.session.items) != selected:
        pytest.fail("Unexpected live selection")

    def check():
        if any(blockers(node) for node in selected):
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


@given("the shared owner login succeeded")
def signed_in(session):
    assert session.authenticated and not session.stopped


@when("the owner opens the new subject page")
def open_subject(session):
    session.inspect(SUBJECT)


@then("the subject fields and save control are available")
def subject_controls(session):
    CreationPage(session.page).verify_subject_form()


@when("the owner opens batch management")
def open_batches(session):
    session.inspect(BATCH)


@then("New Batch is available")
def batch_controls(session):
    CreationPage(session.page).verify_batch_page()
