---
module: M04
feature: Enrollment and Batches
scope: in
module_priority: P1
inventory_status: Draft for review
related_stories: Academy flow inventory AF-06, AF-09 to AF-11 and AF-27; detailed backlog story mapping pending.
---

# M04 — Enrollment and Batches

## 1. Purpose and scope

Identify the test coverage needed to verify **Enrollment and Batches**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P1. Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** Academy flow inventory AF-06, AF-09 to AF-11 and AF-27; detailed backlog story mapping pending. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Invite code generation and lifecycle
2. Student join request
3. Approval and rejection
4. Batch/class creation and assignment
5. Unenrollment and multi-academy membership

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC0301 | Generate or view invite code | Authorized owner/teacher account | Open invite-code function and generate/view code. | Code is displayed only to authorized roles and belongs to the correct academy. | Positive |
| EVA-TC0302 | Join with valid invite code | Synthetic student and valid code | Enter code from login/join flow and submit. | Join request is associated with intended academy and correct student. | Positive / integration |
| EVA-TC0303 | Reject invalid invite code | Synthetic invalid code | Submit invalid code. | Request is rejected with useful feedback; no membership is created. | Negative |
| EVA-TC0304 | Handle expired, revoked or reused code | Codes in each relevant state | Submit each code. | Behavior matches confirmed expiry/revocation/reuse policy; no unintended enrollment. | Boundary |
| EVA-TC0305 | Prevent duplicate enrollment | Student already enrolled in same academy | Submit same join request again. | No duplicate membership or duplicate pending request is created. | Negative / data |
| EVA-TC0306 | Approve and reject enrollment | Pending synthetic request | Approve then repeat with another request and reject. | Status transitions and student access match approved workflow; notification rules are verified if applicable. | Workflow |
| EVA-TC0307 | Create batch/class | Authorized owner/teacher | Create batch with valid synthetic name and required fields. | Batch is created in correct academy and appears in authorized list. | Positive |
| EVA-TC0308 | Validate batch fields and duplicate names | Missing/invalid values and duplicate name | Submit invalid batch data. | Required fields and uniqueness policy are enforced as specified; duplicate-name policy needs confirmation. | Negative / boundary |
| EVA-TC0309 | Assign and move student between batches | Approved student and two batches | Assign student, change batch, inspect memberships/history. | Student is associated with intended batch; prior membership handling follows policy. | Integration / data |
| EVA-TC0310 | Unenroll student with required reason | Synthetic student; destructive action approved | Unenroll and provide reason; inspect student and teacher views. | Membership is revoked; reason is recorded and shown only as specified; email behavior verified if applicable. | Destructive / workflow |

## 4. Open questions

1. Invite-code expiry, reuse, capacity and revocation rules?
2. Can students self-join or is approval always required?
3. Can a student belong to multiple academies/batches?
4. What are required unenrollment reasons and notifications?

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
