# Work log

## 2026-12-21 · Phase 0

Reviewed main at 709b1d3. Added [audit](audit.md), populated [blocked register](BLOCKED.md), [roadmap](sprints/roadmap.md) and this log. Documentation only. No tests or tenant contact.

Open for owner review — should the 218 current feature IDs supersede the workbook baseline? Can EVA-TC0101 in full be classified as functional UI automation with a designated synthetic owner account? Who maintains the exact approved YAML entry and confirms the login path and live window? Keep execution disabled pending resolution. Do not provide credentials in review.

## 2026-12-23 · Phase 0 follow-up

Updated the release plan to require a human-triggered live functional pilot after the safety checks. Recorded the proposed Markdown baseline, allowlist ownership and existing EVALYTICS credential names for review. Full TC0101 eligibility remains open. No framework changes or tenant contact.

## 2026-12-25 · Sprint 03

Updated the audit, holds and roadmap. Added the [matrix](traceability.md), [review](sprints/sprint-03.md), [inventory proposal](decisions/ADR-001-inventory.md) and [handover](handover.md). Verified 218 source links and six bindings against collection. Offline units passed 129, failed 0. No live cases ran. Confirm the inventory, TC0113 priority, allowlist maintainer and TC0101 scope.

## 2026-12-25 · Sprint 04

Built the [offline pilot gate](decisions/ADR-002-offline-pilot.md), tests and manual rehearsal. Updated operator instructions, audit, matrix, holds, roadmap and handover. [Results and open controls](sprints/sprint-04.md) include 144 passing units and zero tenant executions. Confirm the operator host and login POST route privately before further review.

## 2026-12-25 · Sprint lifecycle reconciliation

Applied the [eight-stage lifecycle](sprint-working-guide.md#6-required-sprint-lifecycle) to operator instructions and automation. Restored Sprint 02 review and retrospective and the documented partial 12 December actual. Added separate Sprint 03 and 04 records. Unknown hours remain blank. Sprint 04 is open. Sprint file checks were introduced here. See the selective CI follow-up below.

## 2026-12-25 · Selective CI

PR #52 now selects checks by path on opening, reopening or marking a PR ready. Later commits require local validation or a fresh manual CI dispatch against the updated branch. Manual CI runs all offline groups.

## 2026-12-25 · Sprint 05 menus

Updated the isolated dashboard and [menu contracts](automation/OWNER-DASHBOARD-PILOT.md) in PR #55. Recorded role ambiguity and added a check for missing profile Logout despite a matching main menu item. No tenant contact.

## 2026-12-25 · Sprint 05 dashboard follow-up

Updated the [pilot](automation/OWNER-DASHBOARD-PILOT.md) with operator-provided routes and labels. Kept owner-specific verification synthetic. Recorded no credentials or personal data. Live preflight remains blocked.

## 2026-12-25 · Sprint 05

Opened sprint-05 with baseline cd3a367. Added the [framework design](automation/OWNER-DASHBOARD-PILOT.md), isolated B7, component tests, selective browser CI, updated mapping and handover. [Interim review](sprints/sprint-05.md) records the runtime dependency fix and outstanding live controls. No live execution.

## 2026-12-25 · Sprint 05 issue review

After PR #53 merged, checked nine open issues against main at 8d54e85. Closed #5 as completed and #7 and #14 as not planned. Those two retain unchecked or partial evidence and use Backlog with disposition not_planned under the existing status vocabulary. Exclude them from sprint selection. No history was deleted.

Keep #4 open for Projects verification, #8–10 for approved walkthrough and evidence work, and #15 for estimate revision. [Defect #32](https://github.com/RJMadhavi/evalytics-ai-tester/issues/32) remains open until a fix and documented manual retest under the [defect workflow](defect-management-workflow.md). TC0101 does not cover TC0109.

## 2026-12-26 · Sprint 05 empty dashboard

Added independent subject and enrollment expectations to B7 in PR #55. Preserved one inventory ID and one scenario. See the [fixture assumptions](automation/OWNER-DASHBOARD-PILOT.md#empty-academy).

### 2026-12-26 · Sprint 05 creation BDD

Registered EVA-TC1801 with owner approval and reused EVA-TC0307. Added creation.feature and test_creation.py, updated traceability and sprint records, and deferred the dashboard checklist in the roadmap. Both new scenarios passed in isolated Chromium after replacing an intercepted redirect that failed offline with a scripted return to the list. All 219 Markdown IDs match traceability. Sprint records validated. No live requests. Real creation forms and record handling remain open.

### 2026-12-27 · EVA-TC1801

Expanded creation.feature to three subject examples, moved creation controls into CreationPage and reused DashboardMenus. Updated M19, traceability and sprint records. All 14 offline Chromium checks passed and sprint validation passed. No live submissions. Confirm Subjects list controls, actual save path and success view before live execution.

### 2026-12-27 · Manual owner login

Aligned allowlists and added a manual-only workflow, B10 login smoke binding, redacted summary and loopback transport checks. Validated 166 local checks and sprint records. Direct live selection outside dispatch failed closed before tenant contact as expected. No live result. Environment settings could not be read. Review operator coordination and protection rules before dispatch.

### 2026-12-27 · Live batch and reports

Extended PR #58 with a fixed suite catalog, B11 and B12 read-only checks, per-check HTML and JSON and the Actions summary. 169 local checks passed including loopback browser transport. Sprint records validated. The local preflight report recorded three blocked checks and zero executions. Monday dispatch remains manual and conditional. No tenant contact.

### 2026-12-28 · Owner navigation and creation preparation

Added OwnerFlows to the manual workflow, catalog, feature and page objects. Verified selection order for ReadOnly and OwnerFlows, four distinct result rows, rejected mismatched destinations and validated sprint records. 173 local tests passed. No live run or record creation. Review the provisional DOM mappings after the pilot.

### 2026-12-28 · QuestionBank

Added B16–B18, the editor page object, manual selection and batch reporting coverage. The initial run exposed an exact-label mismatch for the dropdowns. Selecting by combobox role and accessible name fixed it. All 179 local checks passed, including loopback transport and rejection of unexpected destinations. Sprint records and collection order validated. No tenant contact. Verify fixture availability and live controls before dispatch.
