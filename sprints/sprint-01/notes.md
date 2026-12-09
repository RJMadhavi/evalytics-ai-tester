# Sprint 1 notes

Use this file as the work log for S01. Add one entry at the end of each work session. Keep entries factual and link evidence where possible.

Do not record credentials, real student information, private owner correspondence or sensitive security findings here.

## Work-session template

Copy this block for each session:

```text
## YYYY-MM-DD
Done:
Blocked:
Next:
Hours spent this session:
Estimated work remaining (hours):
Evidence:
```

## Documentation and review work — 2026-12-06

Done: Sprint 0 closeout documentation was merged to main. The sprint owner confirmed that Sprint 1 is already underway and that its schedule is 2026-11-28 through 2026-12-07. The owner also agreed to use approximately 23 h available capacity and approximately 20 h committed effort. Sprint 1 tracking-file setup was documented in a separate pull request.

Blocked / planning questions:
- Schedule, capacity and commitment were resolved by the sprint owner: 2026-11-28 to 2026-12-07, approximately 23 h available and 20 h committed.
- Work-item IDs remained placeholders; no matching Sprint 1 work items were confirmed in the plan.
- The original plan contains a theme discrepancy; it is preserved in the closeout record.
- Actual hours and historical remaining-effort values were not recorded.

Hours spent this session: Not recorded.
Estimated work remaining (hours): Not established.
Evidence: sprints/sprint-01/plan.md; Sprint 0 closeout PR #27.

## Work Log — Sprint 1 — 2026-12-06

### 1. Master Test Inventory

**Status: Completed**
- Consolidated 217 candidate test cases into a feature-based Excel workbook, with a separate tab for each in-scope feature, a summary tab and an explanation of the master inventory approach.
- PR #29 was reviewed and merged.
- The inventory represents proposed test coverage; it does not indicate that the cases have been executed.

### 2. P0/P1 Test-Readiness Matrix

**Status: Reviewed and merged; baseline accepted**
- Created the Sprint 1 P0/P1 Test-Readiness Matrix covering all 217 candidate test cases.
- Added proposed P0, P1, P2 and P3 classifications and documented readiness gates, execution constraints and known blockers.
- The initial shortlist was 140 proposed P0/P1 cases. Subsequent M01 review decisions brought the shortlist to 146.
- PR #30 was reviewed and merged. The matrix is accepted as the Sprint 1 planning baseline.

### 3. M01 — Academy Creation and Onboarding Review

**Status: Reviewed; PR #31 merged**
- Reviewed the 48 candidate cases and recorded case-level decisions.
- Consolidated TC0041 pending-state coverage into TC0042 notification coverage without losing coverage; added TC0049 as a replacement candidate.
- Retained TC0044 as out of scope pending product requirements.
- Updated priorities and expected-result clarifications as recorded in the M01 review-decision entry.
- PR #31, including the M01 inventory, Sprint 1 matrix and notes updates, was reviewed and merged.
- No M01 test cases were formally executed.

### 4. M02 — Authentication and Session Review

**Status: TC0101–TC0111 documented; PR #34 merged. Remaining security cases deferred.**
- Continued M02 review using QA-owner-provided observations and discussion.
- Documented TC0101–TC0111, including exact user-facing validation/authentication messages where available, remember-me label, session-expiry observations, logout/browser-Back behavior, password-reset UI and reset-link observations.
- Recorded QA Issue #32 for the logout/browser-Back observation; the issue's defect assessment is P2. PR #33 established the QA defect-reporting and verification workflow.
- PR #34 updated M02 authentication/session documentation, the Sprint 1 readiness matrix and work-session notes; it was reviewed and merged.
- The former combined TC0112 was proposed for separation into TC0112 account lockout and TC0113 concurrent sessions in PR #35. As of this closeout, PR #35 remains open and unmerged; the split is not yet part of main.
- On 2026-12-09, the QA owner asked to defer the remaining M02 security cases for a later sprint. Keep them as carryovers, not dropped coverage.

### 5. Execution, authorization and readiness

- Formal test execution results recorded for Sprint 1: 0.
- The readiness matrix baseline recorded 0 cases as execution-ready.
- `docs/governance/AUTHORIZATION.md` remains Draft with material scope, environment, validity and limit fields unconfirmed. No live test execution is authorized by this sprint closeout.
- No application repository modifications were made.

### 6. Closeout and carryovers — recorded 2026-12-09

Sprint 1 is **Partially Achieved — Closed with carryovers**. The inventory, readiness baseline, M01 review and M02 design review were advanced, but the full sprint goal was not met. The planned exploratory test execution and AI reasoning question-set start are not evidenced as completed. No actual-hours or velocity figures are available.

Carryovers:
- Continue feature-by-feature test-case review, beginning with M03 Roles and Approvals; then sequence remaining modules using module risk and dependencies.
- Defer M02 account-lockout and concurrent-session cases (TC0112/TC0113 split proposed in open PR #35) until later, with written authorization and explicit limits required before execution.
- Resolve outstanding M02 requirements and priority questions when that feature is revisited.
- Review remaining P0/P1 modules and update the readiness matrix through traceable PRs.
- Reassess execution readiness only after written authorization, environment, synthetic data, evidence and safety prerequisites are confirmed.
- Plan AI reasoning evaluation work only within confirmed AI quota and authorization constraints.
- Decide the disposition of the older automation-framework PR #1 if that remains in the backlog; no decision is asserted here.

Hours spent: Not recorded.
Velocity: Not calculated.
Evidence: PRs #29–#35; QA Issue #32; M01 and M02 feature inventories; Sprint 1 readiness matrix; authorization document.

## Post-sprint follow-up — 2026-12-08

This entry records work after the planned 2026-12-07 sprint end; it is not counted as Sprint 1 delivery.

Done:
- Continued M02 review and refined TC0101–TC0111 using QA-owner-provided observations.
- Captured exact login validation/authentication messages and the reported password-reset UI/link behavior.
- Documented logout/browser-Back behavior and linked QA Issue #32.
- PR #33 established the defect-reporting and verification workflow.

Blocked / not completed:
- Invalid/expired reset-link response, backend one-hour expiry enforcement, password-history policy, original reset-email details and some case priorities remain unresolved.
- No formal test execution; authorization remains Draft.

Hours spent this session: Not recorded.
Estimated work remaining (hours): Not established.
Evidence: PR #33; QA Issue #32; M02 review discussion.

## Post-sprint follow-up — 2026-12-09

Done:
- PR #34 was reviewed and merged. It records the M02 TC0101–TC0111 design updates and corresponding Sprint 1 readiness/work-log changes.
- Reviewed the combined M02 security case and approved splitting it into distinct account-lockout and concurrent-session cases. The proposed split is in PR #35, which remains open and unmerged.
- Decided to defer those remaining M02 security cases for a later sprint and continue test design with the next feature module.

Blocked / not completed:
- PR #35 awaits review/merge decision; do not describe the split as merged.
- The written authorization document remains Draft. No security test execution is permitted.
- Actual time spent and remaining effort were not recorded.

Next:
- Open Sprint 2 after its dates and capacity are confirmed.
- Continue feature-by-feature test-case review, starting with M03 Roles and Approvals.
- Preserve M02 lockout/concurrent-session cases as explicit carryovers.

Hours spent this session: Not recorded.
Estimated work remaining (hours): Not established.
Evidence: PR #34; PR #35; M02 inventory; AUTHORIZATION.md.
