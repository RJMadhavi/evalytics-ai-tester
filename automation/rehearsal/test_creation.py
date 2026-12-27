"""Offline browser rehearsals. The forms and save routes are synthetic."""
from html import escape
from pathlib import Path
from urllib.parse import parse_qs
from uuid import uuid4

from playwright.sync_api import expect
from pytest_bdd import given, parsers, scenario, then, when

from ui.pages.creation_page import CreationPage
from rehearsal.site import ORIGIN, Academy

FEATURE = Path(__file__).parents[1] / "bdd/features/creation.feature"


@scenario(str(FEATURE), "Create a named subject")
def test_create_subject():
    pass


@scenario(str(FEATURE), "Create a batch")
def test_create_batch():
    pass


def open_collection(page, path, heading, kind, collection, blank=False):
    academy = Academy()
    if blank:
        academy.records = {key: [] for key in academy.records}
    records = academy.records[collection]
    url = ORIGIN + path

    submissions = []

    def respond(route):
        request = route.request
        if request.method == "POST" and request.url == url + "/save":
            data = parse_qs(request.post_data, keep_blank_values=True)
            submissions.append(data)
            name, = data["name"]
            records.append(name)
            return route.fulfill(content_type="text/html", body=f'<script>location.replace("{path}")</script>')
        if request.method == "GET" and request.url == ORIGIN + "/teacher/subjects/new" and kind == "Subject":
            return route.fulfill(content_type="text/html", body=f"""
                <header>{escape(academy.name)}</header><h1>Create New Subject</h1>
                <form method="post" action="{path}/save">
                  <label>Subject Name<input required name="name"></label>
                  <label>Description<textarea name="description"></textarea></label>
                  <label>Sections / Topics (one per line)<textarea name="topics"></textarea></label>
                  <button>Save Subject</button><button type="button">Cancel</button>
                </form>""")
        subjects_page = kind == "Subject" and request.url == ORIGIN + "/teacher/subjects"
        if request.method != "GET" or (request.url != url and not subjects_page):
            return route.abort()
        extras = ""
        if kind == "Subject" and not subjects_page:
            extras = """
                <button onclick="document.querySelector('nav').hidden=false">Main menu</button>
                <nav hidden aria-label="Main menu">
                  <button onclick="location.href='/teacher/subjects'">Subjects</button>
                </nav>"""
            if not records:
                extras += """
                    <p>No subjects yet</p>
                    <button onclick="location.href='/teacher/subjects/new'">Create First Subject</button>"""
        title = "Subjects" if subjects_page else heading
        items = "".join(f"<li>{escape(item)}</li>" for item in records)
        controls = """
            <button onclick="location.href='/teacher/subjects/new'">New Subject</button>"""
        if kind == "Batch":
            controls = f"""
                <button onclick="document.querySelector('form').hidden=false">New Batch</button>
                <form hidden method="post" action="{path}/save">
                  <label>Batch name<input required name="name"></label>
                  <button>Save</button>
                </form>"""
        route.fulfill(content_type="text/html", body=f"""
            <header>{escape(academy.name)}</header><h1>{title}</h1>{extras}{controls}
            <ul aria-label="{collection}">{items}</ul>""")

    page.context.route("**/*", respond)
    page.goto(url)
    expect(page.get_by_role("heading", name=heading)).to_be_visible()
    return academy, url, kind, collection, records.copy(), submissions


@given(parsers.parse("an authorized owner opens the Teacher Dashboard for a {state} academy"),
       target_fixture="collection_page")
def dashboard_start(isolated_page, state):
    assert state in ("new", "populated")
    session = open_collection(isolated_page, "/teacher/dashboard", "Teacher Dashboard",
                              "Subject", "Subjects", blank=state == "new")
    CreationPage(isolated_page).verify_first_subject(state == "new")
    return session


@when(parsers.parse('the owner starts subject creation via "{entry}"'))
def start_subject(isolated_page, entry):
    CreationPage(isolated_page).start_subject(entry)


@then("the dashboard no longer offers first subject creation")
def check_dashboard(isolated_page):
    CreationPage(isolated_page).verify_first_subject(False)


@given("an authorized owner is on Batch Management", target_fixture="collection_page")
def batch_start(isolated_page):
    return open_collection(isolated_page, "/teacher/batches", "Batch Management",
                           "Batch", "Batches")


@when('the owner chooses "New Batch" and saves a uniquely named batch', target_fixture="created_name")
@when("the owner saves a uniquely named subject with a description and two topics on separate lines", target_fixture="created_name")
def create(isolated_page, collection_page):
    _, url, label, _, before, submissions = collection_page
    name = f"QA {label} {uuid4().hex[:10]}"
    assert name not in before
    form = CreationPage(isolated_page)
    if label == "Batch":
        form.button("New Batch").click()
        form.save_batch(name, url)
    else:
        description = f"Practice for {name}"
        topics = ["Motion", "Energy"]
        form.save_subject(name, description, topics, url)
        assert len(submissions) == 1
        data = submissions[0]
        assert data["name"] == [name] and data["description"] == [description]
        assert data["topics"][0].splitlines() == topics
    return name


@then(parsers.parse("the academy lists the new {kind} exactly once after reload"))
def check_saved(isolated_page, collection_page, created_name, kind):
    academy, url, label, collection, before, _ = collection_page
    assert kind == label.lower()
    CreationPage(isolated_page).verify_saved(url, academy.name, collection, created_name)
    assert sorted(academy.records[collection]) == sorted(before + [created_name])
