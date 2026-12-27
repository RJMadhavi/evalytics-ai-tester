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
| EVA-TC1801 | Create a named subject | Authorized owner on Teacher Dashboard | Use one entry below, enter a unique synthetic name, description and two topics on separate lines, then choose Save Subject once. | The same academy lists the new subject exactly once after reload. | Positive |

## EVA-TC1801 entry points

| Starting state | Action |
|---|---|
| Populated academy | Open the hamburger menu, select Subjects and choose New Subject from the list page. |
| Populated academy | Choose New Subject directly on the dashboard. |
| New academy with zero subjects | Verify both dashboard buttons and “No subjects yet”, then choose Create First Subject. |

Each example opens Create New Subject at `/teacher/subjects/new`. Fill Subject Name, optional Description and Sections / Topics (one per line). After creation, check that existing names remain, the new name appears once after reload and the dashboard shows New Subject without the empty prompt.

The screenshots establish the dashboard and form text. The intermediate Subjects page, DOM roles, save request and landing page remain synthetic assumptions. The rehearsal checks the submitted topic lines and description, without asserting server-side storage of those fields.
