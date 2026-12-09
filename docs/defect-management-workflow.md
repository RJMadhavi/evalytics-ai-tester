---
id: EVA-DOC-DEFECT-001
title: Defect Management and QA Verification Workflow
status: Active process guidance
scope: Evalytics QA repository only
---

# Defect Management and QA Verification Workflow

## 1. Purpose

This workflow defines how defects found while testing Evalytics are reported, assigned, investigated, fixed, retested, and closed. It applies to the **Evalytics QA repository** (`RJMadhavi/evalytics-ai-tester`) only.

The Evalytics application repository is a read-only source reference for QA. Do not create branches, commits, pull requests, issues, settings changes, or code changes in the application repository. Application fixes are owned by the application team.

## 2. System of record

- **GitHub Issue:** canonical defect report and developer discussion.
- **Issue comments:** chronological verification records for every QA retest, including failed retests and regression checks.
- **EvalyticsQA GitHub Project:** optional workflow board for triage and status visibility. Add the defect issue to the existing project; do not create a second board for the same purpose.
- **Test inventory:** retain the test case and its expected behavior. Link the defect issue from the relevant case/review notes.
- **Pull requests:** application fixes are linked by the application owner/developer when available. QA does not make changes in the application repository.

Do not maintain a second, conflicting copy of the defect's live status. The issue and its timeline are authoritative.

## 3. Defect identification

Assign each accepted defect a stable QA ID in the format `EVA-B####` (for example, `EVA-B0001`). Keep the GitHub issue number as a separate identifier. Include the feature/module and priority in the issue title when known:

`[EVA-B0001][M02][P2] Dashboard information remains visible after logout using browser Back`

Do not invent a defect ID for a suspected issue before it is accepted into the defect log. Avoid reusing IDs.

## 4. Lifecycle and responsibilities

| Stage | Owner | Required action | Record / exit condition |
|---|---|---|---|
| 1. Report | QA | Create an issue from the Bug template. Record environment, role, steps, expected/actual results, reproducibility, impact, evidence, and test-case traceability. | Issue exists with a stable EVA-B ID. |
| 2. Triage | QA, with app owner as needed | Confirm it is a defect candidate; check duplicates; assess severity (impact) and priority (order of work) separately. Mark unknowns explicitly. | Triage rationale and agreed priority are recorded. |
| 3. Assign | App owner / development lead | Assign the issue to the responsible developer and add it to the existing EvalyticsQA Project board. | Named owner and visible work status. |
| 4. Investigate and fix | Developer | Investigate, document confirmed cause (not just a hypothesis), implement fix in the application repository, and link the relevant app PR/commit in the QA issue. | Fix reference and developer notes are on the issue. |
| 5. Ready for QA | Developer | State the environment/build containing the fix, what changed, and any setup or data requirements. | QA has enough information to retest safely. |
| 6. Verify | QA | Retest the original reproduction steps; record build/environment, data used (sanitized), actual result, evidence, and pass/fail. Run relevant regression checks. | A dated verification comment is added for every attempt. |
| 7. Close or reopen | QA | Close only when acceptance criteria pass and evidence is recorded. Reopen if the defect remains or returns. | Closure rationale or a new failed verification record is present. |

A developer marking an issue “fixed” does not mean QA has verified it. Keep the issue open until QA verification is successful, unless the agreed disposition is duplicate, not planned, or another documented non-fix outcome.

## 5. Severity and priority

Use the repository's agreed scales and record the rationale.

- **Severity** describes the impact of the defect on users, data, security, or business operation.
- **Priority** describes how urgently the defect should be addressed relative to other work.

Do not infer priority solely from severity. QA may propose an assessment; distinguish it from a priority confirmed by the application owner. If information is insufficient, use “Not yet assessed” rather than guessing.

## 6. Verification record requirements

For each retest, add a new issue comment based on `docs/templates/defect-verification-record.md`. Never overwrite or silently replace an earlier failed verification record.

A verification record must state:
- defect ID and issue number;
- test case ID(s);
- date/time, tester, environment and build/version;
- fix PR/commit reference, if supplied;
- exact verification scope and steps;
- expected and actual results;
- outcome: PASS, FAIL, BLOCKED, or PARTIAL;
- evidence links or why evidence is unavailable;
- regression checks and outcome;
- next action and who owns it.

Use sanitized evidence only. Do not attach credentials, cookies, tokens, real student data, or unrestricted HAR/network captures.

## 7. Retest outcomes and state transitions

- **PASS:** original defect behavior is no longer observed in the stated build; required regression checks pass. QA may recommend closure.
- **FAIL:** original behavior remains or a related failure is observed. Keep/reopen the issue and describe the reproducible result.
- **BLOCKED:** verification could not be completed (for example, fix not deployed or environment unavailable). Keep the issue open; record the blocker.
- **PARTIAL:** only part of the agreed scope was verified. Keep the issue open unless remaining scope is explicitly split and tracked.

If a defect reappears after a passing verification, reopen the same issue when it is the same underlying behavior. Create a separate issue when it is a distinct defect, and cross-link them.

## 8. Project board guidance

Use the existing **EvalyticsQA** GitHub Project board referenced by the repository README. Add each defect issue to that board and use its status field to reflect the lifecycle (for example: Triage, Ready for Dev, In Progress, Ready for QA, QA Failed, Done). These are suggested workflow stages; map them to the board's existing fields/options rather than changing board configuration without review.

The issue remains the authoritative record. A board status is a summary, not a substitute for verification comments.

## 9. Current example

- QA defect ID: `EVA-B0001`
- GitHub issue: [#32 — Dashboard information remains visible after logout using browser Back](https://github.com/RJMadhavi/evalytics-ai-tester/issues/32)
- Related test case: `EVA-TC0109` (M02 — Authentication and Session)
- Current state: Open; QA-observed behavior recorded; developer investigation and QA verification are pending.

This is a user-observed finding documented by QA. Do not describe it as fixed, verified by QA, or an authentication bypass unless later evidence establishes that.

## 10. Guardrails

- This process documents findings and verification; it does not authorize testing activity.
- Follow `docs/governance/AUTHORIZATION.md` and the applicable safety gates before any test execution. Its current Draft status must not be treated as authorization.
- Do not perform live writes, account creation, security probes, load/stress tests, or AI quota-consuming actions without the required written authorization.
- Do not modify the application repository. Report findings and provide reproduction details to the application owner.
- Do not publish sensitive security details in a public issue. Use the approved private disclosure channel.
