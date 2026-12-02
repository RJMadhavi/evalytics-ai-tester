# Project Guide for Claude

## Project overview
[One-paragraph description of the product, stack, and main directories.]

## Commands
- Install: `npm ci`
- Lint: `npm run lint`
- Unit tests: `npm run test:unit`
- Integration tests: `npm run test:integration`
- E2E tests: `npm run test:e2e`
- Build docs: `npm run docs:build`

Always run lint and unit tests before opening or updating a PR.

## Sprint management

### Conventions
- Sprints are tracked as GitHub Milestones named `Sprint YYYY-NN` (e.g. `Sprint 2026-24`).
- Sprint length: 2 weeks, Monday start.
- Issue labels: `type:feature`, `type:bug`, `type:chore`, `type:docs`, `priority:p0`–`p3`, `status:blocked`.
- Every issue in a sprint needs: an assignee, a label for type and priority, and acceptance criteria.
- Definition of done: code merged, tests added or updated, docs updated, CI green.

### Planning a sprint
1. Read open issues in the backlog, sorted by priority.
2. Propose a sprint scope based on the team's average velocity of [N] issues or points.
3. Create the milestone and post the proposed scope as a comment on a "Sprint Planning" issue.
4. Do NOT assign issues or move them into the milestone until a human approves.

### Daily or mid-sprint check
- Summarize: completed, in progress, blocked, and at-risk items.
- Flag issues with no activity for more than 3 days.

### Closing a sprint
1. List all issues in the milestone by status (closed, open, blocked).
2. Move unfinished issues to the next milestone and add a comment explaining why.
3. Generate sprint notes in `docs/sprints/YYYY-NN.md` using the template below.
4. Open a "Sprint Retro" issue with sections: What went well, What didn't, Actions.
5. Close the milestone only after a human approves the notes.

### Sprint notes template
    # Sprint YYYY-NN (start date – end date)
    ## Goals
    ## Completed
    ## Carried over (with reasons)
    ## Metrics (planned vs. completed, bugs found)
    ## Risks and follow-ups

## Documentation management

### Where docs live
- `README.md`: setup, quick start, links only.
- `docs/`: guides, architecture, runbooks.
- `docs/adr/`: Architecture Decision Records (`NNNN-title.md`).
- `docs/api/`: API reference (generated where possible; don't hand-edit generated files).
- `CHANGELOG.md`: follows Keep a Changelog format.

### Rules
- Any PR that changes public behavior, config, or APIs must update the relevant docs in the same PR.
- New architectural decisions need an ADR with: Context, Decision, Consequences, Status.
- Write in plain, active language. Use short sections, code blocks for commands, and working examples.
- Never invent behavior. If the code doesn't confirm something, mark it `TODO: verify` and mention it in the PR.
- Keep the changelog entry under `## [Unreleased]`, grouped as Added / Changed / Fixed / Removed.

### Doc review checklist
- Commands copy-paste and run.
- Links resolve.
- Screenshots or diagrams match the current UI.
- No stale references to removed features.

## Testing expectations
- New code requires unit tests; bug fixes require a regression test.
- Follow existing test file naming and structure in `tests/`.
- Target coverage: [80]% for changed files.

## PR and git rules
- Branch names: `claude/<issue-number>-short-description`.
- Commit messages: Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).
- Open PRs as drafts, link the issue (`Closes #123`), and summarize what changed and how it was tested.
- Never push to `main`. Never merge your own PRs.

## Boundaries (do not do without human approval)
- Closing milestones, deleting issues or branches.
- Changing CI workflows, secrets, or dependency major versions.
- Editing anything in `docs/api/` that is auto-generated.
