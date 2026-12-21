# Plug-and-play delivery roadmap

## Release outcome

A tester on a clean machine supplies TENANT_URL, TENANT_USERNAME and TENANT_PASSWORD through environment variables or an ignored .env. No source edits or credential prompts. An operator maintains the approved host and run controls separately. Invalid configuration stops before network access. Only after offline checks may an expressly authorized login preflight contact the exact tenant. Failed preflight starts zero scenarios. One command runs only reviewed existing IDs and produces a sanitized report with reasons for every exclusion.

**Release measure** — reconcile every [inventory](../audit.md) ID exactly once in traceability, preserve scenario-level detail, and demonstrate one approved end-to-end case on a clean setup. Never count blocked cases as passes. A fully blocked rehearsal is useful offline evidence and cannot establish live readiness.

## Backward plan

Read downward for dependencies. Deliver upward from S03, continuing the existing S02 records. All delivery sprints are proposed. Each row is a separate PR and owner review. No new product cases, tenant expansion or framework replacement.

| Sprint and milestone | Existing scope and work | Acceptance and main risk |
|---|---|---|
| S07 · Operator handover | Approved subset from S05, initially EVA-TC0101 only. Document installation, preflight, smoke and full selection, reports, troubleshooting, stop procedure and human host review in handover.md. | A second tester reproduces setup without code edits, explains blocked IDs and reconciles totals. Require separate live permission and private execution evidence before release. If approval expires, hold release. |
| S06 · Repeatable reporting and CI | Same subset plus offline representation of EVA-TC0104–0106. Extend existing JSON/redaction to unique run reports, self-contained HTML and restricted evidence. Keep PR CI offline. Plan a separately approved manual job with protected environment, TENANT_* secrets, one shared execution lock and sanitized upload. | Rehearse failed preflight and report production offline. Separate case outcomes from scenario counts. Detect report-write failures. Verify no secrets in logs, HTML, screenshots or traces. Suppress unsafe capture. Recheck changed areas on dispatch. |
| S05 · First functional BDD mapping | EVA-TC0101 only if confirmed functional. Reuse LoginPage, existing BDD conventions and fixtures. Map full owner login, academy routing and dynamic dashboard expectations. Use the same approved login observation for preflight and case evidence where valid. | Offline collection maps the ID once. No fixed dashboard counts, second tenant, repeated login or weakened oracle. If the full case cannot be demonstrated on the authorized origin, retain BLOCKED. No substitution. |
| S04 · Fail-closed startup | EVA-TC0101 preconditions and EVA-TC0104–0106 exclusions. Pin the existing stack, align documented commands and adapt current profile, scope, window and secret helpers to the three inputs. Resolve exact UI wording without widening scope. Require current permission, exact HTTPS origin and approved login path before browser use. | Offline review shows missing, mismatched or expired inputs stop before contact. Recheck limits before each case and during navigation. Deny other destinations and unapproved writes. Preserve stop rules and prevent bypass through legacy entry points. No real login during development. |
| S03 · Freeze scope and traceability | All 218 provisional rows, especially EVA-TC0041→0042, 0049 and 0113. Reconcile workbook and matrix with owner. Map ID → feature/scenario → pytest binding → READY, BLOCKED or NOT AUTOMATED → reason. Link legacy story overlaps separately. | Every retained ID appears once. Six M02 scenarios remain tied to three blocked IDs. Resolve functional login classification and human host ownership before enabling any path. Disagreement leaves the affected ID blocked. |
| Phase 0 · Baseline | [Audit](../audit.md), [blocks](../BLOCKED.md), roadmap and [log](../work-log.md). | Static review complete. No framework edits or tenant execution. |

## Delivery controls

For each sprint, plan the exact IDs, build on the previous PR, run only permitted validation, report outcomes, update the sprint record and deliver for review. Record risks, decisions, evidence, retrospective and unresolved questions at close. Keep historical sprints intact. Reassess authorization before each live action and share feature scope with the owner in advance. Keep manual-only, destructive, billing, multi-tenant and deferred work outside automation. Any future selection must come from the reconciled inventory and pass the same review.
