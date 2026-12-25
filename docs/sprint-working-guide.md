# Practical guide to working with sprints

This guide explains the purpose and format of the files inside each `sprints/sprint-NN/` folder. Sprint 0 is the worked example; use the same pattern for later sprints.

## The sprint records

| File | What it answers | When you update it |
|---|---|---|
| `plan.md` | What are we trying to achieve, and what work are we committing to? | Before the sprint starts; update only when a scope/date decision is made and record the change. |
| `notes.md` | What happened during each work session? What is blocked and what is next? | At the end of each work session. |
| `burndown.csv` | How much estimated work remains in the sprint? | At planning and at the end of each workday or work session. |
| `review.md` | What did we plan, what was completed, what evidence supports it, and what carries over? | At sprint end. |
| `retro.md` | How did the way we worked go, and what should we change next time? | At sprint end, after the review. |

## 1. plan.md — the agreement for the sprint

Record the sprint ID, theme, start/end dates, available capacity, planned commitment, one clear goal, selected work-item IDs and estimates, acceptance criteria, stretch items, Definition of Done and known risks.

Capacity is the time available; commitment is the work you believe can reasonably be completed. Do not automatically commit every available hour. Sprint 0 records 40 h capacity and 40 h planned commitment, while its text describes a 34 h firm commitment after two stretch items. The review preserves this inconsistency rather than silently rewriting history.

## 2. notes.md — a simple work diary

Keep this short and factual. Add a dated entry for each work session:

- **Done:** work completed, with story/task IDs.
- **Blocked:** what is preventing progress.
- **Next:** the next concrete action.
- **Hours spent this session:** actual time, if tracked.
- **Estimated work remaining:** optional estimate to help update the burndown.
- **Evidence:** PR, commit, test report, screenshot or document path.

Illustrative format only:

```text
## YYYY-MM-DD
Done: Completed acceptance-criteria review for EVA-S0012.
Blocked: Waiting for owner confirmation of the approved test window.
Next: Draft test data cases that do not require live access.
Hours spent this session: 2
Estimated work remaining (hours): 6
Evidence: PR link; test-cases/EVA-TC0012.md
```

Do not copy example dates, IDs, hours or work into a real sprint unless true.

## 3. burndown.csv — the remaining-work log

Each CSV row is one observation:

- `date`: YYYY-MM-DD.
- `hours_remaining`: current estimate of hours still needed to finish the sprint commitment.
- `notes`: brief reason for a change, blocker, scope adjustment or missing estimate.

Legacy example for S00–01. For current columns see section 6.

```csv
date,hours_remaining,notes
2026-12-07,24,"Baseline: 24 committed hours at sprint start"
2026-12-08,20,"Remaining estimate reviewed after work"
2026-12-09,18,"Remaining estimate updated after re-estimation"
```

These figures are examples, not historical Evalytics project data.

**Hours spent** means time actually worked. **Hours remaining** means estimated effort still needed. They are not interchangeable. A burndown is not a timesheet. If remaining effort is unknown, leave the cell empty and explain why in notes. If scope or estimates change, record that so the trend is understandable.

## 4. review.md — the sprint outcome

Compare planned work with evidence. For each story/task record its ID, estimate, actual hours only if tracked, outcome (Done, Partially done, Not done, Blocked or Needs verification), evidence, and carryover reason.

Then summarize the sprint goal result, capacity/commitment vs actual hours (if known), completed work, carryovers, defects and decisions.

A closed GitHub issue is not automatic proof that every acceptance criterion was met. Check the story criteria and evidence. Keep GitHub issue state and Markdown story status consistent after review, but do not change them based on assumptions.

## 5. retro.md — improve the process

This is about how the work was done, not whether the application passed testing. Record:
- **What went well:** practices worth repeating.
- **What did not go well:** friction, delays, unclear scope or missing information.
- **Start / stop / continue:** practical changes.
- **Actions:** specific action, owner, due date and status.

Choose small, verifiable actions. At the next sprint planning, check whether prior retrospective actions were completed.

## 6. Required sprint lifecycle

**Plan → Execute → Update notes → Update burndown → Validate → Review → Retrospective → Close**

1. **Plan** in `sprints/sprint-NN/plan.md`. Include a standalone `Lifecycle: active` line, goal, scope, acceptance criteria, capacity, estimates and risks. Create the notes and first CSV observation during planning.
2. **Execute** approved work on the sprint branch. Link task IDs, commits and PRs to evidence.
3. **Update notes** after each session with date, work completed, decisions, blockers and next steps.
4. **Update burndown** for the same session. Use the [Sprint 04 header](../sprints/sprint-04/burndown.csv) from Sprint 03 onward. Record planned hours at baseline or replan, actual hours for that session, remaining estimate, completed and remaining tasks, blockers and remarks. Leave unknown hours blank and explain gaps. Preserve earlier formats.
5. **Validate** the acceptance criteria and record pass, failure, blocked and unrun outcomes separately. Repeat steps 2–5 as work continues.
6. **Review** planned versus delivered work in `review.md`. Include validation evidence, defects and carryovers.
7. **Retrospective** in `retro.md`. Choose an improvement and check it at the next planning session.
8. **Close** only after review and retrospective. Resolve or assign carryovers, record the closure date and decision in the review, replace the plan marker with `Lifecycle: closed`, update the work log and validate again.

Run `python scripts/check_sprints.py sprint-NN` with the actual sprint number. For a closeout rehearsal use `python scripts/check_sprints.py claude/sprint-NN-close`. CI checks tracked folders, sprint summaries and sprint branches. Only active sprints from 05 onward can omit review and retro during delivery. A passing check establishes file and CSV integrity. The reviewer verifies evidence and closure. Historical reconstruction cannot establish approval or velocity.

## 7. Status vocabulary

- **Done:** acceptance criteria met and evidence linked.
- **Partially done:** some criteria met, at least one remains open.
- **Blocked:** work cannot proceed until a dependency is resolved.
- **Needs verification:** completion is reported but acceptance evidence is missing.
- **Not started:** no evidence of work having begun.
- **Carryover:** unfinished work explicitly moved into a later sprint/backlog.

A sprint can be closed even when stories carry over. Closing records the outcome; it does not mean every item is Done.

## 8. Sprint 0 as the worked example

Read these files in order:

1. `sprints/sprint-00/plan.md` — intended work.
2. `sprints/sprint-00/notes.md` — recorded work sessions.
3. `sprints/sprint-00/burndown.csv` — remaining-work observations actually recorded.
4. `sprints/sprint-00/review.md` — evidence-based closeout and carryovers.
5. `sprints/sprint-00/retro.md` — lessons and process improvements.

Sprint 0 is **Partially Achieved — Closed with carryovers**. Historical gaps remain visible by design. This is better than manufacturing a complete-looking report from missing data.

CI selects sprint validation for sprint folders, summaries and checker edits on PR opening, reopening or ready for review. After later pushes, validate locally or dispatch CI on the updated branch. Re-running an earlier job checks its original commit.
