
# Sprint 0 review

- Dates: Nov 14 to Nov 27, 2026.
- Goal: Foundations are in place and the app is understood well enough to design tests.
- Goal met: yes / partly / no  (choose one)

## Planned against done

Statuses below are my best reading of the conversation. Change them to match the board.

| Item | Planned (h) | Actual (h) | Status | Evidence |
|---|---:|---:|---|---|
| Repo, board, templates, CI skeleton | 2 | ____ | Done | repo and project board |
| Authorization note and owner's conditions recorded (verbal approval, capacity rule) | 2 | ____ | Done / carried over | docs/governance/AUTHORIZATION.md, CAPACITY-RULES.md |
| Test plan v0.3.0 | 2 | ____ | Done | PR link |
| ADR-0001 to ADR-0004 | 1 | ____ | Done | docs/adr/ |
| modules.yaml and coverage script | 1 | ____ | Done | docs/modules.yaml, scripts/coverage_check.py |
| README fixed (badge, links, scope) | 1 | ____ | Done | PR link |
| Test academy and accounts | 1.5 | ____ | ____ | |
| Walkthrough and sitemap | 2 | ____ | ____ | docs/recon/sitemap.md |
| Endpoint map | 1.5 | ____ | ____ | docs/recon/endpoint-map.md |
| Risk register v1 | 1 | ____ | ____ | docs/risk-register.md |
| Re-baselined estimates (EVA-T0002) | 1 | ____ | ____ | |

Planned total: 16 h (proposal, equal to the capacity of 2 working days). Actual total: ____ h. Done hours (velocity): ____ h.

## What was delivered
- Test plan v0.3.0 with load, stress and AI reasoning strategies.
- Four decisions recorded as ADRs.
- Module list as a single source of truth, with a coverage check script.
- Capacity rules that turn the owner's condition into limits.

## Defects found
- 00 (none yet, or list EVA-B####)

## Decisions made
- ADR-0001: defer AI feature testing (partly superseded by ADR-0004)
- ADR-0002: load testing under capacity rules, stress testing deferred (no staging)
- ADR-0003: fast-track schedule with short sprints
- ADR-0004: test the reasoning of AI-generated solutions, keep upload and extraction out

## Carried over (with reason)
- ____

## Owner feedback
- Verbal approval given on 2026/06/06. Condition: the automation must not impact server capacity.
