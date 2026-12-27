"""Offline pilot checks. No browser, credential prompts or outbound calls."""
from datetime import datetime
import json
import os
from pathlib import Path
import re
from urllib.parse import urlsplit

from dotenv import dotenv_values
import yaml

from common.authorization import authorization_problems
from common.configuration import load_tenant_profile
from common.guardrails import GuardrailError, kill_switch_active, load_allowed_hosts
from common.live_safety import IST, live_window_problems

ROOT = Path(__file__).resolve().parents[2]
INPUTS = ("EVALYTICS_BASE_URL", "EVALYTICS_USERNAME", "EVALYTICS_PASSWORD")
SCOPES = ("Automated UI testing", "Functional testing", "BDD-based test automation")
from live.catalog import CHECKS, LOGIN as LOGIN_NODE, SUITES
APPROVED_NODE_IDS = frozenset(CHECKS)


def input_values(env, root):
    local = {}
    if not env.get("CI") and not env.get("GITHUB_ACTIONS"):
        local = dotenv_values(root / ".env", interpolate=False)
    return {key: env.get(key, local.get(key)) or "" for key in INPUTS}


def configuration_problems(env, root, today):
    config = root / "automation/config"
    hosts = load_allowed_hosts(config / "allowed-hosts.json")
    profile = load_tenant_profile(config / "tenant_profiles/functional.toml", hosts)
    host = urlsplit(profile.base_url).hostname
    origin = "https://" + host
    problems = []
    reviewed = yaml.safe_load((root / "config/allowed_hosts.yaml").read_text())
    if reviewed != {"allowed_hosts": [host]} or tuple(hosts) != (host,):
        problems.append("Human and technical allowlists must match the single pilot host")
    values = input_values(env, root)
    if not all(value.strip() for value in values.values()):
        problems.append("All three EVALYTICS inputs are required")
    if values["EVALYTICS_BASE_URL"] != origin or profile.base_url != origin:
        problems.append("Exact pilot HTTPS origin required")
    if any(k in env for k in ("TENANT_URL", "TENANT_USERNAME", "TENANT_PASSWORD")):
        problems.append("Remove legacy TENANT inputs")
    path = (root / "config/approved_login_path.txt").read_text().strip()
    if not re.fullmatch(r"(/[a-zA-Z0-9_-]+)+/?", path) or env.get("EVA_LOGIN_POST_PATH") != path:
        problems.append("Reviewed login POST path required")
    scopes = SCOPES + (("GitHub Actions access",) if env.get("GITHUB_ACTIONS") else ())
    problems.extend(authorization_problems(
        root / "docs/governance/AUTHORIZATION.md", origin, scopes,
        allowed_hosts=hosts, today=today,
    ))
    return problems


def blockers(node_id, *, env=None, root=ROOT, now=None):
    env = os.environ if env is None else env
    now = now or datetime.now(IST)
    problems = live_window_problems(now=now, environ=env)
    if kill_switch_active(env, root / ".local/KILL") or kill_switch_active(env):
        problems.append("Stop requested")
    if env.get("PYTEST_XDIST_WORKER"):
        problems.append("Parallel workers prohibited")
    if node_id not in APPROVED_NODE_IDS:
        problems.append("No reviewed live mapping with shared execution and usage controls")
    if node_id in APPROVED_NODE_IDS:
        if node_id not in SUITES.get(env.get("EVA_SUITE", "Login"), ()):
            problems.append("Check outside selected suite")
        required = {
            "GITHUB_ACTIONS": "true", "GITHUB_EVENT_NAME": "workflow_dispatch",
            "GITHUB_REF": "refs/heads/main", "GITHUB_RUN_ATTEMPT": "1",
            "GITHUB_REPOSITORY": "RJMadhavi/evalytics-ai-tester",
            "EVA_EXCLUSIVE_SESSION": "1", "EVA_LOGIN_POST_PATH": "/login",
            "EVA_OPERATOR_DATE": now.astimezone(IST).date().isoformat(),
        }
        if any(env.get(k) != v for k, v in required.items()):
            problems.append("Use a fresh supervised main dispatch for today's exclusive login")
    try:
        problems.extend(configuration_problems(env, root, now.astimezone(IST).date()))
    except (OSError, ValueError, yaml.YAMLError, GuardrailError):
        problems.append("Invalid or unreadable pilot configuration")
    return problems


def main():
    # Only fixed messages leave the process, even for malformed authorization files.
    reasons = blockers("EVA-TC0101")
    print(json.dumps({"case": "EVA-TC0101", "mode": "offline", "executed": 0,
                      "status": "BLOCKED" if reasons else "CHECKS_ONLY",
                      "blocker_count": len(reasons)}))
    return 2 if reasons else 0


if __name__ == "__main__":
    raise SystemExit(main())
