"""In-memory HTML for a single synthetic owner session."""
from dataclasses import dataclass, field
from html import escape
from urllib.parse import parse_qs
from uuid import uuid4

ORIGIN = "https://academy.invalid"
FORM = """<form method="post" action="/login">
<p>Sign in to your academy account</p>
<label>Email Address<input type="email" name="email" placeholder="you@example.com" required></label>
<label>Password<input type="password" name="password" placeholder="Your password" required></label>
<label><input type="checkbox" name="remember">Keep me logged in for 30 days</label>
<button>Sign In</button></form>"""


@dataclass
class Academy:
    key: str = "fictional"
    name: str = "QA Academy"
    display_name: str = "QA Owner"
    owner: str = "owner@example.invalid"
    password: str = field(default_factory=lambda: uuid4().hex, repr=False)
    records: dict = field(default_factory=lambda: {
        "Subjects": ["Biology", "History"], "Batches": ["Morning"],
        "Students Enrolled": ["A", "B"], "Students Tested": ["A"], "Total Questions": [],
    })

    def expected_totals(self):
        return {label: len(items) for label, items in self.records.items()}


def menus(academy):
    return f"""
    <button popovertarget="navigation">Main menu</button>
    <button popovertarget="profile">Profile</button>
    <nav popover id="navigation" aria-label="Main menu">
      <button>Dashboard</button><button>Subjects</button><button>Reports</button>
      <button>Assignments</button><button>Enrollments</button><button>Batches</button>
      <button>Genie — Ask Your Data</button><button>Equation Converter</button>
      <button>Academy Settings</button><button>Settings</button><button>Switch to Dark</button>
      <button>Activity Log</button><button>Report an Issue</button><button>Logout</button>
    </nav>
    <nav popover id="profile" aria-label="Profile">
      <strong>{escape(academy.display_name)}</strong><span>{escape(academy.owner)}</span>
      <span>Teacher</span><span>Language</span><span>English</span>
      <button>Settings</button><button>Activity Log</button>
      <button>Report an Issue</button><button>Logout</button>
    </nav>"""


def render(academy):
    rows = "".join(
        f'<li data-academy="{academy.key}"><span>{escape(label)}</span>'
        f'<output>{len(items)}{" active" if label == "Batches" else ""}</output></li>' for label, items in academy.records.items()
    )
    cards = "".join(
        f'<article>{escape(subject)}</article>' for subject in academy.records["Subjects"]
    )
    subjects = f'<section aria-label="Your Subjects">{cards}</section>' if cards else ""
    return (f'<main data-academy="{academy.key}"><header>{escape(academy.name)}</header>{menus(academy)}<h1>Teacher Dashboard</h1>'
            f'<p>Welcome back, <strong>{escape(academy.display_name)}</strong></p><button>New Subject</button>'
            f'<ul aria-label="Statistics">{rows}</ul>{subjects}</main>')


class LocalSession:
    def __init__(self, academy):
        self.academy = academy
        self.events = []
        self.authenticated = False

    def handle(self, route):
        req = route.request
        self.events.append((req.method, req.url))
        if self.events == [("GET", ORIGIN + "/login")]:
            route.fulfill(content_type="text/html; charset=utf-8", body=FORM)
        elif self.events == [("GET", ORIGIN + "/login"), ("POST", ORIGIN + "/login")]:
            values = parse_qs(req.post_data or "")
            if values != {"email": [self.academy.owner], "password": [self.academy.password]}:
                route.abort()
                return
            self.authenticated = True
            route.fulfill(status=302, headers={"Location": "/teacher/dashboard"})
        elif (self.authenticated and len(self.events) == 3
              and self.events[-1] == ("GET", ORIGIN + "/teacher/dashboard")):
            route.fulfill(content_type="text/html; charset=utf-8", body=render(self.academy))
        else:
            route.abort()
