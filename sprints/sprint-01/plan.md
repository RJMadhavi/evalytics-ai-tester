---
sprint: S01
theme: Baselines and the private test environment
start: 2026-11-28
end: 2026-12-11
capacity_hours: 40   # assumes 20 h/week, change it to your real number
committed_hours: 32
---

# Sprint 1 plan

- Dates: ____ to ____ (3 working days)
- Theme: Test design and manual functional baseline
- Goal: P0 and P1 areas have reviewed test cases and a first round of exploratory testing, and the AI reasoning question set is started.
- Capacity: 3 days x 8 h = 24 h, minus about 45 min for ceremonies = about 23 h. Committed about 20 h, leaving a buffer.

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

Committed total: 20 h.

## Risks and dependencies
- Written approval from the owner is still pending. It does not block this sprint (no load testing yet).
- AI quota answer from the owner is needed before S5, not before this sprint.
- Real exams may be running, so keep to a single user and follow CAPACITY-RULES.md.

## Definition of Done
See plan section 8.4.


## Planning status and items requiring confirmation

**Planning status:** Draft — not yet baselined for execution.

The existing plan contains conflicting values. They are preserved here for the sprint owner to resolve; no value has been selected on their behalf.

| Planning field | Value in front matter | Value in plan body | Resolution |
|---|---|---|---|
| Dates | 2026-11-28 to 2026-12-11 | Dates blank; described as 3 working days | Awaiting confirmation |
| Capacity | 40 h | 3 × 8 h = 24 h less about 45 min = about 23 h | Awaiting confirmation |
| Commitment | 32 h | About 20 h; table total says 20 h | Awaiting confirmation |
| Theme | Baselines and the private test environment | Test design and manual functional baseline | Confirm intended sprint theme |
| Work-item IDs | Not supplied | Placeholder IDs (EVA-S____, EVA-SP____, EVA-T____) | Create/identify the actual backlog items before commitment |

The Sprint 1 setup files use the plan-body goal and work descriptions as proposals only. The burndown baseline is intentionally blank because the committed scope and estimates are not confirmed.

Before marking Sprint 1 as Active or recording a committed burndown baseline:

1. Confirm the actual sprint start and end dates. The dates currently in front matter begin before this setup note (2026-12-06); do not backdate work or progress.
2. Confirm realistic available capacity and committed hours.
3. Confirm which Sprint 0 carryovers belong in Sprint 1, and which proposed Sprint 1 items remain in scope.
4. Create or identify the actual backlog story/task/spike IDs and update the plan table with those IDs.
5. Confirm that all planned activities comply with the current authorization and capacity constraints. This setup does not authorize live testing.

