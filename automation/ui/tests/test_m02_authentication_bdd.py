"""BDD implementation slice for M02 TC0106; live execution remains authorization-gated."""
from pathlib import Path

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from ui.pages.login_page import LoginPage

FEATURE = Path(__file__).resolve().parents[2] / "bdd" / "features" / "m02_authentication.feature"
scenarios(str(FEATURE))


@pytest.fixture
def login_page(page):
    return LoginPage(page)


@given("the tenant login page is open")
def tenant_login_page_is_open(login_page, base_url):
    login_page.open(base_url)


@when(parsers.parse('the user submits email "{email}" and password "{password}"'))
def user_submits_login_form(login_page, email, password):
    email_value = "" if email == "<blank>" else email
    password_value = "" if password == "<blank>" else password
    login_page.submit(email=email_value, password=password_value)


@then(parsers.parse('the validation message "{message}" appears exactly {count:d} instances'))
def validation_message_appears(login_page, message, count):
    assert login_page.message_count(message) == count
