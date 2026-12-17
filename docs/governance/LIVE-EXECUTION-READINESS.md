# Live execution readiness — post-authorization safeguards

**Current decision: live execution remains blocked.** The owner's email authorization dated 2026-12-13 defines the permitted tenant and limits. This document tracks the automation controls needed to enforce those limits; it does not expand the approved scope.

## Implemented in this change

- Authorization checker accepts the recorded `Approved with limits` status without weakening Draft/unknown-status rejection.
- Runtime scope matching maps the framework's legacy UI scope label to the owner's current authorization-table label.
- Live UI preflight checks the Monday-Saturday 22:00-07:00 IST window, requires per-run exam-date confirmation and blocks listed exam dates, and requires explicit live-test enablement plus a run-level emergency-contact confirmation flag.
- Browser navigation timeout is capped at five seconds.
- A response with HTTP 5xx from the allow-listed tenant terminates the test session.
- Any Playwright timeout failure terminates the test session rather than allowing later scenarios to continue.
- Existing exact-tenant allow-list, sequential execution, two-second navigation throttle, and request-method controls remain in place.
- TC0106 BDD scenarios remain available for review and collection, but live execution is skipped. The owner classified input-validation security checks as manual-only; the current TC0106 scenarios must not be enabled as automated live checks without a clarified functional-only classification.

## Not yet implemented — mandatory blockers

- Durable, cumulative daily/monthly accounting across manual activity and GitHub Actions for API requests, email sends, AI calls, AI spend, and browser audits. A per-process counter or a workflow-local file is not sufficient across separate runs.
- Enforced API rate/volume controls and email/AI/audit quota gates. No API, email, AI, or performance workflow is enabled by this change.
- A verified exam-date source. Set `EVA_EXAM_DATES_CONFIRMED=1` only after confirming the current exam schedule with the owner for that run; provide any dates in `EVA_EXAM_DATES` as comma-separated ISO dates. A stale confirmation must not be reused.
- Confirmation that the privately held owner emergency contact is available. Set `EVA_EMERGENCY_CONTACT_CONFIRMED=1` only after confirming this for the specific run; do not put the number in repository files or logs.
- A reviewed end-to-end emergency-stop rehearsal that does not contact the production tenant.

## Execution restrictions

- Do not enable live UI tests until every applicable blocker above is resolved and reviewed.
- Do not automate TC0104/TC0105, account enumeration, lockout, or other security-specific checks. Those remain manual-only or out of scope under the owner email.
- Do not run load, spike, stress, endurance/soak, vulnerability scanning, penetration testing, AI-agent testing, multi-tenant production testing, or parallel execution.
- CI for this change must remain offline-only: unit tests and BDD collection, with no browser launch and no Evalytics traffic.
- A passing offline CI run verifies only local guardrail logic; it is not evidence of application behavior or a live test result.
