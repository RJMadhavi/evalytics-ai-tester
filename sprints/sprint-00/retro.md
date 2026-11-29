# Sprint 0 retro

## Went well
- Every scope decision was written down as an ADR with its reason, so the history is clear.
- The owner's condition (do not impact server capacity) became concrete rules in CAPACITY-RULES.md.
- Sprint ceremonies were kept even though the schedule was compressed.
- Checking the documents against the live repo found a broken badge, two different plan folder names and stale README text.

## Did not go well
- The scope changed several times inside one sprint (AI testing, load and stress testing, no staging environment, sprint length), so the plan was rewritten more than once.
- The README and the plan drifted apart, and the plan folder name (`testplan` vs `test-plan`) was inconsistent in the documents.
- Approval from the owner is only verbal so far.
- Pull request #1 (automation framework) has been open since 27 October without a review.
- Hours were not tracked daily, so the burndown is only a start and an end point.

## Start / stop / continue
- Start: sending the owner one consolidated list of questions, early in the sprint.
- Start: tracking hours every day in burndown.csv.
- Stop: changing the plan without updating the README in the same pull request.
- Continue: ADRs for decisions, and checking links before merging.

## Actions
| Action | Owner | Due | Done |
|---|---|---|---|
| Get the owner's written confirmation of load limits, seat limit and quiet hours | MadhaviJ | ____ | |
| Review PR #1 as a one-hour spike and decide merge, reuse or close | MadhaviJ | ____ | |
| Add a Markdown link check to CI so broken links fail a pull request | MadhaviJ | ____ | |
| Add "README and plan updated together" to the Definition of Done | MadhaviJ | ____ | |
| Log hours in burndown.csv at the end of each day | MadhaviJ | every day | |
