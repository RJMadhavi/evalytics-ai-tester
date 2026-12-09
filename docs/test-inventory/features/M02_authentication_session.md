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

**Review provenance:** The behavior notes below are based on the QA owner's exploratory observations and review discussion. They are not formal test execution results, independently reproduced evidence, or proof of backend implementation. The application repository remains read-only.

## 2. Subfeature breakdown

1. Login and academy resolution
2. Credential validation and error handling
3. Remember-me and session lifecycle
4. Password reset
5. Logout and protected routes
6. Repeated failed login attempts and account lockout
7. Concurrent sessions and multi-device behavior

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC0101 | Login with valid owner credentials | Owner account associated with the target academy | Open the academy login page, enter the owner's valid credentials and submit. | Owner is authenticated and routed to the dashboard for their own academy. Dashboard values (such as subjects, batches, student counts and question counts) are dynamic and must reflect current data; do not hardcode screenshot values. An owner may also perform teacher functions, but retains owner capabilities. No other academy's data is displayed. | Positive UI |
| EVA-TC0102 | Login with valid teacher credentials | Teacher-only account registered using the Teacher role | Register through the account-creation page with the role selector set to Teacher, then log in using that account's own credentials. | Teacher can authenticate and receives teacher-authorized access, not owner privileges. Exact teacher permissions and any approval requirement remain to be confirmed. An academy owner who also acts as a teacher is a separate role combination and retains owner capabilities. | Positive / roles |
| EVA-TC0103 | Login with valid student credentials | Student account registered through the academy tenant page, invitation code, or direct registration link | Student registers through an available student-registration route and then logs in using their own registered credentials. | Student authenticates with their own credentials and receives student-authorized access in the correct academy context. Account creation and later academy-joining behavior should also be covered by the relevant registration/enrollment cases, not treated as part of login alone. | Positive / roles |
| EVA-TC0104 | Reject incorrect password | Registered account; deliberately incorrect password | Enter the registered email and incorrect password, then submit the form. | Password correctness is checked on submission, not while typing. Authentication is rejected and the login page displays the banner `Invalid email or password. Please try again.` No authenticated session is created and account existence is not disclosed. | Negative / security |
| EVA-TC0105 | Reject unregistered email | Email address not registered with the academy | Enter the unregistered email and a password, then submit. | Authentication is rejected and the same generic banner `Invalid email or password. Please try again.` is displayed, avoiding disclosure of whether an email is registered. No authenticated session is created. | Negative / security |
| EVA-TC0106 | Validate required login fields and email format | Empty fields and malformed email test data | Submit with both fields blank; then with only email blank; only password blank; and with malformed email plus a password. | Both blank: both fields are highlighted red and each displays `This field is required.` Email blank: email field displays `This field is required.` Password blank: password field displays `This field is required.` Malformed email (for example, `abc123`): email field displays `Invalid email address.` Form submission/authentication does not proceed for these validation failures. | Negative |
| EVA-TC0107 | Keep me logged in option | Owner account; login page displays checkbox `Keep me logged in for 30 days` | Compare login with the checkbox selected and unselected; close and reopen the browser and inspect session persistence within an approved test setup. | Checkbox label advertises a 30-day persistence period. Actual persistence after browser restart and the difference when unchecked have not yet been verified; behavior must match the advertised option. Do not infer cookie/session implementation. | Session |
| EVA-TC0108 | Session expiry and idle timeout | Authenticated account; idle period observed in exploratory use | Leave the session inactive, then return to the tab and interact. Owner reports session expiry after approximate inactive periods of 1, 3 or 5 hours; the configured timeout is unknown. On interaction, the page refreshes and shows `Your session has expired`. After entering credentials and submitting, the page refreshes back to login; a second credential submission is reportedly needed for successful login and restored access to the same academy. | Expired session must not grant protected access; user is prompted to authenticate again. Exact idle/absolute timeout and the effect of the 30-day remember-me option require confirmation. Record the reported two-submit re-login behavior for investigation; it has not been formally reproduced by QA. | Boundary / security |
| EVA-TC0109 | Logout invalidates session | Authenticated academy-owner session | Click Logout. Then use browser Back and select a protected dashboard item (observed item: Biology). | Logout redirects to sign-in. Browser Back consistently displays the previously rendered dashboard, including counts such as students, subjects and questions. Selecting the protected Biology item redirects to sign-in with `Please log in to access this page.` Verify both the visible cached dashboard behavior and rejection of protected navigation; do not claim that authenticated actions or fresh protected data remain accessible. Related QA defect: Issue #32, assessed P2. | Security / navigation |
| EVA-TC0110 | Password reset request | Academy login page and registered academy email address | Select Forgot Password; submit the registered email address on `/forgot-password`; inspect confirmation page and mailbox. Repeat a request to observe link replacement behavior. | Forgot Password opens `https://madhavis-academy.evalytics.in/forgot-password`, headed `Reset your password`, with instructions to enter the email associated with Madhavi’s Academy. After submission, page displays `Check your inbox` and `If that email address is registered with this academy, we've sent a password reset link. The link expires in 1 hour.` It also says `Didn't receive it? Check your spam folder or try again.` and provides `Try again` (`/forgot-password`) and `Back to Login` (`/login`). Owner reports registered mailbox received the email. Repeated requests generated separate emails; the newest link remained usable while earlier links became invalid. The one-hour expiry is advertised in UI; backend expiry enforcement has not been independently verified. Exact original reset-email sender, subject and full body remain unconfirmed. | Positive / email |
| EVA-TC0111 | Password reset with invalid or expired token | Reset links in invalid, expired, superseded and previously used states; controlled mailbox | Open each link state and inspect the resulting page; where a valid link is available, inspect the Set New Password form and validation. | Invalid, expired, superseded and previously used links must not permit a password change. Owner reports that requesting a newer reset link makes earlier links invalid; the exact page/message displayed for an invalidated or expired link has not been captured in the available review record and must not be invented. The UI advertises a one-hour expiry, but server-side enforcement is unverified. A valid link opens a `Set New Password` page showing Madhavi’s Academy, the account email, `New Password` and `Confirm New Password` fields, an `At least 8 characters` placeholder, a password-strength indicator, `Set New Password` and `Back to Login`. Empty/short password validation displays `Password must be at least 8 characters` directly above New Password; an empty confirmation displays `✗ Passwords do not match` beneath Confirm New Password. Owner reports that reusing the existing password was accepted; no password-history rule has been confirmed, so record this as a product/security requirement question rather than a proven defect. | Negative / security |
| EVA-TC0112 | Repeated failed login attempts and account lockout | Own synthetic account only; written owner authorization must define the permitted attempt count, lockout/rate-limit policy under test, monitoring, and account recovery/reset procedure. | Within the explicitly approved limit only, submit the authorized sequence of invalid credentials for the synthetic account. Record each response and any rate-limit, challenge, temporary lockout or recovery behavior. Stop at the approved limit or immediately if unexpected impact occurs. | Authentication remains rejected for invalid credentials. Any rate limiting, challenge or lockout behavior must match the owner-confirmed policy, including its threshold, scope (account/IP/device), duration, user-facing response and recovery path. No threshold, lockout mechanism or expected message is assumed by this inventory. | Security / authorization required |
| EVA-TC0113 | Concurrent sessions and multi-device behavior | Own synthetic account; written owner authorization must explicitly permit multi-session/device testing and define allowed devices, session count, actions and cleanup. | In the approved test setup, authenticate the same synthetic account in two separate browser profiles or devices. Perform only the owner-approved navigation/action sequence in each session; observe whether activity in one session affects the other, then sign out and verify cleanup as permitted. | Concurrent-session behavior must match the owner-confirmed policy (for example, whether multiple sessions are allowed and whether a new login affects an existing session). Do not assume that a new login should retain or invalidate another session. Record session-specific access and logout behavior without accessing or changing real user data. | Security / authorization required |

## 4. Open questions

1. For TC0112, confirm the failed-login threshold, duration, whether limits are per account/IP/device, user-facing response, monitoring expectations and approved account recovery/reset procedure.
2. For TC0113, confirm whether concurrent sessions are allowed, any session-count limit, whether a new login affects existing sessions, and the permitted multi-device test scope.
3. Confirm session idle/absolute expiry and token/device-binding policy independently of concurrent-session behavior.
4. Confirm password-reset token expiry enforcement, one-time use, superseded-link handling, password-history policy (if any), and original reset-email details. Capture the exact user-facing response for invalid/expired links before finalizing that oracle.
5. Confirm expected response for an email associated with multiple academies.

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

- **Execution status:** Not run — design inventory only. User-reported observations inform the expected-result review but do not count as formal execution.
- **Requirement/story mapping:** Reconcile the related stories listed in the document with current backlog and acceptance criteria.
- **Case-level priority:** Pending risk review.
- **Expected-result readiness:** Review every case against current product requirements; resolve open questions above.
- **Evidence:** Add only during an authorized test run.
