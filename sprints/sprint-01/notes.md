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
  - EVA-TC0042 — P0
  - EVA-TC0048 — P0
  - EVA-TC0046 — P1; public landing page and sign-in page remain available, but authentication for the pending academy is denied with the invalid login/password message and protected academy resources remain inaccessible.
- TC0046's test description and expected results were refined based on the QA owner's workflow clarification.
- M01 review continues for the remaining cases; no test execution has occurred.
- No M01 test cases have been executed.

### 4. Outstanding Work

- Complete M01 priority review.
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

Continue the M01 priority review, then proceed to M02, M03 and M18.
