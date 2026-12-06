---
sprint: S01
theme: Baselines and the private test environment
start: 2026-11-28
end: 2026-12-07
capacity_hours: 23
committed_hours: 20
---

# Sprint 1 plan

- Dates: 2026-11-28 to 2026-12-07 (as confirmed by the sprint owner)
- Theme: Test design and manual functional baseline
- Goal: P0 and P1 areas have reviewed test cases and a first round of exploratory testing, and the AI reasoning question set is started.
- Capacity: approximately 23 h available. Committed effort: approximately 20 h, leaving about 3 h as a buffer.

## Committed items

These are proposals. Match them to the stories you create on the board.

| Item | Title | Priority | Estimate (h) |
|---|---|---|---:|
| EVA-S____ | Test cases for P0 modules: M02, M09, M10, M11, M18 (traceability to modules.yaml) | P0 | 6 |
| EVA-S____ | Test cases for P1 modules: M03, M04, M08 | P1 | 3 |
| EVA-S____ | Exploratory sessions: login and roles, enrollment, exam taking (3 x 90 min) | P0 | 4.5 |
| EVA-S____ | AI reasoning question set, first 20 questions (Math and Physics) with reference solutions and second-source check | P1 | 5 |
| EVA-SP____ | Review PR #1 (existing automation framework) and decide merge, reuse or close | P1 | 1 |
| EVA-T____ | Update the risk register and re-check the coverage script report | P2 | 0.5 |

Committed total: approximately 20 h.

## Risks and dependencies
- Written approval from the owner is still pending. It does not block this sprint (no load testing yet).
- AI quota answer from the owner is needed before S5, not before this sprint.
- Real exams may be running, so keep to a single user and follow CAPACITY-RULES.md.

## Definition of Done
See plan section 8.4.


## Planning status and items requiring confirmation

**Planning status:** In progress — schedule, capacity and commitment confirmed; theme and selected work-item IDs still need reconciliation.

The sprint owner confirmed the Sprint 1 schedule as 2026-11-28 to 2026-12-07 and agreed to use approximately 23 h available capacity and approximately 20 h committed effort. The earlier date, capacity and commitment discrepancies are resolved. The theme and actual backlog item IDs remain unconfirmed; no value or ID has been selected on the owner's behalf.

| Planning field | Value in front matter | Value in plan body | Resolution |
|---|---|---|---|
| Dates | 2026-11-28 to 2026-12-07 (owner-confirmed) | Previously blank; described as 3 working days | Resolved: 2026-11-28 to 2026-12-07 |
| Capacity | 23 h (owner-confirmed) | Approximately 23 h | Resolved: approximately 23 h available |
| Commitment | 20 h (owner-confirmed) | Approximately 20 h; table total says 20 h | Resolved: approximately 20 h committed |
| Theme | Baselines and the private test environment | Test design and manual functional baseline | Confirm intended sprint theme |
| Work-item IDs | Not supplied | Placeholder IDs (EVA-S____, EVA-SP____, EVA-T____) | Create/identify the actual backlog items before treating these as committed |

Sprint 1 is already underway. The tracking files are being established retrospectively for the current sprint; they do not imply that work began on the date this documentation was created. The burndown baseline remains blank because historical remaining effort and daily progress were not recorded in the material reviewed.

Before treating the Sprint 1 plan as fully baselined:

1. Schedule, available capacity and committed effort are confirmed: 2026-11-28 to 2026-12-07, approximately 23 h available and 20 h committed. Record only work and progress supported by existing notes/evidence; do not invent historical daily entries.
2. Confirm which Sprint 0 carryovers belong in Sprint 1, and which proposed Sprint 1 items remain in scope.
3. Create or identify the actual backlog story/task/spike IDs and update the plan table with those IDs.
4. Confirm that all planned activities comply with the current authorization and capacity constraints. This setup does not authorize live testing.
