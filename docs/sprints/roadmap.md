# Plug-and-play delivery roadmap

## Release outcome

A tester on a clean machine supplies `EVALYTICS_BASE_URL`, `EVALYTICS_USERNAME` and `EVALYTICS_PASSWORD` through environment variables or an ignored .env. No source edits or credential prompts. An operator maintains the approved host and run controls separately. Invalid configuration stops before network access. Only after offline checks may an expressly authorized login preflight contact the exact tenant. Failed preflight starts zero scenarios. One command runs only reviewed existing IDs and produces a sanitized report with reasons for every exclusion.

**Release measure** — reconcile every [inventory](../audit.md) ID exactly once in traceability, preserve scenario-level detail, and demonstrate one approved end-to-end case on a clean setup. Never count blocked cases as passes. A fully blocked rehearsal is useful offline evidence and cannot establish live readiness.

## Sprint 03 review proposals

- Use the 218 Markdown IDs as the working baseline. Preserve the workbook as a secondary report and retain retired ID history. Confirm the reconciliation before freezing the inventory.
- Assign allowlist maintenance to Madhavi Joshi as QA owner, subject to her acceptance. The application owner controls authorized scope. The human operator verifies the host, login path, exam schedule, contact availability, remaining limits and absence of overlapping runs before dispatch.
- Track implementation, eligibility and execution results independently. Link each scenario to its case without counting a case more than once.

## Backward plan

Read downward for dependencies. Deliver upward from S03, continuing the existing S02 records. All delivery sprints are proposed. Each row is a separate PR and owner review. No new product cases, tenant expansion or framework replacement.

| Sprint and milestone | Existing scope and work | Acceptance and main risk |
|---|---|---|
| S07 · Operator handover | Approved subset from S05, initially EVA-TC0101 only. Document installation, preflight, smoke and full selection, reports, troubleshooting, stop procedure and human host review in handover.md. | A second tester reproduces setup without code edits, explains blocked IDs and reconciles totals. Verify current authorization, human dispatch and private execution evidence before release. If approval expires, hold release. |
| S06 · Repeatable reporting and CI | Same subset plus offline representation of EVA-TC0104–0106. Extend existing JSON/redaction to unique run reports, self-contained HTML and restricted evidence. Keep PR CI offline. Extend the protected manual job from S04 with sanitized artifact upload. | Rehearse failed preflight and report production offline. Separate case outcomes from scenario counts. Detect report-write failures. Verify no secrets in logs, HTML, screenshots or traces. Suppress unsafe capture. Recheck changed areas on dispatch. |
| S05 · First live functional pilot | EVA-TC0101 only if confirmed functional. Reuse LoginPage, existing BDD conventions and fixtures. Map full owner login, academy routing and dynamic dashboard expectations. Use the same approved login observation for preflight and case evidence where valid. | Offline collection maps the ID once. After all gates pass, a human operator dispatches the deterministic GitHub Actions job. Record the actual result, IST time, commit and sanitized evidence. A skip or block leaves the live milestone open. No fixed dashboard counts, second tenant, repeated login or weakened oracle. If the full case cannot be demonstrated on the authorized origin, retain BLOCKED. No substitution. |
| S04 · Fail-closed startup | EVA-TC0101 preconditions and EVA-TC0104–0106 exclusions. Pin the existing stack, align documented commands and adapt current profile, scope, window and secret helpers to the three inputs. Reconcile agents.md with the proposed credential names before implementation. Resolve exact UI wording without widening scope. Prepare a protected manual GitHub Actions job with scoped secrets, a shared execution lock, verified usage limits, stop controls and private reporting. Rehearse it offline. Require current permission, exact HTTPS origin and approved login path before browser use. | Offline review shows missing, mismatched or expired inputs stop before contact. Recheck limits before each case and during navigation. Deny other destinations and unapproved writes. Preserve stop rules and prevent bypass through legacy entry points. No real login during development. |
| S03 · Freeze scope and traceability | All 218 provisional rows, especially EVA-TC0041→0042, 0049 and 0113. Reconcile workbook and matrix with owner. Map ID → feature/scenario → pytest binding → READY, BLOCKED or NOT AUTOMATED → reason. Link legacy story overlaps separately. | Every retained ID appears once. Six M02 scenarios remain tied to three blocked IDs. Resolve functional login classification and human host ownership before enabling any path. Disagreement leaves the affected ID blocked. |
| Phase 0 · Baseline | [Audit](../audit.md), [blocks](../BLOCKED.md), roadmap and [log](../work-log.md). | Static review complete. No framework edits or tenant execution. |

## Delivery controls

For each sprint, plan the exact IDs, build on the previous PR, run only permitted validation, report outcomes, update the sprint record and deliver for review. Record risks, decisions, evidence, retrospective and unresolved questions at close. Keep historical sprints intact. Reassess authorization before each live action and share feature scope with the owner in advance. Keep manual-only, destructive, billing, multi-tenant and deferred work outside automation. Any future selection must come from the reconciled inventory and pass the same review.

## Sprint progress

[S03 offline review](sprint-03.md) completed on 25 December 2026. Inventory acceptance and pilot eligibility remain open.

[S04 rehearsal](sprint-04.md) passed locally. S05 live execution depends on closing the listed controls.

Use the [eight-stage lifecycle](../sprint-working-guide.md#6-required-sprint-lifecycle) for every sprint. Each summary links to the underlying sprint folder.

[S05](sprint-05.md) delivered the offline mapping. The human-run live milestone remains open.

## After the baseline automation is complete

Revisit these dashboard variations only after the other inventory tests are automated. Compare with existing login rehearsals before adding cases.

- [ ] Fresh academy with four zero totals and “No subjects yet”.
- [ ] Subjects without enrolled students.
- [ ] Enrolled students without completed tests.
- [ ] Populated academy with current counts.
- [ ] First subject creation replaces the empty state.
- [ ] Last subject removal restores the empty state (use a disposable fixture).
- [ ] New Subject and Create First Subject open the same workflow.

Sprint 05 now exercises the first-subject transition and both dashboard entry buttons offline under EVA-TC1801. Retain the checklist for live regression.

### Live conversion order

1. Review the three smoke bindings and run the supervised batch.
2. Verify the two actual save contracts, synthetic inputs and success views before adding writes.
3. Work through remaining eligible functional cases by priority in [traceability](../traceability.md). Keep manual-only and out-of-scope cases outside live automation.
