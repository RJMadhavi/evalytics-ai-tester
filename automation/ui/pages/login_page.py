import re

from playwright.sync_api import expect

from .base_page import BasePage


class LoginPage(BasePage):
    path = "/login"

    @property
    def email(self):
        return self.page.locator("input[type='email'], input[name='email']").first

    @property
    def password(self):
        return self.page.locator("input[type='password']").first

    @property
    def sign_in(self):
        return self.page.get_by_role("button", name=re.compile("sign in", re.I))

    def submit(self, *, email: str, password: str):
        """Fill the login form and submit; request guardrails remain active."""
        self.email.fill(email)
        self.password.fill(password)
        self.sign_in.click()

    def assert_owner_form(self):
        expect(self.page.get_by_text("Sign in to your academy account", exact=True)).to_be_visible()
        expect(self.email).to_have_accessible_name("Email Address")
        expect(self.password).to_have_accessible_name("Password")
        remember = self.page.get_by_role("checkbox", name="Keep me logged in for 30 days")
        expect(remember).to_be_visible()
        expect(remember).not_to_be_checked()

    def refresh(self) -> None:
        """Reload the current page for the unauthenticated-state check."""
        self.page.reload()

    def assert_login_form_displayed(self) -> None:
        """Verify the login route and form controls are visible."""
        expect(self.page).to_have_url(re.compile(r".*/login/?(?:\?.*)?$"))
        expect(self.email).to_be_visible()
        expect(self.password).to_be_visible()
        expect(self.sign_in).to_be_visible()

    def message_count(self, message: str) -> int:
        """Count visible exact-text matches without assuming an unverified DOM structure."""
        matches = self.page.get_by_text(message, exact=True)
        return sum(1 for index in range(matches.count()) if matches.nth(index).is_visible())
