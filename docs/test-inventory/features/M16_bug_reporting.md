---
module: M16
feature: Bug Reporting
scope: in
module_priority: P3 (proposed)
inventory_status: Draft for review
related_stories: AF-26 in academy flow inventory; exact story mapping pending.
---

# M16 — Bug Reporting

## 1. Purpose and scope

Identify the test coverage needed to verify **Bug Reporting**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P3 (proposed). Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** AF-26 in academy flow inventory; exact story mapping pending. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Report form and required fields
2. Screenshot/attachment handling
3. Submission and confirmation
4. Access and privacy
5. Failure and duplicate handling

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC1501 | Submit valid bug report | Synthetic report content and safe screenshot | Complete form and submit. | Report is recorded and confirmation shown; destination workflow to confirm. | Positive |
| EVA-TC1502 | Validate required report fields | Omit each required field | Submit incomplete report. | Submission is blocked with clear field validation. | Negative |
| EVA-TC1503 | Attach supported screenshot | Synthetic image without personal data | Attach and submit report. | Attachment uploads and is linked to correct report. | File handling |
| EVA-TC1504 | Reject unsupported or oversized attachment | Invalid type and file over confirmed limit | Attempt attachment. | File is rejected safely with clear guidance; exact limit/type policy to confirm. | Boundary |
| EVA-TC1505 | Restrict report and attachment access | Different roles and tenants | Attempt to view another user's/tenant's report or attachment. | Only authorized users can view report content and files. | Security / privacy |
| EVA-TC1506 | Handle network failure and retry | Controlled test environment | Interrupt submission and retry once. | User sees clear state; duplicate reports are not silently created. | Resilience |
| EVA-TC1507 | Prevent sensitive data in report | Synthetic report includes token-like string or personal-data placeholder | Submit/inspect report handling. | App warns/redacts sensitive values if designed to do so; repository evidence is sanitized. Exact controls to confirm. | Privacy |

## 4. Open questions

1. Who can submit a bug report?
2. What fields are mandatory and what attachment types/limits apply?
3. Who can view reports and attachments?
4. Does submission notify an external mailbox or create an issue?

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
