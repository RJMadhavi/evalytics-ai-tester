---
module: M18
feature: Multi-tenancy and Data Isolation
scope: in
module_priority: P0
inventory_status: Draft for review
related_stories: M18 P0 in module register; source-informed test design includes tenant isolation matrix.
---

# M18 — Multi-tenancy and Data Isolation

## 1. Purpose and scope

Identify the test coverage needed to verify **Multi-tenancy and Data Isolation**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P0. Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** M18 P0 in module register; source-informed test design includes tenant isolation matrix. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Tenant routing and session context
2. Data separation
3. Role and record ownership
4. Cross-tenant API access
5. Shared-student/multi-academy behavior
6. Logs and AI feature isolation

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC1701 | Owner sees only own academy data | Two tester-controlled synthetic tenants | Login as Owner A and inspect dashboards/lists. | Only Tenant A data is displayed. | P0 / isolation |
| EVA-TC1702 | Teacher cannot access another tenant's records | Teacher A and Tenant B synthetic record | Attempt UI navigation and direct URL to Tenant B record. | Access is denied or record is not found; no data is disclosed. | P0 / security |
| EVA-TC1703 | Student cannot access another student's attempt | Two students in same tenant | Attempt to view other student's attempt/result by URL or identifier. | Access is denied; own attempt remains accessible. | P0 / authorization |
| EVA-TC1704 | API rejects cross-tenant resource identifiers | Authorized test API and synthetic records; approval required | Call identified endpoint with foreign tenant ID. | Server enforces tenant boundary regardless of client-supplied identifier. | P0 / API |
| EVA-TC1705 | Prevent tenant context leakage after switching academy | Multi-academy student or authorized account | Switch academy context and inspect cached pages/data. | No stale data from prior tenant appears in new context. | P0 / session |
| EVA-TC1706 | Verify multi-academy student sees only memberships | Student belongs to two tester-controlled academies | Open academy selector/dashboard and each academy context. | Student sees only memberships they have and each academy's data remains separated. | Functional / isolation |
| EVA-TC1707 | Isolate questions, papers and exams | Two tenants with distinct synthetic artifacts | Search/open artifact IDs across tenant contexts. | Questions, papers and exams cannot be read or modified across tenants. | P0 / data |
| EVA-TC1708 | Isolate results and analytics | Distinct synthetic result sets | Compare dashboards and direct result routes across tenants. | Aggregates and result rows contain only current tenant data. | P0 / data |
| EVA-TC1709 | Isolate activity logs and uploaded files | Distinct synthetic logs/files | Attempt cross-tenant log and file access. | No foreign tenant logs or files are exposed. | Security / data |
| EVA-TC1710 | Verify AI assistant tenant grounding | Two tenants with distinct seeded values; Genie scope approved | Ask Genie for own and foreign tenant data from each context. | Genie answers only from permitted tenant data and refuses cross-tenant requests. | AI security / M13 |

## 4. Open questions

1. Which two test tenants and accounts are explicitly authorized for isolation probes?
2. Confirm tenant resolution and session-switch behavior for multi-academy users.
3. Which endpoints/resources are tenant-scoped?
4. Confirm Genie and translation data access boundaries and audit requirements.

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
