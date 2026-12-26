"""Metrics contract for the synthetic dashboard."""
from playwright.sync_api import expect


class AcademyTotals:
    def __init__(self, region):
        self.region = region

    def verify(self, academy_id, expected):
        # Every metric and the enclosing dashboard have an academy label.
        expect(self.region.page.locator("[data-academy]")).to_have_count(len(expected) + 1)
        rows = self.region.get_by_role("list", name="Statistics").get_by_role("listitem")
        expect(rows).to_have_count(len(expected))
        for label, count in expected.items():
            row = rows.filter(has=self.region.page.get_by_text(label, exact=True))
            expect(row).to_be_visible()
            expect(row).to_have_attribute("data-academy", academy_id)
            expect(row.locator("output")).to_have_text(f"{count} active" if label == "Batches" else str(count))
