---
sprint: S02
theme: Risk-prioritized test design and automation foundation
start: 2026-12-09
end: 2026-12-22
capacity_hours: "56-70 planned availability"
committed_hours: TBD
status: Planning — for review
---

# Sprint 2 plan

## Sprint window and capacity

- Dates: 2026-12-09 through 2026-12-22 (14 calendar days; two weeks from the confirmed start date).
- Daily availability: approximately 4–5 hours, as confirmed by the sprint owner.
- Planned availability: 56–70 hours across the sprint.
- Committed hours: TBD. Availability is not a commitment; record actual time in the sprint notes.
- Sprint owner: Madhavi.

## Sprint goal

Advance risk-prioritized test-case design and begin building a maintainable Evalytics-specific automation foundation. Complete as many well-defined test cases as the available time and requirements evidence support. Do not trade test quality or traceability for a case-count target.

## Scope and priorities

### Test-case review

Prioritize remaining P0 modules first, then P1 modules as capacity allows:

1. M18 — Multi-tenancy Isolation (P0).
2. M09 — Exam Scheduling (P0).
3. M10 — Exam Taking (P0).
4. M11 — Results and Analytics (P0).
5. Other P1 modules selected after reviewing dependencies and existing inventory.

M02 TC0112 and TC0113 remain deferred carryovers. They are not silently dropped.

### Explicitly deferred

- M03 — Roles and Approvals: deferred for this sprint while the tester conducts further requirements research. Existing inventory remains in scope for a future review; do not mark the module skipped or remove its cases.
- Do not select additional modules as committed work until their dependencies and available capacity have been reviewed.

### Automation workstream

1. Review the current automation structure in the QA repository and the open automation framework PR #1.
2. Compare the existing automation directories and identify overlap, gaps, and any conflicting approaches before deciding what to retain.
3. Review the safety guardrails, fixtures, configuration, Page Objects, test markers, reporting, and local unit-test coverage.
4. Agree on a single maintainable framework direction before adding duplicate implementations.
5. Develop and review a small initial set of automation code for suitable high-priority cases, subject to requirements clarity.
6. Validate only code and tests that do not contact the Evalytics application unless and until valid written authorization is confirmed.

PR #1 is open and unmerged at sprint planning. This plan does not approve merging it.

### Architecture decision recorded during Sprint 2

- Follow ADR-0006: keep the M02 functional pilot single-tenant on the fixed Madhavi's Academy tenant (`madhavis-academy`). Tenant identity is configuration, not generated test data; academy/tenant creation is excluded from this pilot.
- Preserve an extension point for future explicitly configured tenant profiles and cross-tenant test declarations. Parallel execution remains disabled pending review and approval.
- Keep tenant-isolation/security, performance, load, stress and soak capabilities separate, each behind its own applicable written authorization and execution limits. This architecture decision does not authorize those tests.

## Authorization and execution constraints

The current `docs/governance/AUTHORIZATION.md` is Draft and contains a one-day validity window dated 2026-11-18. It is not current authorization for Sprint 2. The authorization must be renewed and completed in writing by the application owner before application-facing functional, exploratory, UI, API, security, AI, or performance testing is executed.

Until that is confirmed:
- Test-case design, requirements review, code review, and local-only unit tests may proceed.
- Do not execute tests against the live Evalytics site.
- Do not submit forms, create or change application data, probe security controls, consume AI quotas, or run load/stress tests.
- Treat the numeric values in `docs/governance/CAPACITY-RULES.md` as proposals, not owner-approved limits.

The Evalytics application repository remains permanently read-only. All QA artifacts and automation changes belong in this QA repository.

## Planning and tracking

- Planned availability: 56–70 hours; do not pre-fill actual hours or burndown.
- Break work into feature-level review items and preserve existing EVA-TC identifiers.
- Record actual work dates, time spent, review decisions, blockers, and evidence in `notes.md`.
- Do not mark a test case passed/failed unless it has been formally executed with recorded evidence.
- Track design completion separately from automation development and formal execution.
- Carry forward unfinished work with its reason and current status.

## Definition of Done

