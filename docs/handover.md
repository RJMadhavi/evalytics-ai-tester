# Offline QA handover

From the repository root, use Python 3.12 with the installed cloud tools.

```bash
source /workspace/.evalytics-tools/venv/bin/activate
export PYTHONPATH=automation
python -m pytest automation/common/tests -q
python -m pytest --collect-only automation/ui/tests/test_m02_authentication_bdd.py -q
/workspace/.evalytics-tools/node_modules/.bin/markdownlint-cli2 "**/*.md" "#node_modules"
```

If the environment is missing, create an isolated Python environment outside the checkout and install automation/requirements.txt. Install markdownlint-cli2 separately. Check the working directory and PYTHONPATH if imports fail.

Compare collected names with [the six bindings](traceability.md#scenario-bindings). Collection verifies discovery only. Read the [sprint record](sprints/sprint-03.md) for case outcomes. Investigate any change in IDs or scenario counts before updating totals.

Live startup remains unavailable. For a tenant change, obtain written scope, review the exact HTTPS origin with the maintainer and reconcile the profile and both allowlists before offline validation. Never substitute credentials for authorization. See [holds](BLOCKED.md).

## Sprint 04 rehearsal

Refresh the active virtual environment with `python -m pip install -r automation/requirements.txt`. Run `PYTHONPATH=automation python -m common.preflight` from the repository root. Exit 2 with BLOCKED and zero executions is expected. The JSON gives a count only. Review [the outstanding checks](sprints/sprint-04.md) privately. No credentials are needed for the rehearsal.

For future local input, use the three keys in .env.example in an ignored root .env. Process values take precedence. Never commit values. Confirm config/allowed_hosts.yaml with the human maintainer and config/approved_login_path.txt against owner evidence. The page route does not prove the submission endpoint.

After merge, configure required reviewers and main-only deployments for the pilot-review environment before dispatching Offline pilot rehearsal from main. Keep secrets out of this job. It verifies the hold, stores a temporary count-only report on the runner and never starts a browser. A green rehearsal does not authorize a live run.

Before sprint review, run `python scripts/check_sprints.py` and follow [the lifecycle](sprint-working-guide.md#6-required-sprint-lifecycle).

## Sprint 05 · Run TC0101 offline

From the repository root activate the virtual environment, then run the following commands with live mode unset. The rehearsal uses system Chromium or Google Chrome when available. Otherwise install Chromium with `python -m playwright install chromium`.

```bash
python -m pip install -r automation/requirements.txt
PYTHONPATH=automation python -m pytest automation/rehearsal -q
```

Expect three runs of one synthetic BDD scenario and seven component checks. No tenant credentials are required. A fixture discovery error mentioning _arg2fixturedefs indicates a pytest compatibility problem. Refresh the pinned requirements and rerun the scenario. See the [component contracts](automation/OWNER-DASHBOARD-PILOT.md).

The full rehearsal now includes three subject examples and one batch example (14 checks total). Run only these with `PYTHONPATH=automation python -m pytest automation/rehearsal/test_creation.py -q`. All four start from an assumed owner session and use intercepted forms on academy.invalid. Their synthetic routes and selectors are unsuitable for live submission.
