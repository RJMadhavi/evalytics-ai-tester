"""Paced login followed by selected read-only documents."""
from time import monotonic, sleep
from urllib.parse import urljoin

from playwright.sync_api import expect

from live.catalog import SUBJECT, BATCH
from ui.pages.question_editor import QuestionEditor
from ui.pages.login_page import LoginPage
from ui.pages.owner_dashboard import OwnerDashboard


class Session:
    def __init__(self, page, origin, check):
        self.page = page
        self.origin = origin
        self.check = check
        self.login = LoginPage(page)
        self.dashboard = OwnerDashboard(page)
        self.target = origin + self.dashboard.path
        self.sequence = [
            ("GET", origin + self.login.path, 200),
            ("POST", origin + self.login.path, 302),
            ("GET", self.target, 200),
        ]
        self.completed = 0
        self.authenticated = False
        self.stopped = False
        self.last = None
        page.context.route("**/*", self.route)
        page.set_default_timeout(5000)

    def route(self, route):
        req = route.request
        if req.resource_type != "document" and req.method == "GET":
            return route.abort()
        try:
            if self.stopped or req.frame != self.page.main_frame:
                raise ValueError
            method, url, status = self.sequence[self.completed]
            if self.last is not None and monotonic() - self.last < 2:
                raise ValueError
            if (req.method, req.url) != (method, url):
                raise ValueError
            self.check()
            start = monotonic()
            response = route.fetch(max_redirects=0, max_retries=0, timeout=4900)
            if response.status != status or monotonic() - start > 5:
                raise ValueError
            if status == 302:
                if urljoin(url, response.headers.get("location", "")) != self.target:
                    raise ValueError
                # route.fetch shares cookies with the context. Prevent an implicit
                # browser redirect from escaping interception and navigation pacing.
                route.fulfill(status=204)
            else:
                route.fulfill(response=response)
            self.completed += 1
            self.last = monotonic()
        except Exception:
            self.stopped = True
            route.abort()

    def pace(self, expected):
        if self.stopped or self.completed != expected:
            raise RuntimeError("Unexpected navigation")
        sleep(max(0, self.last + 2 - monotonic()))
        self.check()

    def open(self):
        self.login.open(self.origin)
        self.login.assert_login_form_displayed()
        self.login.assert_owner_form()
        expect(self.page.locator('input[type="email"]')).to_have_count(1)
        expect(self.page.locator('input[type="password"]')).to_have_count(1)

    def submit(self, email, password):
        self.pace(1)
        with self.page.expect_response(lambda r: r.request.method == "POST"):
            self.login.submit(email=email, password=password)
        self.pace(2)

    def verify(self, academy):
        self.dashboard.open(self.origin)
        if self.stopped or self.completed != 3:
            raise RuntimeError("Dashboard not reached")
        self.dashboard.verify_smoke(self.origin, academy)
        self.authenticated = True

    def inspect(self, node):
        if not self.authenticated or self.stopped:
            raise RuntimeError("Login prerequisite failed")
        path = {SUBJECT: "/teacher/subjects/new", BATCH: "/teacher/batches"}[node]
        self._read(path)

    def open_question_editor(self):
        if not self.authenticated or self.stopped:
            raise RuntimeError("Login prerequisite failed")
        self._read("/teacher/subjects")
        editor = QuestionEditor(self.page)
        self._read(editor.editor_path(self.origin))
        self.editor = editor

    def _read(self, path):
        url = self.origin + path
        self.pace(len(self.sequence))
        self.sequence.append(("GET", url, 200))
        self.page.goto(url)
        expect(self.page).to_have_url(url)
        if self.stopped or self.completed != len(self.sequence):
            raise RuntimeError("Navigation blocked")
