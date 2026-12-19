"""BDD implementation slice for M02; live execution remains authorization-gated."""
from pathlib import Path

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from common.secrets import get_secret
from ui.pages.login_page import LoginPage

FEATURE = Path(__file__).resolve().parents[2] / "bdd" / "features" / "m02_authentication.feature"
scenarios(str(FEATURE))


@pytest.fixture
def login_page(page):
    return LoginPage(page)


def _required_environment_value(name: str, tenant_id: str) -> str:
    try:
        return get_secret(name, tenant_id=tenant_id)
    except RuntimeError as exc:
        raise pytest.UsageError(str(exc)) from exc


@given("the tenant login page is open")
def tenant_login_page_is_open(login_page, base_url):
    login_page.open(base_url)


@when(parsers.parse('the user submits email "{email}" and password "{password}"'))
def user_submits_login_form(login_page, email, password, tenant_profile):
    if email == "<blank>":
        email_value = ""
    elif email == "<registered-email>":
        email_value = _required_environment_value("EVALYTICS_TEST_EMAIL", tenant_profile.tenant_id)
    elif email == "<unregistered-email>":
        email_value = _required_environment_value("EVALYTICS_UNREGISTERED_EMAIL", tenant_profile.tenant_id)
    else:
        email_value = email

    if password == "<blank>":
        password_value = ""
    elif password == "<invalid-password>":
        password_value = _required_environment_value("EVALYTICS_INVALID_PASSWORD", tenant_profile.tenant_id)
    else:
        password_value = password

    login_page.submit(email=email_value, password=password_value)


@then(parsers.parse('the exact count of "{message}" is {count:d}'))
def validation_message_count_is(login_page, message, count):
    assert login_page.message_count(message) == count


@when("the user refreshes the page")
def user_refreshes_page(login_page):
    login_page.refresh()


@then("the login form remains displayed")
def rejected_login_returns_to_login_page(login_page):
    """Confirm the login form remains visible after the current scenario action."""
    login_page.assert_login_form_displayed()