A work item is complete only when its deliverable is reviewed and traceable:
- Test cases retain stable IDs and clear expected results, preconditions, and dependencies.
- Unverified behavior and requirement gaps are explicitly identified rather than guessed.
- Automation code follows the agreed framework and safety conventions, has been reviewed, and has local validation evidence where applicable.
- No application-facing execution is claimed without valid authorization and recorded run evidence.
- Sprint notes accurately distinguish completed, in-progress, blocked, and carried-over work.

## Risks and dependencies

| Risk / dependency | Impact | Response |
|---|---|---|
| Authorization is Draft and expired | Blocks application-facing execution | Obtain current written owner confirmation before any such test |
| Existing automation work may overlap or conflict | Rework or unsafe duplicate framework | Review current structure and PR #1 before implementation |
| M03 requirements are not sufficiently researched | Role/approval expectations may be guessed | Defer M03 and retain its inventory unchanged |
| Test-case count is uncertain | Pressure to lower review quality | Prioritize risk and requirements clarity; do not promise a fixed count |
| Actual time and daily progress are not yet known | Burndown/velocity cannot be calculated | Record actual time and remaining work as the sprint progresses |

## Review status

This is the initial Sprint 2 planning baseline for review. No work items are represented as completed, and no formal test execution is claimed.


## Additional planned work — automation framework reconciliation (2026-12-12)

This workstream refines the existing automation-foundation scope; it does not change the sprint dates or authorize application-facing execution.

### Objective
Establish one maintainable automation framework by reviewing the existing implementation and the changes introduced through PR #38 before adding further automation code.

### Today's proposed task plan

| Task | Planned effort | Deliverable / evidence | Status |
|---|---:|---|---|
| Review PR #1, including its tests, fixtures, configuration and workflows | 1.5 h | Component inventory and risk notes | Planned / review started |
| Compare PR #1 with the PR #38 safety foundation | 1.0 h | Overlap, gaps and incompatibility assessment | Planned / review started |
| Identify reusable components, duplication and architectural gaps | 1.0 h | Proposed single-framework structure | Pending |
| Prepare framework decision and next implementation steps | 0.5 h | Documented recommendation and follow-up backlog | Pending |
| Prepare comprehensive QA authorization request (Word and PDF) and send authorization email to application owner | 0.5 h | Authorization request documents and owner email; response pending | Completed (0.5 h actual) |
| **Total proposed planned effort** | **4.5 h** | **Review, decision and authorization-request work** | **One task completed; framework work remains in progress** |

These are task estimates for today's proposed plan. The authorization-request task has a user-confirmed actual effort of 0.5 hours. Other task estimates are not actual hours. Daily availability remains approximately 4–5 hours and is tracked separately. Committed effort remains subject to sprint-owner confirmation.

### Review boundaries and expected decisions
- Treat PR #38 as the current merged safety-foundation baseline.
- Treat PR #1 as open and unmerged; do not merge it as-is.
- Treat PR #39 as closed and unmerged; its proposed changes are not accepted baseline.
- Assess which PR #1 components (for example, Page Objects, pytest fixtures, data factories, student workflow, reports and traces) can be selectively reused without reintroducing unsafe defaults or duplicate framework structures.
- Preserve offline-only CI. Do not enable scheduled or manual application-facing workflows as part of this documentation/review task.
- Produce a recommendation for one framework layout and a sequenced implementation backlog. No code merge or application-facing test execution is included in this plan.

### Definition of done for this workstream
- PR #1 and PR #38 have been compared at the file/component level.
- Reusable, conflicting, obsolete and missing components are identified with evidence.
- One proposed framework direction is documented, including how existing tests and utilities would be migrated or retained.
- Follow-up tasks have clear scope, dependencies and estimates.
- Actual time and final outcome are recorded in sprint notes only after work is completed.

### Authorization constraint
Preparing and sending the authorization request does not grant permission to test the application. Repository review and offline-only design work may proceed. Application-facing tests remain blocked until the authorization record is current, complete and supported by written owner confirmation. This workstream does not amend or imply application-owner authorization.
