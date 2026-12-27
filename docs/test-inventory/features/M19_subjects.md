---
module: M19
feature: Subject Management
scope: in
module_priority: P1
---

# M19 — Subject Management

Approved addition to the Sprint 03 baseline on 2026-12-26. The teacher creates a subject inside an existing academy.

| ID | Scenario | Preconditions | Steps | Expected result | Type |
|---|---|---|---|---|---|
| EVA-TC1801 | Create a named subject | Authorized owner on Teacher Dashboard | Choose New Subject, enter a unique synthetic name, complete required fields and save once. | The same academy lists the new subject exactly once after reload. | Positive |
