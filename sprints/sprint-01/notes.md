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

## Sprint 1 documentation update — 2026-12-06

Done: Sprint 0 closeout documentation was merged to main. The sprint owner confirmed that Sprint 1 is already underway and that its schedule is 2026-11-28 through 2026-12-07. The owner also agreed to use approximately 23 h available capacity and approximately 20 h committed effort. Sprint 1 tracking-file setup is being documented in a separate pull request.

Blocked / planning questions:
- Schedule, capacity and commitment are resolved by the sprint owner: 2026-11-28 to 2026-12-07, approximately 23 h available and 20 h committed.
- Work-item IDs remain placeholders (EVA-S____, EVA-SP____, EVA-T____); no matching Sprint 1 work items are confirmed in this plan.
- The intended sprint theme remains to be confirmed.
- Sprint 0 carryovers need to be considered during Sprint 1 selection.

Next: reconcile the theme, selected work-item IDs and Sprint 0 carryovers. Add historical work-session details only where reliable records exist.

Hours spent this session: Not recorded.
Estimated work remaining (hours): Not established.
Evidence: sprints/sprint-01/plan.md; Sprint 0 closeout PR #27.

## Work Log — Sprint 1 - 2026-12-06

### 1. Master Test Inventory

**Status: Completed**

- Consolidated 217 candidate test cases into a feature-based Excel workbook.
- Organized the cases by feature, with a separate tab for each in-scope feature.
- Added a summary tab and an explanation of the master inventory approach.
- Reviewed and merged PR #29.
- The inventory represents proposed test coverage; it does not indicate that the cases have been executed.

### 2. P0/P1 Test-Readiness Matrix

**Status: Reviewed and merged; baseline accepted**

- Created the Sprint 1 P0/P1 Test-Readiness Matrix covering all 217 candidate test cases.
- Added proposed P0, P1, P2 and P3 classifications.
- Documented readiness gates, execution constraints and known blockers.
- Identified an initial shortlist of 140 proposed P0/P1 cases.
- Created PR #30; the QA owner reviewed and merged it. The matrix is accepted as the Sprint 1 baseline.

### 3. M01 — Academy Creation and Onboarding Review

**Status: In progress**

- Began reviewing the 48 candidate test cases under M01.
- Reviewed the proposed priority classifications and discussed their risk implications.
- User review decisions recorded during discussion:
  - EVA-TC0042 — P0; pending-state and owner approval-email coverage consolidated from TC0041.
  - EVA-TC0048 — P0; academy data isolation.
  - EVA-TC0046 — P1; public landing page and sign-in page remain available, but authentication for the pending academy is denied with the invalid login/password message and protected academy resources remain inaccessible.
  - Additional approved M01 priorities and expected-result clarifications are recorded in the consolidated M01 review-decision entry below.
- TC0046's test description and expected results were refined based on the QA owner's workflow clarification.
- M01 case-by-case review decisions are complete for the cases listed in the M01 review-decision entry below. The consolidated documentation update is being added to PR #31.
- No M01 test cases have been executed.

### 4. Outstanding Work

- Publish the completed M01 review decisions through PR #31 and obtain the QA owner's final review.
- Review the remaining feature modules.
- Incorporate approved decisions into the P0/P1 matrix.
- Reconcile Sprint 1 capacity, commitment, theme and work-item references.
- Select the first execution subset.
- Resolve authorization and environment readiness requirements.

### 5. Execution and Authorization Status

- Test execution results recorded: 0.
- Execution-ready cases: 0, according to the current matrix.
- Live testing remains subject to written authorization and the applicable environment and safety requirements.
- No application repository modifications have been made or authorized.

### 6. Next Planned Activity

Review the consolidated M01 documentation in PR #31; after it is accepted, proceed to M02, M03 and M18.


## M01 review decisions — consolidated for PR #31 — 2026-12-07

The QA owner reviewed the M01 cases in discussion. The following decisions are reflected in the feature inventory and readiness matrix; all remain design-only and unexecuted.

- EVA-TC0020 — P1: both sessions may see a subdomain as available; the conflict is detected when the second Create Academy submission occurs. The first submission succeeds; the second receives a clear no-longer-available message. At most one academy receives the host.
- EVA-TC0042 — P0: consolidated EVA-TC0041 pending-state coverage and EVA-TC0042 notification coverage. The academy remains internally Pending Approval and inactive; the owner does not see that internal state and cannot access the authenticated dashboard before approval. When approved, the owner receives an email confirming approval and providing the correct academy access information. TC0041 is merged into TC0042, not deleted as coverage.
- EVA-TC0043 — P1: an authorized approval activates the academy, and its assigned subdomain continues to resolve to the correct tenant; the owner can then sign in.
- EVA-TC0044 — Out of Scope, Pending Product Requirements: rejection workflow behavior is undefined. No rejection behavior is assumed or executed; retain the candidate for future reconsideration.
- EVA-TC0045 — P1: successful first owner login after approval establishes the owner session in the correct academy.
- EVA-TC0046 — P1: public landing page and sign-in page remain accessible for a pending academy, but authentication and protected-resource access are denied.
- EVA-TC0047 — P1: after successful first login, the owner lands on the Dashboard of their own approved academy. No unconfirmed setup checklist is assumed.
- EVA-TC0048 — P0: academy data isolation after provisioning.
- EVA-TC0049 — new candidate, P1: invalid credentials are rejected; normal password recovery restores an approved owner's access without another registration or approval and preserves the academy association.

The M01 candidate count remains 48: TC0041's coverage is consolidated into TC0042, and the new TC0049 is added as a replacement candidate. The overall master inventory remains 217 candidates. Four existing M01 cases (TC0020, TC0043, TC0045 and TC0047) move from proposed P2 to owner-reviewed P1; TC0049 is added as P1, while TC0041 is no longer a separate row. TC0044 remains in the inventory but is excluded from current scope pending product requirements. The matrix therefore records 216 prioritized candidates plus one out-of-scope candidate; the P0/P1 shortlist contains 146 cases.

No test execution occurred. Registration, approval and password-recovery tests remain subject to written authorization, approved environment, controlled test data and mailbox, and the applicable safety gates. No application repository changes were made.
