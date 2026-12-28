"""Synthetic dashboard contract. Production markup has not been verified."""
from playwright.sync_api import expect

from ui.components.academy_totals import AcademyTotals
from ui.components.dashboard_menus import DashboardMenus
from ui.pages.base_page import BasePage


class OwnerDashboard(BasePage):
    path = "/teacher/dashboard"

    def __init__(self, page):
        super().__init__(page)
        self.menus = DashboardMenus(page)
        self.panel = page.get_by_role("main")
        self.totals = AcademyTotals(self.panel)

    def verify_identity(self, origin, academy_id, name, owner):
        expect(self.page).to_have_url(origin + self.path)
        expect(self.panel).to_have_attribute("data-academy", academy_id)
        expect(self.panel.get_by_text(name, exact=True)).to_be_visible()
        expect(self.panel.get_by_role("heading", name="Teacher Dashboard", exact=True)).to_be_visible()
        expect(self.panel.get_by_text(f"Welcome back, {owner}", exact=True)).to_be_visible()
        expect(self.panel.get_by_role("button", name="New Subject", exact=True)).to_be_visible()
        expect(self.panel.get_by_text(f"Welcome back, {owner}", exact=True).get_by_text(owner, exact=True)).to_be_visible()

    def verify_subjects(self, expected):
        """Allow a missing section when empty. Ignore the Subjects navigation item."""
        section = self.panel.get_by_role("region", name="Your Subjects", exact=True)
        cards = section.get_by_role("article")
        expect(cards).to_have_count(len(expected))
        if expected:
            expect(section).to_be_visible()
            assert sorted(cards.all_inner_texts()) == sorted(expected)

    def verify_smoke(self, origin, academy):
        """Visible landing signals only. Record reconciliation is a separate check."""
        import re

        expect(self.page).to_have_url(origin + self.path)
        expect(self.page.get_by_role("heading", name="Teacher Dashboard", exact=True)).to_be_visible()
        name = re.escape(academy).replace("'", "['’]")
        expect(self.page.get_by_text(re.compile(f"^{name}$"))).to_be_visible()
        expect(self.page.get_by_text(re.compile(r"^Welcome back,\s*\S"))).to_be_visible()
        expect(self.page.get_by_text("New Subject", exact=True)).to_be_visible()
        for label in ("Subjects", "Total Questions", "Students Enrolled", "Students Tested"):
            card = self.page.get_by_text(label, exact=True).filter(visible=True).locator("..")
            expect(card).to_have_text(re.compile(r"^\s*[0-9]+\s*" + label + r"\s*$"))
