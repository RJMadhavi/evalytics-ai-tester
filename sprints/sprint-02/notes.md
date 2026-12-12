# Sprint 2 notes

## Sprint baseline

- Sprint: S02
- Dates: 2026-12-09 to 2026-12-22
- Daily availability confirmed by sprint owner: approximately 4–5 hours.
- Planned availability: 56–70 hours.
- Committed hours: not yet baselined.
- Sprint status: Planning — for review.

## Decisions

- M03 Roles and Approvals is deferred this sprint for further requirements research. Its inventory and existing test cases remain intact.
- Continue test-case review with risk-based priority, beginning with P0 modules.
- Begin automation by reviewing and reconciling the existing QA repository automation implementation and open PR #1 before adding or merging code.
- Application-facing execution is blocked until current written authorization is confirmed. The current AUTHORIZATION.md is Draft with an expired one-day validity window dated 2026-11-18.
- The Evalytics application repository remains read-only.

## Activity log

| Date | Activity | Time spent | Evidence / outcome |
|---|---|---:|---|
| 2026-12-09 | Sprint 2 planning baseline prepared | Not recorded | Planning branch / PR review |

## Daily updates

Add dated entries as work occurs. Record actual hours only; do not backfill estimates as actuals.

## Carryovers and blockers

- M02 TC0112 and TC0113 remain deferred from Sprint 1.
- M03 Roles and Approvals requires further requirements research.
- Current written testing authorization is not valid for application-facing execution.
- Automation framework direction requires review of current repository structure and PR #1.


## 2026-12-12 — planned work and initial framework review

### Today's proposed plan
Daily availability is approximately 4–5 hours. The proposed task plan is 4.0 hours; availability is not being treated as committed effort.

| Planned task | Planned effort | Status |
|---|---:|---|
| Review PR #1, including tests, fixtures, configuration and workflows | 1.5 h | Planned / review started |
| Compare PR #1 with the merged PR #38 safety foundation | 1.0 h | Planned / review started |
| Identify reusable components, duplication and architecture gaps | 1.0 h | Pending |
| Prepare framework decision and next implementation steps | 0.5 h | Pending |
| **Total** | **4.0 h** | **Proposed plan** |

Actual hours for December 12: not yet recorded. Do not count the planned 4.0 hours as actual effort.

### Initial review observations (read-only)
- PR #1 is open and unmerged. Its changed files include root-level pytest configuration and fixtures, application-facing smoke/integration/scheduled workflows, Page Object-based tests, student-creation automation and data/configuration utilities.
- PR #38 is merged and establishes the newer `automation/` structure, offline-only CI, authorization validation, exact-host/request guardrails, reporting safeguards and offline unit tests.
- PR #39 is closed and unmerged; its proposed changes are not part of the accepted baseline.
- PR #1's original workflow/configuration approach includes application-facing execution paths and defaults that must not be carried forward without review. Preserve the PR #38 offline CI and fail-closed safety direction.
- A single permanent automation framework is the working recommendation, subject to completion of the component-level comparison. Do not maintain parallel root-level and `automation/` implementations without a documented reason.

### Evidence
- [PR #1 — automation framework v2](https://github.com/RJMadhavi/evalytics-ai-tester/pull/1)
- [PR #38 — merged automation safety foundation](https://github.com/RJMadhavi/evalytics-ai-tester/pull/38)
- [PR #39 — closed, unmerged proposal](https://github.com/RJMadhavi/evalytics-ai-tester/pull/39)

### Daily actuals and closeout
- Actual hours: not yet reported.
- Completed deliverable: initial read-only comparison observations recorded above; full framework decision remains pending.
- Remaining work: complete file/component comparison, assess reusable components and conflicts, document the target architecture and implementation backlog.
- Scope changes: automation review is made explicit as a focused Sprint 2 workstream; no change to sprint dates or deferred M03 scope.
- Blockers: current application authorization record remains Draft/expired; this blocks application-facing execution, not repository review or offline-only planning.
