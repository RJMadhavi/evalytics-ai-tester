# Automation framework v1

**Status:** Proposed implementation baseline in review branch  
**Scope:** Offline-first Python/pytest/Playwright UI framework for the fixed Evalytics QA pilot  
**Live execution:** Disabled pending the readiness gates in [LIVE-EXECUTION-READINESS.md](../governance/LIVE-EXECUTION-READINESS.md)

## 1. Keep the framework small

The framework has four responsibilities:
1. Load the fixed, non-secret tenant profile.
2. Validate authorization and safety before a permitted execution.
3. Execute pytest scenarios through reusable Page Objects and fixtures.
4. Produce redacted evidence and truthful execution status.

It does not own owner accounts, scheduling, GitHub dispatch, quota databases, tenant onboarding, or application behavior.

## 2. Component view

```mermaid
flowchart TD
    A[Test cases and expected results] --> B[pytest / pytest-bdd]
    B --> C[Shared fixtures]
    C --> D[Authorization and safety]
    D --> E[Page Objects]
    E --> F[Playwright browser]
    F --> G[Approved Evalytics tenant]
    B --> H[Assertions and evidence]
    H --> I[Redacted reports]
    J[Runtime-injected secrets] --> C
    K[Fixed tenant profile] --> D
```

The diagram describes the intended test flow. It does not mean live execution is currently enabled.

## 3. Responsibilities

| Component | Responsibility | Must not do |
|---|---|---|
| common/configuration.py | Load and validate the fixed tenant identity and origin | Store credentials or grant permission |
| common/authorization.py | Check owner authorization, date, tenant and requested scope | Infer missing approvals |
| common/live_safety.py | Check approved IST window, exam confirmation, emergency-contact confirmation and live-enable switch | Replace durable quota accounting or an operational kill switch |
| common/guardrails.py | Exact-host validation, request-method policy, pacing, redaction and local kill-file check | Allow arbitrary target URLs or general writes |
| common/secrets.py | Read named secrets injected at runtime | Persist, print, or rotate credentials |
| ui/conftest.py | Compose pytest fixtures and enforce browser-session restrictions | Contain feature-specific test logic |
| ui/pages/ | Reusable page interactions | Decide business pass/fail criteria |
| bdd/features/ | Readable scenarios with test-case traceability | Contain credentials or implementation code |
| ui/tests/ | Bind scenarios to Page Objects and assert expected results | Bypass shared safety controls |

## 4. Test lifecycle

1. pytest discovers tests and markers.
2. The fixed tenant profile is loaded and validated.
3. Live browser tests remain skipped unless explicitly enabled.
4. If enabled in a future approved release, authorization and preflight must pass before browser navigation.
5. The browser uses one worker and the shared navigation throttle.
6. Requests are checked against the exact host and method policy.
7. Assertions compare observed behavior with approved expected results.
8. Evidence is redacted and the run status is recorded.

A collected test is not an executed test. A successful offline unit test is not a live application test.

## 5. Test design conventions

- Use stable test-case IDs in pytest markers and BDD tags.
- Keep one behavior/assertion objective per scenario where practical.
- Use exact UI messages only when supported by approved test-case evidence.
- Use Page Objects for selectors and user interactions.
- Keep test data synthetic and clearly tagged with QA_ when data creation is separately enabled.
- Retrieve passwords/tokens through common.secrets.get_secret; never place them in feature files, TOML, JSON, command-line arguments or reports.
- Do not use arbitrary tenant URLs or runtime shell/pytest arguments supplied by an owner portal.
- Keep manual-only security checks out of automated live suites.

## 6. Current pilot boundary

The fixed profile is Madhavi's Academy:
- Tenant ID: madhavis-academy
- Host: madhavis-academy.evalytics.in
- Profile: automation/config/tenant_profiles/functional.toml

The application repository remains read-only. The QA framework does not create academies or tenants. No other tenant is permitted by the current authorization.

The current M02 negative-authentication and input-validation scenarios are retained for design traceability and collection. They are not approved for automated live execution under the owner's manual-only security restrictions.

## 7. Explicitly deferred

These are separate capabilities, not reasons to enlarge the test framework:
- Durable cross-channel daily/monthly usage ledger and atomic reservations.
- Global concurrency lock shared by manual and GitHub execution.
- Broker, owner portal, GitHub App and dedicated execution repository.
- Owner-operated scheduling, cancellation and run-status portal.
- Durable central kill switch with runner polling/stop signaling.
- External secrets manager, credential versioning and rotation workflow.
- API, email, AI and browser-performance test runners.
- Automated security testing, multi-tenant production testing, load/stress/soak and parallel execution.

These capabilities must be designed and verified before enabling their respective execution paths.

## 8. Acceptance checks for this baseline

- Shared unit tests run without network access.
- BDD tests can be collected without launching a browser.
- Runtime secret access is covered by offline unit tests.
- CI permissions remain read-only and CI does not contact Evalytics.
- No credential values or private owner contact details are committed.
- Live execution remains disabled until all readiness blockers are closed and a separate approval is recorded.