# Sprint 0 retrospective

**Sprint outcome:** Partially Achieved — Closed with carryovers.

This retrospective records what the repository and sprint notes support. It does not turn assumptions into completed work.

## What went well

- Work and decisions were recorded in repository documentation, including ADRs.
- Sprint notes captured blockers and next steps rather than presenting blocked work as complete.
- The repository contains a sitemap, risk register, sprint notes, review and retrospective.
- The closeout identifies specific carryovers so they can be planned instead of silently disappearing.

## What did not go well

- Scope and sprint-plan details changed during the sprint; the plan, README and other records did not always stay aligned.
- The sprint plan front matter gives an end date of 2026-11-28, while the earlier review says 2026-11-27. The repository does not resolve the discrepancy.
- Actual hours were not tracked consistently. The burndown has only two historical observations, and the original CSV contained a duplicate header.
- Several story files still show Ready and unchecked acceptance criteria even where notes or GitHub issues report work as delivered or closed.
- Owner authorization remains Draft; written approval has not been established in this repository.
- PR #1 remains open without a recorded final decision in this closeout.

## Start / stop / continue

| Start | Stop | Continue |
|---|---|---|
| Record a short work-session note on each workday. | Treat a closed GitHub issue as automatic proof that every acceptance criterion is met. | Record decisions and their rationale in ADRs. |
| Update burndown.csv with an actual remaining-effort estimate and a short explanation. | Change sprint dates or scope in one document without reconciling related sprint records. | Keep blockers, authorization limits and carryovers visible. |
| Link evidence (PR, commit, test report, document) to each completed story. | Fill historical gaps by guessing dates, hours or completion. | Use pull requests to review repository changes. |
| Review carryovers before committing the next sprint. | Treat Draft authorization or proposed capacity limits as approval. | Keep credentials and sensitive security details out of the repository. |

## Actions

| Action | Owner as previously recorded | Due date | Status at closeout |
|---|---|---|---|
| Get written confirmation of load limits, seat limit and quiet hours | MadhaviJ | Not recorded | Open — owner confirmation required |
| Review PR #1 and decide merge, reuse or close | MadhaviJ | Not recorded | Open — decision not recorded |
| Add a Markdown link check to CI | MadhaviJ | Not recorded | Open — not verified as delivered |
| Add "README and plan updated together" to the Definition of Done | MadhaviJ | Not recorded | Open — not verified as delivered |
| Record remaining effort in burndown.csv at the end of each workday | MadhaviJ | Each workday (as originally written) | Process improvement for future sprints |

## Learning for Sprint 1

At the start of each sprint, confirm the goal, dates, capacity, commitment and acceptance criteria. During the sprint, log brief notes and update remaining effort. At the end, compare planned work with evidence, state what was not completed, move it to the backlog, and record one or two concrete process improvements.