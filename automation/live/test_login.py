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


@scenario(FEATURE, "Inspect owner dashboard navigation destinations")
def test_owner_links():
    pass


@scenario(FEATURE, "Prepare a named subject without saving")
def test_subject_draft():
    pass


@scenario(FEATURE, "Inspect the batch creation form without submitting")
def test_batch_form():
    pass


@then("dashboard markup links to Academy Settings, Subjects and Batches")
def owner_links(session):
    session.dashboard.menus.verify_owner_destinations(session.origin)


@when("the owner fills a synthetic subject draft with two topics", target_fixture="draft")
def fill_draft(session):
    from uuid import uuid4

    values = (f"QA_Physics_{uuid4().hex[:8]}", "QA_Practice", ("Motion", "Energy"))
    CreationPage(session.page).fill_subject_draft(*values)
    return values


@then("the form retains the draft and targets the subject creation path")
def verify_draft(session, draft):
    CreationPage(session.page).verify_subject_draft(session.origin, *draft)


@then("the page contains a batch creation form with a name field")
def batch_form(session):
    CreationPage(session.page).verify_batch_form(session.origin)


@scenario(FEATURE, "Draft a manual multiple choice question")
def test_question_draft():
    pass


@scenario(FEATURE, "Select exactly one correct answer in a draft")
def test_correct_answer():
    pass


@scenario(FEATURE, "Choose difficulty and section in a draft")
def test_question_metadata():
    pass


@when("the owner opens the synthetic subject question editor")
def open_question(session):
    session.open_question_editor()


@when("fills a synthetic question and four distinct options")
def fill_question(session):
    session.editor.fill()


@then("the editor retains the question and ordered options without saving")
def verify_question(session):
    session.editor.verify_draft()


@given("the synthetic question draft is open")
def draft_open(session):
    session.check()
    assert session.authenticated and not session.stopped
    session.editor.verify_draft()


@when("the owner selects the correct answer after changing the selection")
def select_answer(session):
    session.editor.choose_correct()


@then("only the correct option is selected")
def verify_answer(session):
    session.editor.verify_answer()


@when("the owner cycles through the difficulty levels and selects the synthetic section")
def select_metadata(session):
    session.editor.choose_metadata()


@then("the section, difficulty and correct answer remain selected in the draft")
def verify_metadata(session):
    session.editor.verify_metadata()
