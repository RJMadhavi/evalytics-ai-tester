# AGENTS.md

## Mission
Build and maintain the Evalytics safety-first BDD test framework
(Python, pytest, pytest-bdd, Playwright) in this repo, driven by sprints.

## Authorization (hard rules)
- Only test the tenant in env var TENANT_URL (allowlist in config/allowed_hosts.yaml).
- Credentials come only from env: TENANT_USERNAME, TENANT_PASSWORD. Never print, log, commit or put them in reports.
- Use only the test cases already in the repo. Never invent scope. Log gaps in docs/work-log.md.
- A test that conflicts with the authorization is marked BLOCKED in docs/BLOCKED.md and never run.
- No destructive actions, no other tenants, no real user emails or payments.

## Commands
- Install: pip install -r requirements.txt && playwright install chromium
- Preflight: python -m framework.preflight
- Run: pytest --html=reports/report.html --self-contained-html
- Smoke only: pytest -m smoke

## Docs you maintain on every task
docs/sprints/sprint-XX.md, docs/decisions/ADR-XXX.md, docs/work-log.md,
docs/traceability.md, docs/BLOCKED.md, docs/handover.md

## Definition of done
Code committed on a branch, preflight passes, tests run, report generated,
docs updated, and results stated honestly (passed, failed, blocked, not run).
Never weaken assertions or edit tests just to make them pass.
