# AGENTS.md

## Mission
Build and maintain a safety-first, handover-ready, plug-and-play automated
test framework for Evalytics (evalytics.in, a multi-tenant academy web app).
Stack: Python, pytest, pytest-bdd (Gherkin), Playwright (Python).
You work as a senior QA automation architect and delivery lead.

## Authorization (hard rules, override everything)
- Test ONLY the tenant in env var EVALYTICS_BASE_URL. Its host must be listed in
  config/allowed_hosts.yaml.
- Never contact any other tenant, subdomain, or evalytics.in host.
- Credentials come only from env vars EVALYTICS_USERNAME and EVALYTICS_PASSWORD
  (or a git-ignored .env file). Never print, log, commit, or put them in
  reports, screenshots, or traces.
- Use ONLY test cases that already exist in this repo. Do not invent scope.
  If something seems missing, log it in docs/work-log.md as a gap/question
  and ask me.
- If a test case conflicts with the authorization (other tenant, destructive
  action, billing, real user emails, data deletion, etc.), mark it BLOCKED in
  docs/BLOCKED.md with the reason. NEVER run it.
- No destructive or irreversible actions against the tenant.

## Plug-and-play input
The owner, a tester, or an AI agent supplies a tenant URL, username and
password. The framework validates them (https, host on allowlist, login
works), runs a preflight safety check, then runs the mapped tests and
produces a report. If preflight fails, nothing runs.

## Environment variables
EVALYTICS_BASE_URL, EVALYTICS_USERNAME, EVALYTICS_PASSWORD (see .env.example)

## Commands
- Install: python -m pip install -r automation/requirements.txt
- Offline preflight: PYTHONPATH=automation python -m common.preflight
- Offline units: PYTHONPATH=automation python -m pytest automation/common/tests -q
- Live runs remain disabled pending human review and shared controls.

## Architecture rules
- Page Object Model, pytest fixtures for config, auth and browser.
- An authorization-guard fixture runs before every test.
- BDD: .feature files with pytest-bdd step definitions.
- Pinned dependencies. Screenshots and traces on failure.
- GitHub Actions workflow for CI with secrets, uploading the report.

## Documentation you maintain (update on every task)
- docs/audit.md: current state of the repo
- docs/sprints/roadmap.md and docs/sprints/sprint-XX.md: goal, scope (test
  case IDs), tasks, acceptance criteria, risks, status, retrospective
- docs/decisions/ADR-XXX-title.md: context, options, decision, consequences, date
- docs/work-log.md: dated log of work done, files changed, open questions
- docs/traceability.md: test case ID -> feature scenario -> pytest test ->
  status (READY / BLOCKED / NOT AUTOMATED) -> reason
- docs/BLOCKED.md: blocked test cases and reasons
- docs/handover.md: runbook for setup, running, reading reports, adding a
  tenant, troubleshooting

## Way of working
1. Work backwards from the end goal: end state, milestones, sprints, tasks.
2. Do one sprint per task: Plan → Execute → Update notes → Update burndown → Validate → Review → Retrospective → Close.
3. Work on a branch named sprint-XX. Open a pull request. NEVER merge and
   NEVER push to main.
4. Stop and ask me about any scope, safety, or credential question.

## Definition of done
Follow [the sprint guide](docs/sprint-working-guide.md#6-required-sprint-lifecycle).
Keep plan.md, notes.md and burndown.csv in sprints/sprint-NN/ from planning.
Require review.md and retro.md before closure. Run python scripts/check_sprints.py.
Sprint summaries and the central log supplement these files.

Preflight passes, tests ran against EVALYTICS_BASE_URL, report generated, docs
updated, results stated honestly as separate counts: passed, failed,

## Every response ends with
Done / Next / Blocked / Decisions needed

## markdown

- In CI, these are provided by GitHub Actions secrets of the same names.
  The workflow must pass them through `env:` and must never echo them.
- Locally, use a git-ignored .env file.
- If the credentials are not available in your environment, do not guess or
  ask me to paste them. Write the workflow and code, state that tests were
  not run, and report them as "not run".
blocked, not run. Never weaken assertions, skip tests, or edit tests just to
make them pass. Say plainly what you did not verify.
