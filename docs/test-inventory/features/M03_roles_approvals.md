---
module: M03
feature: Roles and Approvals
scope: in
module_priority: P1
inventory_status: Draft for review
related_stories: EVA-S0006 owner-flow story; role/approval backlog stories to be mapped.
---

# M03 — Roles and Approvals

## 1. Purpose and scope

Identify the test coverage needed to verify **Roles and Approvals**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P1. Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** EVA-S0006 owner-flow story; role/approval backlog stories to be mapped. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Owner role and dashboard
2. Teacher registration and approval
3. Student registration and approval
4. Role-specific navigation and access
5. Pending/rejected/approved states

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC0201 | Owner can access owner functions | Approved owner account | Login and inspect owner navigation and actions. | Owner sees only functions permitted to owner; map exact menu/actions during walkthrough. | Positive / role |
| EVA-TC0202 | Teacher requests access and remains pending | Synthetic teacher registration flow confirmed | Create/request teacher access and inspect state. | New teacher remains pending until authorized approval if this is the product rule. | Workflow |
| EVA-TC0203 | Owner/authorized role approves teacher | Pending synthetic teacher | Approve the request from authorized account. | Teacher state changes to approved and access is enabled according to policy. | Workflow |
| EVA-TC0204 | Unauthorized role cannot approve teacher | Pending teacher; student or ordinary teacher account | Attempt to access approval action directly and through UI. | Unauthorized approval is denied; no state change occurs. | Negative / security |
| EVA-TC0205 | Reject teacher request | Pending synthetic teacher | Reject request and inspect resulting state and notification. | Teacher is not granted access; rejection reason/notification follow confirmed policy. | Workflow |
| EVA-TC0206 | Student approval workflow | Pending synthetic student | Submit join request, approve it, then inspect status. | Student becomes eligible for academy functions only after required approval. | Workflow |
| EVA-TC0207 | Role-based route access | Owner, teacher and student accounts | Attempt each role's protected routes as each role. | Only authorized role can view or perform the action; server/API enforcement must match UI restrictions. | Security / matrix |
| EVA-TC0208 | Role change and revoked access | Account with changed/revoked role | Change role/approval state through authorized workflow, then reuse old session. | Old permissions are removed or refreshed according to confirmed session policy. | Boundary / security |

## 4. Open questions

1. Who can approve teachers and students?
2. Does the owner have all teacher permissions, or a distinct role?
3. What notifications are sent on approval/rejection?
4. What actions are available to pending and rejected accounts?

## 5. Cross-cutting coverage

Review the following where relevant to this feature:
- Role and authorization enforcement at both UI and server/API layers.
- Input validation, safe error handling and persistence.
- Data ownership, duplicate requests and state transitions.
- Browser compatibility, responsive layout, keyboard accessibility and screen-reader labels.
- API contract/negative cases after endpoint discovery.
- Performance only within the separately authorized scope; stress testing remains governed by ADR-0002 and staging availability.
- Evidence must be sanitized. Never commit credentials, real student data, tokens, HAR files or private security findings.

## 6. Automation candidates

Classify each case after review:
- **Playwright UI:** stable user-visible workflows and form validation.
- **API automation:** contract, authorization, validation and data-boundary behavior where endpoints are known.
- **Python evaluation:** AI output evaluation, scoring or data comparison.
- **Manual/exploratory:** ambiguous workflows, usability, human review and features whose behavior is not yet stable.

Automation suitability is not an assertion that an automated test exists or has passed.

## 7. Readiness and traceability

- **Execution status:** Not run — design inventory only.
- **Requirement/story mapping:** Reconcile the related stories listed in the document with current backlog and acceptance criteria.
- **Case-level priority:** Pending risk review.
- **Expected-result readiness:** Review every case against current product requirements; resolve open questions above.
- **Evidence:** Add only during an authorized test run.
