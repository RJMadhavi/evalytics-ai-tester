"""One offline scenario mapping for EVA-TC0101."""
from pathlib import Path

import pytest
from pytest_bdd import given, scenario, then, when

from rehearsal.site import Academy, LocalSession, ORIGIN
from ui.pages.login_page import LoginPage

FEATURE = Path(__file__).parents[1] / "bdd/features/owner_dashboard.feature"


@scenario(str(FEATURE), "Owner reaches the current academy dashboard")
def test_owner_dashboard():
    pass


@pytest.fixture
def academy():
    return Academy()


@given("an owner associated with the academy opens its login page", target_fixture="session")
def open_login(isolated_page, academy):
    session = LocalSession(academy)
    isolated_page.context.route("**/*", session.handle)
    login = LoginPage(isolated_page)
    login.open(ORIGIN)
    login.assert_login_form_displayed()
    return session


@when("the owner signs in once with valid credentials")
def sign_in(isolated_page, academy):
    LoginPage(isolated_page).submit(email=academy.owner, password=academy.password)


@then("the authenticated dashboard belongs to that academy")
def check_dashboard(dashboard, academy, session):
    dashboard.verify_identity(ORIGIN, academy.key, academy.name, academy.owner)
    assert session.authenticated
    assert session.events == [
        ("GET", ORIGIN + "/login"),
        ("POST", ORIGIN + "/session"),
        ("GET", ORIGIN + "/dashboard"),
    ]


@then("the owner retains management access")
def check_controls(dashboard):
    dashboard.verify_owner_controls()


@then("all displayed totals match current records for that academy alone")
def check_totals(dashboard, academy):
    dashboard.totals.verify(academy.key, academy.expected_totals())
