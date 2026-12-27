"""Loopback-only proof of browser submit, redirect checks and session continuity."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

import pytest

from live.session import Session
from rehearsal.site import FORM


@pytest.mark.parametrize("valid", [True, False])
def test_transport(rehearsal_browser, valid):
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
                <p>Welcome back, Owner</p><button>New Subject</button>"""
                for label in ("Subjects", "Total Questions", "Students Enrolled", "Students Tested"):
                    html += f"<div><b>0</b><span>{label}</span></div>"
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
                assert requests == ["/login", "/login", "/teacher/dashboard"]
            else:
                with pytest.raises(Exception):
                    session.submit("owner@example.invalid", "fixture")
                assert session.stopped and requests == ["/login", "/login"]
        finally:
            context.close()
            server.shutdown()
            thread.join()
