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

Only the supervised smoke suite below has a live entry point. For a tenant change, obtain written scope, review the exact HTTPS origin with the maintainer and reconcile the profile and both allowlists before offline validation. Never substitute credentials for authorization. See [holds](BLOCKED.md).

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

The full rehearsal now includes three subject examples and one batch example (16 checks total including two loopback transport checks). Run only these with `PYTHONPATH=automation python -m pytest automation/rehearsal/test_creation.py -q`. All four start from an assumed owner session and use intercepted forms on academy.invalid. Their synthetic routes and selectors are unsuitable for live submission.

## Manual owner login pilot

1. After review and merge to main, verify the evalytics-functional environment allows only protected main deployments, requires operator review and contains EVALYTICS_BASE_URL (exact HTTPS origin without trailing slash), EVALYTICS_USERNAME and EVALYTICS_PASSWORD for the synthetic owner. Do not provide these in dispatch fields.
2. Before dispatch, reserve the single tenant session in the shared operator log, exclude overlap with all other tools and confirm exam dates and emergency contact availability. Reserve one UI login and up to four page reads. This pilot calls no application APIs, AI, email or audit endpoints. The Actions concurrency group serializes only participating jobs. Operators coordinate other work. Do not proceed without that coordination or an available operator.
3. During Monday–Saturday 22:00–07:00 IST, excluding Sundays and exam dates, use Actions → Evalytics — Live Functional Tests → Run workflow → main → Login or ReadOnly. Choose one browser (start with Chromium), enter today's IST date, list exam dates and confirm the three checks. Leave time to finish before the window closes. A rerun is disabled.
4. Watch the run. Cancel immediately on a stop request, unexpected data, slow page or impact. Notify the owner privately with the time in IST and case on any stop condition. EVA_KILL=1 blocks new runs when set as an environment variable in GitHub Actions settings. It cannot cancel an active job. Use Cancel workflow for that.
5. Record the run link, actual usage and outcome in the shared log before releasing the reservation. The summary and optional one-day HTML and JSON contain fixed check labels, outcomes, durations and counts. A blocked or failed run requires investigation before another attempt. Never attach unredacted browser artifacts.

The pilot reads the login form, submits once, checks the real 302 Location and explicitly loads the dashboard with the same cookie jar after pacing. Scripts and subresources are disabled. The browser receives a 204 for the intercepted POST to prevent automatic redirect following. This checks the server redirect contract and static dashboard content only. It cannot establish native redirect behavior, JavaScript interactions, owner-only menus, absence of foreign records or agreement with independent totals. Do not promote a smoke pass to a full case pass.

### Selecting a batch and reading results

| Selection | Sequential checks in one session |
|---|---|
| Login | TC0101 landing |
| Subjects | Login, then TC1801 form inspection |
| Batches | Login, then TC0307 management page |
| ReadOnly | All three in the order above |
| OwnerFlows | Login, owner link destinations, subject draft and static batch form |
| QuestionBank | Login, MCQ draft, correct answer and metadata in the same unsaved form |

Use ReadOnly for the first supervised batch. The subject and batch checks navigate directly to reviewed paths. They do not click Save, create data or test menu navigation. Stop after the first error. Do not rerun a failed login without investigating.

Open the Actions run summary for each check and batch counts. With report retention enabled, download live-results and open index.html or import results.json. Blocked means preflight refused dispatch. Not run means no completed result arrived, including checks after an earlier failure. A runner crash or missing result fails the batch even if previous checks passed. No raw exception, page content or credentials are copied to reports.

### OwnerFlows

Select OwnerFlows in a separate supervised dispatch after the initial ReadOnly pilot. It reuses the same request budget. B13 inspects the rendered dashboard links, including hidden menu markup, without following those links. B14 fills synthetic QA_ data locally and checks the subject form target and line breaks. B15 looks for a POST form with one editable name input in the batch page markup. Neither creation request is sent.

The [route inventory](recon/sitemap.md) supplies provisional destinations. The form field names, button types and link markup still require live verification. A JavaScript-only menu or dialog can fail these checks because scripts remain disabled. Investigate the markup before classifying an application defect. Do not infer owner permissions or saved data from a passing result.

### QuestionBank

Select this manual suite only when the approved academy has one synthetic subject named `QA_Automation` with section `QA_Practice`. These are fixture conventions, not confirmed tenant records. Keep the existing exam, operator, concurrency and time checks. The run uses one login POST and four page reads including the subject list and editor.

The subject list must contain one visible link with that exact accessible name and a same-origin destination matching `/teacher/subjects/<positive integer>/questions`. Only that link supplies the ID for the new question page. No IDs are guessed. A missing fixture or different markup stops the run. Verify setup before classifying a failure as an application defect.

The [editor page object](../automation/ui/pages/question_editor.py) expects English labels for Question, Option A through D, Correct answer A through D, Difficulty and Section. It checks the four options, switches the radio selection from A to C, cycles E/M/H and selects the synthetic section. These selectors and values need confirmation on the actual editor. Script-dependent controls may be unavailable with scripts disabled. Closing the browser discards the draft. No save, AI generation or upload is attempted.
