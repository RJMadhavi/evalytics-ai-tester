# Sprint 1 retrospective

**Recorded:** 2026-12-09
**Sprint:** 2026-11-28 to 2026-12-07
**Sprint outcome:** Partially Achieved — Closed with carryovers

## What went well

- The feature-based inventory and one-tab-per-feature workbook gave the team a structured coverage baseline.
- The P0/P1 readiness matrix made priority and execution readiness separate concepts; the matrix records that a high-priority case is not automatically executable.
- Feature-by-feature review PRs (M01 PR #31 and M02 PR #34) preserved review boundaries and traceability.
- QA-owner observations were recorded with provenance and exact UI wording where available, rather than being represented as formal test execution.
- The defect-reporting and verification workflow was documented in PR #33, with Issue #32 used as the first tracked M02 issue.
- The application repository remained read-only.

## What did not go well / constraints observed

- Sprint 1's original goal was broader than the work evidenced by the closeout: not all planned P0/P1 modules were reviewed, no formal exploratory test execution was recorded, and the AI reasoning question set was not evidenced as started.
- The plan retained placeholder work-item IDs and an unresolved theme discrepancy.
- Actual hours and daily remaining-effort estimates were not recorded, so velocity and a meaningful burndown cannot be calculated.
- Work continued after the planned sprint end. The 2026-12-08 and 2026-12-09 entries are explicitly post-sprint follow-up.
- The authorization document remains Draft, preventing live execution and security testing under the project's authorization rules.
- Some M02 product rules remain unknown; the remaining lockout/concurrent-session coverage is deferred.

## Start / stop / continue

| Start | Stop | Continue |
|---|---|---|
| Confirm sprint dates, capacity, commitment and selected backlog IDs before the sprint begins. | Do not leave placeholder IDs or unresolved plan fields as if they were committed work. | Use a dedicated review PR for each feature's test-inventory changes. |
| Record actual session hours and a remaining-effort estimate when available. | Do not infer hours, execution results, requirements or authorization from discussion alone. | Separate test priority, design readiness and execution status. |
| Select a smaller sprint goal and explicit feature-level acceptance criteria. | Do not treat a draft authorization or verbal permission as approval to run tests. | Preserve exact UI messages and distinguish owner-reported observations from QA-executed evidence. |

## Improvement actions

| Action | Owner | Due date | Status | Evidence / follow-up |
|---|---|---|---|---|
| Confirm written testing authorization, environment, permitted test types, limits and stop contact. | Application owner / QA owner | Before any live execution | Open — authorization document remains Draft | `docs/governance/AUTHORIZATION.md` |
| Confirm Sprint 2 dates, capacity, commitment and backlog items before committing scope. | QA owner | Before Sprint 2 baseline | Pending | Sprint 2 plan |
| Add actual hours and remaining-effort estimate to each work-session note when tracked. | QA owner | Each work session | Process action — start in Sprint 2 | Sprint 2 notes and burndown |
| Map reviewed test cases to verified backlog stories and acceptance criteria. | QA owner | During feature review | Open | Feature inventory and review PRs |
| Revisit deferred M02 lockout/concurrent-session cases after explicit written scope is confirmed. | QA owner / application owner | Later sprint; not scheduled | Deferred | M02 inventory; PR #35 remains open |

## Follow-up from Sprint 0 retrospective

- Owner confirmation of load limits, seat limit and quiet hours: Open — written confirmation required.
- Review PR #1 and decide merge, reuse or close: No disposition verified in Sprint 1 records; carry forward for backlog reconciliation.
- Add Markdown link check to CI: Not verified as delivered.
- Add README/plan synchronization to Definition of Done: Not verified as delivered.
- Record remaining effort during work sessions: Not consistently recorded; continue as a Sprint 2 process improvement.
