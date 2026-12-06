---
module: M15
feature: Activity Logs and Error Tracking
scope: in
module_priority: P3 (proposed)
inventory_status: Draft for review
related_stories: AF-05 and repository module register; exact story mapping pending.
---

# M15 — Activity Logs and Error Tracking

## 1. Purpose and scope

Identify the test coverage needed to verify **Activity Logs and Error Tracking**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P3 (proposed). Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** AF-05 and repository module register; exact story mapping pending. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Event coverage
2. Actor and timestamp accuracy
3. Tenant scoping
4. Filtering and retention
5. Sensitive-data protection

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC1401 | Record important user action | Synthetic owner/teacher action | Perform one documented action and inspect activity log. | Expected event is recorded with correct action and actor. | Functional |
| EVA-TC1402 | Record timestamp consistently | Known test action and time reference | Perform action and compare timestamp/timezone. | Timestamp is accurate and timezone representation is clear. | Data |
| EVA-TC1403 | Restrict log visibility by role | Owner, teacher and student accounts | Open log pages/exports as each role. | Only authorized roles can view relevant logs. | Security |
| EVA-TC1404 | Isolate logs by tenant | Two tester-controlled tenants | Generate events in both and inspect each tenant's log. | Each tenant sees only its own events. | P0 dependency / M18 |
| EVA-TC1405 | Filter and search logs | Dataset with known event types/users/dates | Apply filters and compare result set. | Filters return correct matching events and counts. | Functional |
| EVA-TC1406 | Protect secrets and personal data | Actions involving authentication and test PII | Inspect rendered/exported log fields. | Passwords, tokens and prohibited sensitive values are never logged in clear text. | Privacy / security |
| EVA-TC1407 | Verify retention and pagination | Known log volume and documented retention policy | Navigate pages and query older events. | No unexplained omissions/duplicates; retention follows confirmed policy. | Boundary |

## 4. Open questions

1. Which events must be logged and at what granularity?
2. Who can view/export logs?
3. What are retention and deletion rules?
4. Which fields must be redacted?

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
