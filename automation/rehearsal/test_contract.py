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
        isolated_page.get_by_text("Academy Settings", exact=True).evaluate("el => el.disabled = true")
        with pytest.raises(AssertionError, match="enabled"):
            dashboard.menus.verify_navigation()
        return
    if fault == "stale":
        academy.records["Students Enrolled"].append("D")
    elif fault == "foreign":
        isolated_page.locator("li").first.evaluate("el => el.dataset.academy = 'unrelated'")
    else:
        isolated_page.evaluate("document.body.insertAdjacentHTML('beforeend', '<div data-academy=unrelated>Other</div>')")
    with pytest.raises(AssertionError):
        dashboard.totals.verify(academy.key, academy.expected_totals())


def test_missing_profile_logout_cannot_match_main_menu(isolated_page, dashboard):
    academy = Academy()
    isolated_page.set_content(render(academy))
    isolated_page.locator("#profile").get_by_text("Logout", exact=True).evaluate("el => el.remove()")
    with pytest.raises(AssertionError, match="visible"):
        dashboard.menus.verify_profile(academy.display_name, academy.owner)


def test_empty_subject_list_rejects_stale_card(isolated_page, dashboard):
    academy = Academy()
    academy.records["Subjects"] = []
    isolated_page.set_content(render(academy))
    isolated_page.locator("main").evaluate(
        """el => el.insertAdjacentHTML('beforeend',
           '<section aria-label="Your Subjects"><article>Stale</article></section>')"""
    )
    with pytest.raises(AssertionError, match="count"):
        dashboard.verify_subjects([])
