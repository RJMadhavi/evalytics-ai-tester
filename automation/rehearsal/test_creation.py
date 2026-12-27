"""Offline browser rehearsals. The forms and save routes are synthetic."""
from html import escape
from pathlib import Path
from urllib.parse import parse_qs
from uuid import uuid4

from playwright.sync_api import expect
from pytest_bdd import given, parsers, scenario, then, when

from rehearsal.site import ORIGIN, Academy

FEATURE = Path(__file__).parents[1] / "bdd/features/creation.feature"


@scenario(str(FEATURE), "Create a named subject")
def test_create_subject():
    pass


@scenario(str(FEATURE), "Create a batch")
def test_create_batch():
    pass


def open_collection(page, path, heading, kind, collection):
    academy = Academy()
    records = academy.records[collection]
    url = ORIGIN + path

    def respond(route):
        request = route.request
        if request.method == "POST" and request.url == url + "/save":
            name, = parse_qs(request.post_data)["name"]
            records.append(name)
            return route.fulfill(content_type="text/html", body=f'<script>location.replace("{path}")</script>')
        if request.method != "GET" or request.url != url:
            return route.abort()
        items = "".join(f"<li>{escape(item)}</li>" for item in records)
        route.fulfill(content_type="text/html", body=f"""
            <header>{escape(academy.name)}</header><h1>{heading}</h1>
            <button onclick="document.querySelector('form').hidden=false">New {kind}</button>
            <form hidden method="post" action="{path}/save">
              <label>{kind} name<input required name="name"></label>
              <button>Save</button>
            </form>
            <ul aria-label="{collection}">{items}</ul>""")

    page.context.route("**/*", respond)
    page.goto(url)
    expect(page.get_by_role("heading", name=heading)).to_be_visible()
    return academy, url, kind, collection


@given("an authorized owner is on the Teacher Dashboard", target_fixture="collection_page")
def dashboard_start(isolated_page):
    return open_collection(isolated_page, "/teacher/dashboard", "Teacher Dashboard",
                           "Subject", "Subjects")


@given("an authorized owner is on Batch Management", target_fixture="collection_page")
def batch_start(isolated_page):
    return open_collection(isolated_page, "/teacher/batches", "Batch Management",
                           "Batch", "Batches")


@when(parsers.parse('the owner chooses "{button}" and saves a uniquely named {kind}'),
      target_fixture="created_name")
def create(isolated_page, collection_page, button, kind):
    academy, url, label, collection = collection_page
    assert kind == label.lower()
    name = f"QA {label} {uuid4().hex[:10]}"
    assert name not in academy.records[collection]
    isolated_page.get_by_role("button", name=button, exact=True).click()
    isolated_page.get_by_label(f"{label} name").fill(name)
    with isolated_page.expect_navigation(url=url):
        isolated_page.get_by_role("button", name="Save").click()
    return name


@then(parsers.parse("the academy lists the new {kind} exactly once after reload"))
def check_saved(isolated_page, collection_page, created_name, kind):
    academy, url, label, collection = collection_page
    assert kind == label.lower()
    isolated_page.reload()
    expect(isolated_page).to_have_url(url)
    expect(isolated_page.get_by_role("banner")).to_have_text(academy.name)
    listing = isolated_page.get_by_role("list", name=collection)
    item = listing.get_by_text(created_name, exact=True)
    expect(item).to_have_count(1)
    expect(item).to_be_visible()
    assert academy.records[collection].count(created_name) == 1
