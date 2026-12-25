"""Synthetic dashboard contract. Production markup has not been verified."""
from playwright.sync_api import expect

from ui.components.academy_totals import AcademyTotals
from ui.pages.base_page import BasePage


class OwnerDashboard(BasePage):
    path = "/teacher/dashboard"

    def __init__(self, page):
        super().__init__(page)
        self.panel = page.get_by_role("main")
        self.totals = AcademyTotals(self.panel)

    def verify_identity(self, origin, academy_id, name, owner):
        expect(self.page).to_have_url(origin + self.path)
        expect(self.panel).to_have_attribute("data-academy", academy_id)
        expect(self.panel.get_by_text(name, exact=True)).to_be_visible()
        expect(self.panel.get_by_role("heading", name="Teacher Dashboard", exact=True)).to_be_visible()
        expect(self.panel.get_by_text(f"Welcome back, {owner}", exact=True)).to_be_visible()
        expect(self.panel.get_by_role("button", name="New Subject", exact=True)).to_be_visible()
        expect(self.panel.get_by_text(owner, exact=True)).to_be_visible()

    def verify_owner_controls(self):
        control = self.panel.get_by_role("button", name="Manage academy", exact=True)
        expect(control).to_be_visible()
        expect(control).to_be_enabled()
