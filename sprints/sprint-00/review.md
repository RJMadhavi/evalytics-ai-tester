# Sprint 0 review

- **Sprint:** S00 — Foundations and recon
- **Planned dates:** 2026-11-14 to 2026-11-28 (from sprint plan front matter)
- **Review record previously stated:** 2026-11-14 to 2026-11-27
- **Date discrepancy:** both date ranges are preserved here; the repository does not establish which end date was the actual sprint end.
- **Closeout decision:** **Partially Achieved — Closed with carryovers**
- **Goal:** Foundations are in place and the app is understood well enough to design tests.
- **Goal result:** Partially achieved.

## Capacity and effort

| Measure | Recorded value |
|---|---:|
| Planned capacity | 40 h |
| Planned commitment | 40 h |
| Firm commitment described in plan after stretch items | 34 h |
| Actual hours worked | Not recorded |
| Final hours remaining | Not recorded |
| Velocity (completed effort) | Not recorded |

The plan says the 2 h CI item and 4 h network-mapping item were stretch items, although the plan table totals 40 h and the text calls 34 h the firm commitment. No actual-hours or daily time-tracking data is available to calculate velocity. The burndown contains observations only for 2026-11-14 and 2026-11-20.

## Work-item review

Statuses below describe the evidence available at closeout. They do not silently change GitHub issue state or unchecked acceptance criteria in the individual backlog files.

| Item | Closeout assessment | Evidence / reason |
|---|---|---|
| EVA-S0001 — Repository structure | Evidence exists; acceptance criteria need reconciliation | Repository structure and docs exist. Story still says Ready; its required docs/test-plan/TEST-PLAN.md path differs from the README's docs/testplan/TEST-PLAN.md. |
| EVA-S0002 — GitHub Project board | Reported delivered; verification outstanding | Sprint notes report board and sprint field setup. Story acceptance criteria remain unchecked and issue state needs reconciliation. |
| EVA-S0003 — Owner authorization | Carry over — blocked | docs/governance/AUTHORIZATION.md remains Draft and explicitly says it is not valid until owner confirmation. |
| EVA-S0004 — CI skeleton | Initial delivery recorded; current CI follow-up required | Notes report a merged CI skeleton and three green runs. Current workflow file has malformed job structure and the latest known workflow run failed. |
| EVA-S0005 — Public pages | Partially achieved; carry over live verification | Source-derived sitemap exists, but its live-verification checkboxes are empty and routes are not recorded as live-verified. |
| EVA-S0006 — Owner flow | Carry over — blocked | Sprint notes report academy approval was blocking progress; no completed owner-flow walkthrough evidence was found. |
| EVA-S0007 — Teacher/student flows | Carry over / verify partial progress | Story remains open with unchecked acceptance criteria; no complete walkthrough evidence was found. |
| EVA-S0008 — Network calls | Carry over | Required endpoint-list and HAR evidence specified by the story were not found at the expected paths. |
| EVA-S0009 — Test mailboxes | Reported delivered; acceptance evidence needs verification | Sprint notes report mailboxes created and the issue is closed; story remains Ready with unchecked criteria. |
| EVA-S0010 — Test accounts | Carry over — not verified | Issue is closed, but story criteria are unchecked and repository evidence does not establish all requested accounts. |
| EVA-S0011 — Owner questions | Partially achieved; answers pending | Issue comment records that questions were emailed and answers were awaited under S0003. Do not treat answers as received. |
| EVA-T0001 — Sprint ceremonies | Partially achieved | Notes, review and retro exist, but actual hours and several review/retro fields were not recorded. |
| EVA-T0002 — Risk register and estimates | Partially achieved | Risk register exists; completion of test-plan estimate re-baselining is not verified. |

## What was delivered or recorded

- Repository and project documentation were established.
- Sprint notes record setup of the GitHub Project board and sprint field.
- Sprint notes record a CI skeleton merge and three green runs at that time.
- A source-derived public-page sitemap was created; live verification remains open.
- The repository contains a risk register, sprint notes, review and retrospective.
- Sprint notes record test mailbox creation; the required count and naming acceptance criteria still need verification.

## Carryovers for the next sprint

1. Obtain written owner authorization and confirm the allowed scope, limits and dates before any live testing.
2. Complete the owner workflow when the required academy approval is available.
3. Complete teacher/student flow walkthroughs and verify account requirements.
4. Finish live verification of public pages.
5. Capture and document the permitted network/API observations and endpoint inventory.
6. Verify mailbox naming and usable address count.
7. Reconcile the current CI workflow and investigate the failed run.
8. Re-baseline test estimates only from documented evidence.
9. Reconcile backlog Markdown statuses with GitHub issue/Project states without assuming that a closed issue means every acceptance criterion was met.

## Defects

No Sprint 0 application defects are confirmed by this closeout record. The malformed CI workflow is a repository/QA-infrastructure issue, not a confirmed Evalytics application defect.

## Decisions and constraints

- docs/governance/AUTHORIZATION.md remains Draft. This sprint closeout does not grant or imply permission to test the live application.
- Proposed numerical limits in docs/governance/CAPACITY-RULES.md are not treated as owner-confirmed authorization.
- The review's earlier owner-feedback entry contains the date 2026/06/06. That date predates this sprint and is not corrected or treated as proof of current written authorization.
- PR #1 remains an open decision; this review does not merge or close it.

## Closeout summary

Sprint 0 is closed for planning and reporting purposes as **Partially Achieved — Closed with carryovers**. This means the sprint record is complete enough to move into the next planning cycle, while unfinished or unverified work is explicitly retained. It does not mean every Sprint 0 story is Done.