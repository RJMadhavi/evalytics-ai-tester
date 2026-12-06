---
module: M12
feature: Re-attempt Requests
scope: in
module_priority: P2 (proposed)
inventory_status: Draft for review
related_stories: AF-20 in academy flow inventory; detailed story mapping pending.
---

# M12 — Re-attempt Requests

## 1. Purpose and scope

Identify the test coverage needed to verify **Re-attempt Requests**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P2 (proposed). Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** AF-20 in academy flow inventory; detailed story mapping pending. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Student request
2. Eligibility and duplicate handling
3. Teacher review
4. Decision notification
5. History and audit

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC1101 | Submit eligible re-attempt request | Student with completed eligible exam | Open result and request re-attempt. | Request is recorded against correct student/exam. | Positive |
| EVA-TC1102 | Reject request when not eligible | Student with no result or disallowed exam state | Attempt request. | Request is blocked with clear eligibility feedback. | Negative |
| EVA-TC1103 | Prevent duplicate pending requests | Existing pending request | Submit another request for same exam. | Duplicate behavior follows policy; no unintended duplicate requests. | Negative |
| EVA-TC1104 | Teacher views pending requests | Teacher authorized for batch | Open re-attempt queue. | Only relevant requests for authorized academy/batches are displayed. | Positive / access |
| EVA-TC1105 | Approve re-attempt | Pending request and authorized teacher | Approve request. | Status changes and student receives only the permitted re-attempt access. | Workflow |
| EVA-TC1106 | Reject re-attempt with reason | Pending request | Reject and enter reason if supported. | Status and reason are stored and shown to appropriate user according to policy. | Workflow |
| EVA-TC1107 | Preserve original result and request history | Approved/rejected request and existing result | Inspect result/history after decision and any reattempt. | Original attempt and decision history remain traceable; replacement/aggregation follows product rule. | Data integrity |

## 4. Open questions

1. Which exam/result states permit a re-attempt?
2. Can students submit more than one request?
3. Who may approve/reject and can a decision be reversed?
4. Does an approved re-attempt replace or coexist with original result?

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
