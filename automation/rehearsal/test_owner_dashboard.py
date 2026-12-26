"""One offline scenario mapping for EVA-TC0101."""
from pathlib import Path

import pytest
from pytest_bdd import given, scenario, then, when

from rehearsal.site import Academy, LocalSession, ORIGIN
from ui.pages.login_page import LoginPage

FEATURE = Path(__file__).parents[1] / "bdd/features/owner_dashboard.feature"


@pytest.mark.usefixtures("academy")
@scenario(str(FEATURE), "Owner reaches the current academy dashboard")
def test_owner_dashboard():
    pass


@pytest.fixture(params=["populated", "empty", "no-enrollment"])
def academy(request):
    academy = Academy()
    if request.param == "empty":
        academy.records = {label: [] for label in academy.records}
    elif request.param == "no-enrollment":
        academy.records["Students Enrolled"] = []
        academy.records["Students Tested"] = []
    return academy


@given("an owner associated with the academy opens its login page", target_fixture="session")
def open_login(isolated_page, academy):
    session = LocalSession(academy)
    isolated_page.context.route("**/*", session.handle)
    login = LoginPage(isolated_page)
    login.open(ORIGIN)
    login.assert_login_form_displayed()
    login.assert_owner_form()
    return session


@when("the owner signs in once with valid credentials")
def sign_in(isolated_page, academy):
    responses = []
    isolated_page.on("response", lambda r: responses.append((r.request.method, r.url, r.status)))
    with isolated_page.expect_response(ORIGIN + "/teacher/dashboard") as landing:
        LoginPage(isolated_page).submit(email=academy.owner, password=academy.password)
    response = landing.value
    assert response.status == 200 and response.request.method == "GET"
    assert responses == [
        ("POST", ORIGIN + "/login", 302),
        ("GET", ORIGIN + "/teacher/dashboard", 200),
    ]


@then("the authenticated dashboard belongs to that academy")
def check_dashboard(dashboard, academy, session):
    dashboard.verify_identity(ORIGIN, academy.key, academy.name, academy.display_name)
    assert session.authenticated
    assert session.events == [
        ("GET", ORIGIN + "/login"),
        ("POST", ORIGIN + "/login"),
        ("GET", ORIGIN + "/teacher/dashboard"),
    ]


@then("the owner sees enabled Academy Settings and the expected teacher profile")
def check_controls(dashboard, academy, session):
    dashboard.menus.verify_navigation()
    dashboard.menus.verify_profile(academy.display_name, academy.owner)
    assert len(session.events) == 3
    assert dashboard.page.url == ORIGIN + dashboard.path


@then("all displayed totals match current records for that academy alone")
def check_totals(dashboard, academy):
    dashboard.verify_subjects(academy.records["Subjects"])
    dashboard.totals.verify(academy.key, academy.expected_totals())
