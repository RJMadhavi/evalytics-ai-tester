"""Parse and validate the human-maintained authorization record.

This module is intentionally offline: it reads a local document and never
contacts Evalytics or an authorization/evidence service.
"""
from __future__ import annotations

import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

from common.guardrails import GuardrailError, require_host_allowed

_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_TENANT = re.compile(r"(?<![A-Za-z0-9.-])([a-z0-9-]+\.evalytics\.in)(?![A-Za-z0-9.-])", re.I)
_FRONT_MATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", re.S)
_PLACEHOLDER = re.compile(r"(<[^>]+>|\bTBD\b|\bTODO\b|\bUNKNOWN\b)", re.I)

# A requested automation capability must map to one exact owner-approved row.
# Security subcategories intentionally map to the single "Security testing"
# row, whose current owner-approved limit is manual-only.
SCOPE_ALIASES = {
    "automated ui testing": {"automated ui and regression testing", "automated ui and regression"},
    "functional and exploratory testing": {"functional testing"},
    "security testing, authentication and lockout": {"security testing"},
    "security testing, authentication and account enumeration": {"security testing"},
    "security testing, session and authorization": {"security testing"},
    "browser performance testing": {"browser performance / lighthouse / core web vitals"},
    "api performance testing": {"api performance testing"},
    "email workflows": {"email / verification / password-reset workflows"},
    "synthetic data": {"synthetic data creation / modification / deletion"},
}


def _parse_front_matter(text: str) -> tuple[dict[str, str], list[str]]:
    match = _FRONT_MATTER.match(text)
    if not match:
        return {}, ["Authorization document must start with a valid front-matter block"]
    values: dict[str, str] = {}
    problems: list[str] = []
    for number, line in enumerate(match.group(1).splitlines(), start=1):
        if not line.strip():
            continue
        if ":" not in line:
            problems.append(f"Malformed front-matter line {number}")
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        if not key or key in values:
            problems.append(f"Missing or duplicate front-matter key on line {number}")
            continue
        values[key] = value.strip().strip("\"'")
    return values, problems


def _parse_labeled_fields(text: str) -> tuple[dict[str, str], list[str]]:
    values: dict[str, str] = {}
    problems: list[str] = []
    for number, line in enumerate(text.splitlines(), start=1):
        match = re.match(r"^\s*-\s*([^:]+):\s*(.*?)\s*$", line)
        if not match:
            continue
        label, value = match.group(1).strip(), match.group(2).strip()
        key = label.casefold()
        if key in values:
            problems.append(f"Duplicate authorization field '{label}'")
        else:
            values[key] = value
    return values, problems


def _parse_scope_table(text: str) -> tuple[dict[str, tuple[str, str]], list[str]]:
    """Read scope decisions only from the designated permitted-scope section."""
    rows: dict[str, tuple[str, str]] = {}
    problems: list[str] = []
    heading = re.search(
        r"(?im)^#{1,6}\s+(?:\d+\.\s*)?Permitted testing scope\s*$", text
    )
    if not heading:
        return rows, ["Authorization document is missing the 'Permitted testing scope' section"]

    section = text[heading.end():]
    next_heading = re.search(r"(?m)^#{1,6}\s+", section)
    if next_heading:
        section = section[:next_heading.start()]

    header_seen = False
    for number, line in enumerate(section.splitlines(), start=1):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 3:
            problems.append(f"Authorization scope table row {number} must have at least three columns")
            continue
        if cells[0].casefold() in {"test type", "activity"}:
            header_seen = True
            continue
        if all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells[:3]):
            continue
        if not header_seen:
            problems.append("Authorization scope table must begin with a recognized header row")
            continue
        activity, decision, limits = cells[:3]
        if not activity:
            problems.append(f"Authorization scope row {number} has no activity name")
            continue
        key = activity.casefold()
        if key in rows:
            problems.append(f"Duplicate authorization scope row '{activity}'")
            continue
        rows[key] = (decision, limits)
    if not header_seen:
        problems.append("Authorization permitted-scope section is missing its table header")
    return rows, problems


def parse_authorization_record(text: str) -> tuple[dict[str, object], list[str]]:
    """Parse an authorization document into normalized fields and scope rows.

    Parsing is strict and side-effect free. It does not establish that private
    evidence is authentic; it only validates the document's recorded metadata.
    """
    front_matter, front_problems = _parse_front_matter(text)
    fields, field_problems = _parse_labeled_fields(text)
    scopes, scope_problems = _parse_scope_table(text)
    problems = front_problems + field_problems + scope_problems

    required_front = ("id", "title", "status")
    for key in required_front:
        if not front_matter.get(key):
            problems.append(f"Required front-matter field '{key}' is missing")

    required_fields = (
        "tenant(s) the tester may use",
        "start date",
        "end date",
        "evidence is stored privately at",
        "reference",
        "the owner confirmed this scope on",
    )
    for key in required_fields:
        if not fields.get(key):
            problems.append(f"Required authorization field '{key}' is missing")

    record: dict[str, object] = {
        "id": front_matter.get("id", ""),
        "title": front_matter.get("title", ""),
        "status": front_matter.get("status", ""),
        "fields": fields,
        "scopes": scopes,
    }
    return record, problems


