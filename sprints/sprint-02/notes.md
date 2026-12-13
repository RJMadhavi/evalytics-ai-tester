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
- **2026-12-13 — ADR-0006 accepted:** M02 automation remains single-tenant on the fixed Madhavi's Academy tenant (`madhavis-academy`); no academy/tenant creation. Preserve a future explicit tenant-profile extension for multi-tenant work. Tenant-isolation/security and performance/load/stress/soak suites remain separate and require their own written authorization and limits. Parallel execution remains disabled pending review.

## Activity log

| Date | Activity | Time spent | Evidence / outcome |
|---|---|---:|---|
| 2026-12-09 | Sprint 2 planning baseline prepared | Not recorded | Planning baseline |
| 2026-12-13 | Automation framework reconciliation: reviewed PR #1 and PR #38 as separate framework lineages; identified reusable safety/reporting foundations, unsafe legacy data/reporting patterns, overlap and coverage gaps. File-by-file reconciliation remains in progress. | Included in 2.0 h daily total | Static review only; no application tests executed. PR #1 and PR #38 references recorded in the automation reconciliation discussion. |
| 2026-12-13 | Confirmed phased architecture: fixed single-tenant M02 pilot with an explicit future multi-tenant extension path; recorded ADR-0006. | Included in 2.0 h daily total | ADR-0006 proposed for review through this documentation PR. |
| 2026-12-13 | Daily work time recorded as 2 hours, as reported by the sprint owner. | **2.0 h total** | User-reported time; see Sprint 2 burndown/time-tracking CSV. |
| 2026-12-09 | Sprint 2 planning baseline prepared | Not recorded | Planning branch / PR review |
| 2026-12-12 | Prepared comprehensive QA testing authorization request in Word and PDF and sent authorization email to the application owner | 0.5 h | User-reported completion; owner response and formal authorization pending. Documents prepared locally; no authorization status change. |

## Daily updates

Add dated entries as work occurs. Record actual hours only; do not backfill estimates as actuals.

## Carryovers and blockers

- M02 TC0112 and TC0113 remain deferred from Sprint 1.
- M03 Roles and Approvals requires further requirements research.
- Current written testing authorization is not valid for application-facing execution.
- Automation framework direction requires continued file-by-file review of PR #1 and PR #38; no framework code has been selected for wholesale reuse or implementation yet.
- Current written testing authorization is not valid for application-facing execution; the new authorization request has been sent and owner response is pending.
- Automation framework direction requires review of current repository structure and PR #1.


## 2026-12-12 — planned work and initial framework review

### Today's proposed plan

Daily availability is approximately 4–5 hours. The proposed task plan is 4.5 hours; availability is not being treated as committed effort.

| Planned task | Planned effort | Status |
|---|---:|---|
| Review PR #1, including tests, fixtures, configuration and workflows | 1.5 h | Planned / review started |
| Compare PR #1 with the merged PR #38 safety foundation | 1.0 h | Planned / review started |
| Identify reusable components, duplication and architecture gaps | 1.0 h | Pending |
| Prepare framework decision and next implementation steps | 0.5 h | Pending |
| Prepare comprehensive QA authorization request (Word and PDF) and send authorization email to application owner | 0.5 h | Completed |
| **Total** | **4.5 h** | **Proposed planned effort; one task completed** |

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

- Actual effort recorded for December 12: 0.5 h for preparing the authorization request documents and sending the authorization email (user-reported).
- Other December 12 actual hours: not yet reported; do not treat the remaining planned estimates as actual time.
- Completed deliverable: comprehensive QA authorization request prepared in Word and PDF; authorization email sent to the application owner. Owner response and formal authorization remain pending.
- Remaining work: complete file/component comparison, assess reusable components and conflicts, document the target architecture and implementation backlog.
- Scope changes: added a 0.5 h authorization-request task to today's plan; the proposed plan total is now 4.5 h. No change to sprint dates or deferred M03 scope.
- Blockers: current AUTHORIZATION.md remains Draft/expired; the request email does not grant permission. Application-facing execution remains blocked until written owner approval is reviewed and the authorization record is completed and validated.
