"""Run only against intercepted, fictional pages. Never use application secrets."""
import os
import shutil

import pytest

from ui.pages.owner_dashboard import OwnerDashboard


@pytest.fixture(autouse=True)
def offline_only():
    if os.environ.get("EVA_LIVE_TESTS_ENABLED") == "1":
        raise pytest.UsageError("Unset live mode for the offline rehearsal")


@pytest.fixture(scope="session")
def rehearsal_browser(playwright):
    browser = playwright.chromium.launch(executable_path=shutil.which("google-chrome") or shutil.which("chromium"))
    try:
        yield browser
    finally:
        browser.close()


@pytest.fixture
def isolated_page(rehearsal_browser):
    context = rehearsal_browser.new_context(offline=True, service_workers="block")
    context.set_default_timeout(3000)
    try:
        yield context.new_page()
    finally:
        context.close()


@pytest.fixture
def dashboard(isolated_page):
    return OwnerDashboard(isolated_page)