def _date_value(value: str, label: str, problems: list[str]) -> date | None:
    if not _DATE.fullmatch(value or ""):
        problems.append(f"{label} must be a real YYYY-MM-DD date")
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        problems.append(f"{label} must be a real YYYY-MM-DD date")
        return None


def _matching_scope(scope_rows: dict[str, tuple[str, str]], requested: str):
    accepted = {requested.casefold()} | SCOPE_ALIASES.get(requested.casefold(), set())
    matches = [(name, scope_rows[name]) for name in accepted if name in scope_rows]
    if len(matches) > 1:
        return "ambiguous", ""
    return matches[0][1] if matches else None


def authorization_problems(
    path,
    target_url,
    scopes,
    *,
    allowed_hosts,
    today=None,
    execution_mode="automated",
):
    """Return all reasons a requested activity is not currently authorized.

    The default mode is automated because this function is used by automated
    test fixtures. Manual-only authorization rows therefore cannot authorize
    automation. No network access or live application interaction occurs.
    """
    problems: list[str] = []
    try:
        text = Path(path).read_text(encoding="utf-8")
    except (OSError, TypeError, ValueError):
        return [f"Authorization record cannot be read: {path}"]

    record, parse_problems = parse_authorization_record(text)
    problems.extend(parse_problems)
    fields = record["fields"]
    scope_rows = record["scopes"]

    if execution_mode not in {"automated", "manual"}:
        problems.append("Execution mode must be explicitly 'automated' or 'manual'")

    status = str(record["status"]).casefold()
    if status not in {"approved", "approved with limits"}:
        problems.append("Authorization status must be 'Approved' or 'Approved with limits'")

    try:
        require_host_allowed(target_url, allowed_hosts)
    except (GuardrailError, TypeError, ValueError) as exc:
        problems.append(str(exc))

    start = _date_value(fields.get("start date", ""), "Authorization start date", problems)
    end = _date_value(fields.get("end date", ""), "Authorization end date", problems)
    current = today or date.today()
    if not isinstance(current, date):
        problems.append("The validation date must be a date value")
    elif start and end:
        if end < start:
            problems.append("Authorization end date is earlier than its start date")
        elif current < start:
            problems.append("Authorization is not yet effective")
        elif current > end:
            problems.append("Authorization has expired")
    
    tenant_text = fields.get("tenant(s) the tester may use", "")
    tenants = {host.lower() for host in _TENANT.findall(tenant_text)}
    if not tenants or _PLACEHOLDER.search(tenant_text):
        problems.append("Authorization must list at least one exact, non-placeholder tenant hostname")
    try:
        parsed_target = urlsplit(str(target_url))
        target_host = (parsed_target.hostname or "").lower()
        if parsed_target.path not in {"", "/"} or parsed_target.query or parsed_target.fragment:
            problems.append("Authorization target must be an HTTPS origin, not a URL with path/query/fragment")
        if parsed_target.username is not None or parsed_target.password is not None:
            problems.append("Authorization target must not contain URL user-info")
        if parsed_target.port not in (None, 443):
            problems.append("Authorization target must use the default HTTPS port")
        if target_host not in tenants:
            problems.append("The exact target tenant is not listed in AUTHORIZATION.md")
    except ValueError:
        problems.append("Authorization target URL is malformed")

    for field_name in ("reference", "evidence is stored privately at"):
        value = fields.get(field_name, "")
        if not value or _PLACEHOLDER.search(value):
            problems.append(f"A non-placeholder '{field_name}' value is required")

    confirmed = _date_value(
        fields.get("the owner confirmed this scope on", ""),
        "Owner confirmation date",
        problems,
    )
    if confirmed and start and end and not (start <= confirmed <= end):
        problems.append("Owner confirmation date must fall within the authorization date range")

    try:
        requested_scopes = tuple(scopes)
    except (TypeError, ValueError):
        requested_scopes = ()
        problems.append("Requested authorization scopes must be a non-empty sequence")

    if not requested_scopes:
        problems.append("At least one requested authorization scope is required")

    for requested_scope in requested_scopes:
        if not isinstance(requested_scope, str) or not requested_scope.strip():
            problems.append("Every requested authorization scope must be a non-empty string")
            continue
        row = _matching_scope(scope_rows, requested_scope.strip())
        if row is None:
            problems.append(f"Authorization table has no explicit row for '{requested_scope}'")
            continue
        decision, limits = row
        decision_key = decision.casefold()
        if decision_key == "ambiguous":
            problems.append(f"'{requested_scope}' maps to multiple authorization rows")
            continue
        if decision_key not in {"approved", "approved with limits", "yes", "yes, with limits"}:
            problems.append(
                f"'{requested_scope}' is not explicitly approved (found: {decision or 'blank'})"
            )
            continue
        if decision_key in {"approved with limits", "yes, with limits"} and (
            not limits or _PLACEHOLDER.search(limits)
        ):
            problems.append(f"'{requested_scope}' has missing or placeholder limits")
            continue
        if execution_mode == "automated" and re.search(
            r"\bmanual(?:ly)?[- ]only\b|\bmanual checks only\b|\bno automated\b",
            limits,
            re.I,
        ):
            problems.append(f"'{requested_scope}' is authorized for manual checks only, not automation")

    return problems


def require_authorization(*args, **kwargs):
    problems = authorization_problems(*args, **kwargs)
    if problems:
        raise GuardrailError(
            "Live testing is blocked by authorization checks:\n- " + "\n- ".join(problems)
        )
