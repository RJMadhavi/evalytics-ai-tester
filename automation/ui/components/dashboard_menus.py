"""Observed English menu labels. Synthetic roles and toggles need DOM review."""
from playwright.sync_api import expect


class DashboardMenus:
    def __init__(self, page):
        self.page = page

    def _open(self, name):
        menu = self.page.get_by_role("navigation", name=name, exact=True)
        expect(menu).to_be_hidden()
        self.page.get_by_role("button", name=name, exact=True).click()
        expect(menu).to_be_visible()
        return menu

    def _close(self, menu):
        self.page.keyboard.press("Escape")
        expect(menu).to_be_hidden()

    @staticmethod
    def _verify_items(menu, labels):
        for label in labels:
            item = menu.get_by_role("button", name=label, exact=True)
            expect(item).to_be_visible()
            expect(item).to_be_enabled()

    def open_subjects(self):
        menu = self._open("Main menu")
        menu.get_by_role("button", name="Subjects", exact=True).click()

    def verify_navigation(self):
        menu = self._open("Main menu")
        self._verify_items(menu, (
            "Dashboard", "Subjects", "Reports", "Assignments", "Enrollments",
            "Batches", "Genie — Ask Your Data", "Equation Converter", "Academy Settings",
            "Settings", "Switch to Dark", "Activity Log", "Report an Issue", "Logout",
        ))
        self._close(menu)

    def verify_profile(self, display_name, email):
        menu = self._open("Profile")
        for value in (display_name, email, "Teacher", "Language", "English"):
            expect(menu.get_by_text(value, exact=True)).to_be_visible()
        self._verify_items(menu, ("Settings", "Activity Log", "Report an Issue", "Logout"))
        self._close(menu)

    def verify_owner_destinations(self, origin):
        """Check static destinations even when the responsive menu is collapsed."""
        import re

        for label, path in (("Academy Settings", "/teacher/academy-settings"),
                            ("Subjects", "/teacher/subjects"),
                            ("Batches", "/teacher/batches")):
            links = self.page.locator("a[href]").filter(
                has_text=re.compile(r"^[^\w]*" + re.escape(label) + r"\s*$")
            )
            targets = links.evaluate_all("(links) => links.map(link => link.href)")
            assert targets and all(url == origin + path for url in targets)
