"""In-memory HTML for a single synthetic owner session."""
from dataclasses import dataclass, field
from html import escape
from urllib.parse import parse_qs
from uuid import uuid4

ORIGIN = "https://academy.invalid"
FORM = """<form method="post" action="/session">
<input type="email" name="email" required>
<input type="password" name="password" required>
<button>Sign in</button></form>"""


@dataclass
class Academy:
    key: str = "fictional"
    name: str = "QA Academy"
    owner: str = "owner@example.invalid"
    password: str = field(default_factory=lambda: uuid4().hex, repr=False)
    records: dict = field(default_factory=lambda: {
        "Subjects": ["Biology", "History"], "Batches": ["Morning"],
        "Students": ["A", "B", "C"], "Questions": [],
    })

    def expected_totals(self):
        return {label: len(items) for label, items in self.records.items()}


def render(academy):
    rows = "".join(
        f'<li data-academy="{academy.key}"><span>{escape(label)}</span>'
        f'<output>{len(items)}</output></li>' for label, items in academy.records.items()
    )
    return (f'<main data-academy="{academy.key}"><h1>{escape(academy.name)}</h1>'
            f'<p>{escape(academy.owner)}</p><button>Manage academy</button>'
            f'<ul>{rows}</ul></main>')


class LocalSession:
    def __init__(self, academy):
        self.academy = academy
        self.events = []
        self.authenticated = False

    def handle(self, route):
        req = route.request
        self.events.append((req.method, req.url))
        if self.events == [("GET", ORIGIN + "/login")]:
            route.fulfill(content_type="text/html", body=FORM)
        elif self.events == [("GET", ORIGIN + "/login"), ("POST", ORIGIN + "/session")]:
            values = parse_qs(req.post_data or "")
            if values != {"email": [self.academy.owner], "password": [self.academy.password]}:
                route.abort()
                return
            self.authenticated = True
            route.fulfill(content_type="text/html", body="<script>location.replace('/dashboard')</script>")
        elif (self.authenticated and len(self.events) == 3
              and self.events[-1] == ("GET", ORIGIN + "/dashboard")):
            route.fulfill(content_type="text/html", body=render(self.academy))
        else:
            route.abort()
