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
| 2026-12-13 | Automation framework reconciliation: reviewed PR #1 and PR #38 as separate framework lineages; identified reusable safety/reporting foundations, unsafe legacy data/reporting patterns, overlap and coverage gaps. File-by-file reconciliation remains in progress. | Not recorded | Static review only; no application tests executed. PR #1 and PR #38 references recorded in the automation reconciliation discussion. |
| 2026-12-13 | Confirmed phased architecture: fixed single-tenant M02 pilot with an explicit future multi-tenant extension path; recorded ADR-0006. | Not recorded | ADR-0006 proposed for review through this documentation PR. |
| 2026-12-13 | Reviewed today's available chat history for actual time spent. | Not verifiable | No reliable start/finish timestamps or user-confirmed duration are available in the chat history; no hours entered as actual. See Sprint 2 burndown/time-tracking CSV. |

## Daily updates

Add dated entries as work occurs. Record actual hours only; do not backfill estimates as actuals.

## Carryovers and blockers

- M02 TC0112 and TC0113 remain deferred from Sprint 1.
- M03 Roles and Approvals requires further requirements research.
- Current written testing authorization is not valid for application-facing execution.
- Automation framework direction requires continued file-by-file review of PR #1 and PR #38; no framework code has been selected for wholesale reuse or implementation yet.
- Actual hours for 2026-12-13 cannot be reliably derived from the available chat history. The numeric actual-hours and remaining-hours fields are intentionally blank in the burndown/time-tracking CSV; do not treat message volume as elapsed time.
