# Sprint 05 · Framework and owner login pilot

**Active · 2026-12-25** — [Plan](../../sprints/sprint-05/plan.md), [notes](../../sprints/sprint-05/notes.md), [burndown](../../sprints/sprint-05/burndown.csv).

The [architecture](../automation/OWNER-DASHBOARD-PILOT.md) implements one isolated TC0101 mapping. The [dependency decision](../decisions/ADR-003-synthetic-login.md) explains why scenario execution is required alongside collection.

[Review](../../sprints/sprint-05/review.md) and [retrospective](../../sprints/sprint-05/retro.md) cover the offline increment. Live acceptance and closure remain pending.

### Creation scenarios

See [the sprint plan](../../sprints/sprint-05/plan.md) for EVA-TC1801 and EVA-TC0307. These run independently of login using synthetic forms. Review remains open.

EVA-TC1801 now rehearses all three subject entry points offline. See the [case design](../test-inventory/features/M19_subjects.md) for assumptions and remaining live verification.

### Manual login pilot

Review [B10](../traceability.md) and the [dispatch checklist](../handover.md#manual-owner-login-pilot) before the supervised run. The other live cases remain on hold.

### Live batch reporting

B10–B12 share one supervised login. [Selection and reports](../handover.md#selecting-a-batch-and-reading-results) describe coverage. A passing batch leaves full case acceptance open.

### 2026-12-28 · OwnerFlows

TC0201, TC1801 and TC0307 now have dedicated navigation, draft and form checks in the optional [OwnerFlows suite](../handover.md#ownerflows). Live evidence remains pending.

### Question bank

B16–B18 cover TC0401, TC0404 and TC0405 through one unsaved MCQ draft. Review the [fixture and editor assumptions](../handover.md#questionbank) before supervised dispatch.
