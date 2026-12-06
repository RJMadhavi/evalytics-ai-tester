---
module: M02
feature: Authentication and Session
scope: in
module_priority: P0
inventory_status: Draft for review
related_stories: Related stories and acceptance criteria to be reconciled from backlog; M02 source rules in docs/testplan/TEST-PLAN.md and docs/test-design/source-informed-test-design.md.
---

# M02 — Authentication and Session

## 1. Purpose and scope

Identify the test coverage needed to verify **Authentication and Session**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P0. Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** Related stories and acceptance criteria to be reconciled from backlog; M02 source rules in docs/testplan/TEST-PLAN.md and docs/test-design/source-informed-test-design.md. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Login and academy resolution
2. Credential validation and error handling
3. Remember-me and session lifecycle
4. Password reset
5. Logout and protected routes
6. Lockout and device/session security

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC0101 | Login with valid owner credentials | Approved synthetic owner account; correct academy context | Open login, enter valid credentials and submit. | User is authenticated and routed to the correct tenant/role landing page; exact redirect is verified against current product behavior. | Positive UI |
| EVA-TC0102 | Login with valid teacher credentials | Approved teacher account | Submit correct teacher credentials. | Teacher receives teacher-authorized access, not owner privileges. | Positive / roles |
| EVA-TC0103 | Login with valid student credentials | Approved student account | Submit correct student credentials. | Student receives student-authorized access and correct academy context. | Positive / roles |
| EVA-TC0104 | Reject incorrect password | Synthetic account; incorrect password | Submit correct email with incorrect password once. | Authentication is denied with a generic error that does not disclose whether the account exists; source-informed rule. | Negative / security |
| EVA-TC0105 | Reject unregistered email | Synthetic unregistered mailbox | Submit unregistered email and a password. | Authentication is denied without account enumeration; confirm exact generic-message rule. | Negative / security |
| EVA-TC0106 | Validate required login fields and email format | No credentials or malformed email | Submit empty fields and malformed email separately. | Required-field and format feedback is clear; no authenticated session is created. | Negative |
| EVA-TC0107 | Keep me logged in option | Owner account; login option visible | Login with and without the 30-day option; inspect session persistence within approved test setup. | Option behavior matches the advertised 30-day duration; exact cookie/session implementation is not assumed. | Session |
| EVA-TC0108 | Session expiry and idle timeout | Authenticated synthetic account; timeout rule confirmed | Wait through configured idle/absolute timeout, then navigate to protected page. | Expired session is rejected and user is redirected to login; timeout values require owner confirmation. | Boundary / security |
| EVA-TC0109 | Logout invalidates session | Authenticated account | Logout, then use browser Back and revisit a protected URL. | Protected content is not available using the logged-out session; server-side session/token is invalidated. | Security |
| EVA-TC0110 | Password reset request | Registered synthetic mailbox | Use Forgot Password and submit registered mailbox. | A reset flow is initiated without exposing account existence; email behavior/content to confirm. | Positive / email |
| EVA-TC0111 | Password reset with invalid or expired token | Invalid, expired and previously used reset links | Open each link and attempt reset. | Invalid/expired/reused tokens are rejected; exact token policy to confirm. | Negative / security |
| EVA-TC0112 | Repeated failed login attempts and concurrent sessions | Own synthetic accounts only; explicit authorization and limits required | Perform only approved attempt count; test second device if permitted. | Rate limit/lockout and concurrent-device behavior match owner-approved policy; no threshold assumed. | Security / authorization required |

## 4. Open questions

1. Confirm lockout threshold, duration and whether limits are per account, IP or device.
2. Confirm session idle/absolute expiry, token/device binding and concurrent-device policy.
3. Confirm password-reset token expiry, one-time use and email behavior.
4. Confirm expected response for an email associated with multiple academies.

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
