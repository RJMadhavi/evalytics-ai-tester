import re
import pytest
from playwright.sync_api import Page, expect


@pytest.mark.smoke
def test_homepage_loads_and_renders(page: Page, app_config: dict):
    base_url = app_config["base_url"]
    response = page.goto(base_url, wait_until="domcontentloaded")
    assert response is not None and response.ok, (
        f"Unexpected status: {response.status if response else 'None'}"
    )
    expect(page).to_have_title(re.compile(r".+", re.IGNORECASE))
    expect(page.locator("body")).to_be_visible()


@pytest.mark.smoke
def test_no_console_or_page_errors(page: Page, app_config: dict):
    page_errors = []
    page.on("pageerror", lambda err: page_errors.append(str(err)))

    page.goto(app_config["base_url"], wait_until="networkidle")
    assert len(page_errors) == 0, f"Uncaught page errors: {page_errors}"


@pytest.mark.smoke
def test_login_with_configured_credentials(page: Page, app_config: dict):
    username = app_config["username"]
    password = app_config["password"]
    if not username or not password:
        pytest.skip("EVALYTICS_USERNAME / EVALYTICS_PASSWORD not set in config or secrets")

    page.goto(app_config["base_url"], wait_until="domcontentloaded")
    # Replace selectors below with Evalytics' actual login controls once inspected
    page.get_by_label(re.compile(r"email|username", re.I)).fill(username)
    page.get_by_label(re.compile(r"password", re.I)).fill(password)
    page.get_by_role("button", name=re.compile(r"sign in|log in|login", re.I)).click()
    expect(page.locator("body")).to_be_visible()