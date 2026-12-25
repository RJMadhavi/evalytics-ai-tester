"""Fault injection for the synthetic contract, not additional inventory cases."""
import pytest

from rehearsal.site import Academy, render


def test_changed_data(isolated_page, dashboard):
    academy = Academy()
    for quantity in (0, 7):
        academy.records["Total Questions"] = list(range(quantity))
        isolated_page.set_content(render(academy))
        dashboard.totals.verify(academy.key, academy.expected_totals())


@pytest.mark.parametrize("fault", ["stale", "foreign", "extra", "disabled"])
def test_detects_broken_dashboard(isolated_page, dashboard, fault):
    academy = Academy()
    isolated_page.set_content(render(academy))
    if fault == "disabled":
        isolated_page.get_by_role("button", name="Manage academy").evaluate("el => el.disabled = true")
        with pytest.raises(AssertionError, match="enabled"):
            dashboard.verify_owner_controls()
        return
    if fault == "stale":
        academy.records["Students Enrolled"].append("D")
    elif fault == "foreign":
        isolated_page.locator("li").first.evaluate("el => el.dataset.academy = 'unrelated'")
    else:
        isolated_page.evaluate("document.body.insertAdjacentHTML('beforeend', '<div data-academy=unrelated>Other</div>')")
    with pytest.raises(AssertionError):
        dashboard.totals.verify(academy.key, academy.expected_totals())
