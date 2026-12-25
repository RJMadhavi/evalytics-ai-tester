# Sprint 03 · Inventory reconciliation

**25 December 2026 · Offline review complete, decisions pending**

## Plan and acceptance

Account for every current case in the 18 feature tables exactly once. Compare IDs against the workbook and Sprint 01 matrix independently, retain priority provenance, and verify each explicit BDD binding against pytest collection. Preserve original tests and historical records.

## Review

| Source | IDs | Difference from current Markdown |
|---|---:|---|
| [Workbook](../test-inventory/Evalytics_Master_Candidate_Test_Case_Inventory.xlsx) | 217 | Includes retired TC0041, lacks TC0049 and TC0113 |
| [Sprint 01](../../sprints/sprint-01/p0-p1-test-readiness-matrix.md) | 217 | Lacks TC0113 only |
| [Feature tables](../test-inventory/features/) | 218 | TC0041 consolidated into TC0042, TC0049 covers recovery, TC0113 split from TC0112 |

The [matrix](../traceability.md) preserves all 217 historical priority dispositions. Leave TC0113 unranked for owner review. Its concurrent sessions conflict with the one-browser limit. No M05b rows enter the count.

TC0104 and TC0105 have one binding each. TC0106 has four. All six remain restricted. The other 215 cases have no explicit BDD mapping. EVA-S0021 overlaps public navigation and EVA-S0022 overlaps registration in M01. Neither proves full case coverage.

## Execution and risks

Live cases passed 0, failed 0, not run 218. All 218 are blocked for live execution. A block is a reason, not another outcome. No browser or live preflight ran.

Before Sprint 04, review [the baseline proposal](../decisions/ADR-001-inventory.md), confirm who maintains the allowlist and reconcile the conflicting configuration contracts. TC0101 remains conditional on the full dashboard and academy expectations fitting functional scope without isolation testing.

## Retrospective

Equal totals hid different ID sets. Compare both directions on each revision and recheck linked rows when feature tables move. Preserve case-level outcomes when scenarios expand.

See the [sprint folder](../../sprints/sprint-03/) for the plan, diary, burndown, review and retrospective.
