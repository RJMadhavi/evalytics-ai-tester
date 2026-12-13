"""BDD implementation slice for M02; live execution remains authorization-gated."""
import os
from pathlib import Path

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from ui.pages.login_page import LoginPage

FEATURE = Path(__file__).resolve().parents[2] / "bdd" / "features" / "m02_authentication.feature"
scenarios(str(FEATURE))


@pytest.fixture
def login_page(page):
    return LoginPage(page)


def _required_environment_value(name: str) -> str:
    value = os.environ.get(name)
    if not value:
        raise pytest.UsageError(
            f"Required environment variable {name} is missing; provide it through a secure local secret store."
        )
    return value


@given("the tenant login page is open")
def tenant_login_page_is_open(login_page, base_url):
    login_page.open(base_url)


@when(parsers.parse('the user submits email "{email}" and password "{password}"'))
def user_submits_login_form(login_page, email, password):
    email_values = {
        "<blank>": "",
        "<registered-email>": _required_environment_value("EVA_TEST_EMAIL"),
        "<unregistered-email>": _required_environment_value("EVA_UNREGISTERED_EMAIL"),
    }
    password_values = {
        "<blank>": "",
        "<invalid-password>": _required_environment_value("EVA_INVALID_PASSWORD"),
    }
    email_value = email_values.get(email, email)
    password_value = password_values.get(password, password)
    login_page.submit(email=email_value, password=password_value)


@then(parsers.parse('the exact count of "{message}" is {count:d}'))
def validation_message_count_is(login_page, message, count):
    assert login_page.message_count(message) == count
