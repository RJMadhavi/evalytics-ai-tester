"""Loopback-only proof of browser submit, redirect checks and session continuity."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

import pytest

from live.session import Session
from live.catalog import SUBJECT, BATCH
from ui.pages.creation_page import CreationPage
from rehearsal.site import FORM


@pytest.mark.parametrize("flow", ["owner", "bad_redirect", "question"])
def test_transport(rehearsal_browser, flow):
    valid = flow != "bad_redirect"
    requests = []

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_GET(self):
            requests.append(self.path)
            if self.path == "/login":
                html = FORM
            elif self.path == "/teacher/dashboard" and self.headers.get("Cookie") == "session=fixture":
                html = """<header>QA Academy</header><h1>Teacher Dashboard</h1>
                <nav hidden><a href="/teacher/academy-settings">Academy Settings</a>
                <a href="/teacher/subjects">Subjects</a><a href="/teacher/batches">Batches</a></nav>
                <p>Welcome back, Owner</p><button>New Subject</button>"""
                for label in ("Subjects", "Total Questions", "Students Enrolled", "Students Tested"):
                    html += f"<div><b>0</b><span>{label}</span></div>"
            elif self.path == "/teacher/subjects":
                html = '<a href="/teacher/subjects/42/questions">QA_Automation</a>'
            elif self.path == "/teacher/subjects/42/questions/new":
                html = """<form method="post"><label>Question<textarea></textarea></label>
                    <label>Difficulty<select><option>E</option><option>M</option><option>H</option></select></label>
                    <label>Section<select><option>Other</option><option>QA_Practice</option></select></label>"""
                for key in "ABCD":
                    html += f"""<label>Option {key}<input></label>
                    <label>Correct answer {key}<input type="radio" name="correct"></label>"""
                html += '<button>Save</button></form>'
            elif self.path == "/teacher/subjects/new":
                html = """<h1>Create New Subject</h1><form method="post"><label>Subject Name<input name="name"></label>
                <label>Description<textarea name="description"></textarea></label>
                <label>Sections / Topics (one per line)<textarea name="topics"></textarea></label>
                <button>Save Subject</button></form>"""
            elif self.path == "/teacher/batches":
                html = """<h1>Batch Management</h1><button>New Batch</button>
                <form hidden method="post" action="/teacher/batches/new"><input name="name"></form>"""
            else:
                return self.send_error(403)
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(html.encode())

        def do_POST(self):
            requests.append(self.path)
            self.rfile.read(int(self.headers["Content-Length"]))
            self.send_response(302)
            self.send_header("Set-Cookie", "session=fixture; Path=/; HttpOnly")
            self.send_header("Location", "/teacher/dashboard" if valid else "/wrong")
            self.end_headers()

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        context = rehearsal_browser.new_context(java_script_enabled=False, service_workers="block")
        try:
            session = Session(context.new_page(), f"http://127.0.0.1:{server.server_port}", lambda: None)
            session.open()
            if valid:
                session.submit("owner@example.invalid", "fixture")
                session.verify("QA Academy")
                if flow == "question":
                    session.open_question_editor()
                    editor = session.editor
                    editor.fill()
                    editor.verify_draft()
                    editor.choose_correct()
                    editor.verify_answer()
                    editor.choose_metadata()
                    editor.verify_metadata()
                    assert requests == ["/login", "/login", "/teacher/dashboard",
                                        "/teacher/subjects", "/teacher/subjects/42/questions/new"]
                    assert session.completed == 5 and not session.stopped
                    return
                session.dashboard.menus.verify_owner_destinations(session.origin)
                controls = CreationPage(session.page)
                session.inspect(SUBJECT)
                draft = ("QA_Physics", "QA_Practice", ("Motion", "Energy"))
                controls.fill_subject_draft(*draft)
                controls.verify_subject_draft(session.origin, *draft)
                session.inspect(BATCH)
                controls.verify_batch_form(session.origin)
                assert requests == ["/login", "/login", "/teacher/dashboard",
                                    "/teacher/subjects/new", "/teacher/batches"]
            else:
                with pytest.raises(Exception):
                    session.submit("owner@example.invalid", "fixture")
                assert session.stopped and requests == ["/login", "/login"]
        finally:
            context.close()
            server.shutdown()
            thread.join()


def test_wrong_owner_destination(isolated_page):
    from ui.components.dashboard_menus import DashboardMenus

    isolated_page.set_content("""
        <nav><a href="https://academy.invalid/teacher/subjects">Subjects</a>
        <a href="https://academy.invalid/teacher/batches">Batches</a>
        <a href="https://academy.invalid/teacher/settings">Academy Settings</a></nav>""")
    with pytest.raises(AssertionError):
        DashboardMenus(isolated_page).verify_owner_destinations("https://academy.invalid")


@pytest.mark.parametrize("method,path", [
    ("get", "/teacher/batches/new"),
    ("post", "/teacher/batches"),
])
def test_wrong_batch_form(isolated_page, method, path):
    isolated_page.set_content(f"""
        <h1>Batch Management</h1><button>New Batch</button>
        <form method="{method}" action="https://academy.invalid{path}">
        <input name="name"></form>""")
    with pytest.raises(AssertionError, match="batch creation form"):
        CreationPage(isolated_page).verify_batch_form("https://academy.invalid")


@pytest.mark.parametrize("target", [
    "https://other.invalid/teacher/subjects/42/questions",
    "https://academy.invalid/teacher/subjects/42/questions?other=1",
    "https://academy.invalid/teacher/subjects/42/edit",
    "https://academy.invalid/teacher/subjects/0/questions",
])
def test_reject_unexpected_question_link(isolated_page, target):
    from ui.pages.question_editor import QuestionEditor

    isolated_page.set_content(f'<a href="{target}">QA_Automation</a>')
    with pytest.raises(ValueError, match="Unexpected synthetic subject"):
        QuestionEditor(isolated_page).editor_path("https://academy.invalid")
