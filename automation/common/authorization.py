"""Check the human-maintained authorization record before live test activity."""
import re
from datetime import date
from pathlib import Path

from common.guardrails import GuardrailError, require_host_allowed

DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
TENANT = re.compile(r"(?<![A-Za-z0-9.-])([a-z0-9-]+\.evalytics\.in)(?![A-Za-z0-9.-])", re.I)


def _front_matter(text):
    match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    if not match:
        return {}
    result = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip().strip("\"'")
    return result


def _field(text, label):
    match = re.search(rf"^-\s*{re.escape(label)}:\s*(.*?)\s*$", text, re.M | re.I)
    return match.group(1).strip() if match else ""


SCOPE_ALIASES = {
    "automated ui testing": {"automated ui and regression testing"},
    "functional and exploratory testing": {"functional testing"},
}


def _scope_row(text, scope):
    accepted = {scope.casefold()} | SCOPE_ALIASES.get(scope.casefold(), set())
    for line in text.splitlines():
        if line.strip().startswith("|"):
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if len(cells) >= 3 and cells[0].casefold() in accepted:
                return cells[1], cells[2]
    return None


def authorization_problems(path, target_url, scopes, *, allowed_hosts, today=None):
    """Return reasons a requested live test is not currently authorized."""
    problems = []
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError:
        return [f"Authorization record cannot be read: {path}"]

    try:
        require_host_allowed(target_url, allowed_hosts)
    except GuardrailError as exc:
        problems.append(str(exc))

    if _front_matter(text).get("status", "").casefold() not in {"approved", "approved with limits"}:
        problems.append("AUTHORIZATION.md must record an owner-approved status")

    start_raw, end_raw = _field(text, "Start date"), _field(text, "End date")
    try:
        if not DATE.fullmatch(start_raw) or not DATE.fullmatch(end_raw):
            raise ValueError
        start, end = date.fromisoformat(start_raw), date.fromisoformat(end_raw)
        current = today or date.today()
        if end < start:
            problems.append("Authorization end date is earlier than its start date")
        elif not start <= current <= end:
            problems.append("Authorization is not currently within its approved date range")
    except ValueError:
        problems.append("Authorization start/end dates must be real YYYY-MM-DD dates")

    tenant_line = _field(text, "Tenant(s) the tester may use")
    tenants = {host.lower() for host in TENANT.findall(tenant_line)}
    target = re.match(r"https://([^/:?#]+)", target_url or "", re.I)
    if not target or target.group(1).lower() not in tenants:
        problems.append("The exact target tenant is not listed in AUTHORIZATION.md")

    for scope in scopes:
        row = _scope_row(text, scope)
        if row is None:
            problems.append(f"Authorization table has no row for '{scope}'")
            continue
        permission, limits = row
        if permission.casefold() not in {"approved", "approved with limits", "yes", "yes, with limits"}:
            problems.append(f"'{scope}' is not explicitly approved (found: {permission or 'blank'})")
        if permission.casefold() in {"approved with limits", "yes, with limits"} and (
            not limits or "<" in limits or ">" in limits or "tbd" in limits.casefold()
        ):
            problems.append(f"'{scope}' has incomplete or placeholder limits")

    reference = _field(text, "Reference")
    confirmed = _field(text, "The owner confirmed this scope on")
    evidence_location = _field(text, "Evidence is stored privately at")
    if not reference or "<" in reference or ">" in reference:
        problems.append("A non-placeholder private evidence reference is required")
    if not evidence_location or "<" in evidence_location or ">" in evidence_location:
        problems.append("A private evidence storage location must be recorded")
    if not DATE.fullmatch(confirmed):
        problems.append("The owner's confirmation date must be recorded as YYYY-MM-DD")
    return problems


def require_authorization(*args, **kwargs):
    problems = authorization_problems(*args, **kwargs)
    if problems:
        raise GuardrailError("Live testing is blocked by authorization checks:\n- " + "\n- ".join(problems))
