# Sprint 0 notes

Use this file as a lightweight work log. Add one dated entry for each work session, newest at the bottom. A short entry is enough: what changed, what is blocked, and what happens next.

Keep notes public-safe: do not include passwords, real email addresses, academy names or addresses, session tokens, or private security details.

## Reusable work-session template

Copy this block for each work session. Record hours actually spent for the session separately from the burndown's remaining-effort estimate.

```text
## YYYY-MM-DD
Done:
Blocked:
Next:
Hours spent this session: [number, or Not recorded]
Estimated work remaining (hours): [number, or Not estimated]
Evidence: [PR, commit, test report, document path, or Not recorded]
```

## Existing Sprint 0 notes

The entries below preserve the information recorded during the sprint. They have not been backfilled with dates or hours that were not recorded.

### Week 1 (from Nov 14; exact session dates not recorded)

Done: repo, project board and sprint field set up (S0001, S0002). CI skeleton merged through a pull request, three green runs (S0004). Test mailboxes planned and created (S0009). Public pages documented (S0005, browser checks still open).

Blocked: owner authorization (S0003) and approval of the new test academies. Both are waiting on the owner.

Next: walk the flows of the existing academy (S0006) and finish the public pages browser checks.

Hours remaining: 30 (as recorded in the existing note; measurement method not specified).

Notes: a review of the first 14 days will show whether the approval wait pushed S0007 and S0010 into Sprint 1.

### 2026-11-21 to 2026-11-22

Done: automation scaffold merged with shared safety rules and unit tests (S0020), reference scorer added, test design document added. Unit tests: 27 passing in CI.

Blocked: browser tests cannot run from Codespaces. A connection to the site from there times out (curl to evalytics.in fails, curl to example.com works). Asked the owner about allow-listing or a staging copy. Browser tests will run from a local machine in the meantime.

Next: run the public pages smoke suite from a machine that can reach the site (S0021), finish the open public pages checks, plan the Sprint 0 review.

Hours remaining: 30 (as recorded in the existing note; measurement method not specified).

Notes: add "network access from cloud machines" to the risk register.

## Sprint 0 closeout note — 2026-12-04

Done: Sprint 0 review, retrospective and burndown were updated to distinguish recorded evidence from unverified work and missing historical data. Sprint outcome recorded as Partially Achieved — Closed with carryovers.

Blocked: owner authorization remains Draft; academy approval and owner-flow work remain carryovers; several story acceptance criteria and GitHub issue states need reconciliation.

Next: use the Sprint 0 carryover list during Sprint 1 planning. Do not run live tests unless valid written authorization is in place.

Hours spent this session: Not recorded.
Estimated work remaining (hours): Not estimated.
Evidence: sprints/sprint-00/review.md; sprints/sprint-00/retro.md; sprints/sprint-00/burndown.csv.
