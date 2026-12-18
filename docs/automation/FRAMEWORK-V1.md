# Automation framework v1

**Status:** Proposed implementation baseline in review branch  
**Scope:** Repository-independent Python/pytest/Playwright framework for the fixed Evalytics QA pilot  
**Live execution:** Disabled pending authorization-context confirmation and all readiness gates

## 1. Framework boundary

The framework has four responsibilities:

1. Load and validate the approved tenant profile.
2. Resolve runtime credentials through a common provider interface.
3. Validate authorization and safety before any permitted live execution.
4. Execute pytest scenarios through reusable Page Objects and fixtures, then produce redacted evidence.

The framework does not own owner accounts, tenant onboarding, a portal, GitHub dispatch, quota databases, or application behavior.

## 2. Repository-independent execution

The same framework is intended to work from:

- the official QA repository;
- a user-owned clone/fork with its own GitHub Actions environment secrets;
- a local checkout on a QA engineer's or authorized user's computer.

It does not inspect the repository name to decide where credentials come from. The executing environment supplies the same canonical names:

- `EVALYTICS_BASE_URL`
- `EVALYTICS_USERNAME`
- `EVALYTICS_PASSWORD`

For GitHub Actions, each repository maps its own environment secrets to these process environment variables. A user-owned repository does not receive the official QA repository's secrets.

For local execution, the secret provider checks process environment variables, an OS credential store through Python keyring, and finally a hidden prompt when a terminal is available. Install optional local support with:

```bash
python -m pip install -r automation/requirements-local.txt
```

The keyring service is tenant-scoped as `evalytics-qa:<tenant-id>`. For the current pilot, a local operator can store values with the OS keyring CLI, for example:

```bash
keyring set evalytics-qa:madhavis-academy EVALYTICS_BASE_URL
keyring set evalytics-qa:madhavis-academy EVALYTICS_USERNAME
keyring set evalytics-qa:madhavis-academy EVALYTICS_PASSWORD
```

The keyring command prompts for each value. Do not use a command-line argument to pass the password itself. If a keyring value is absent and a terminal is available, the provider uses a hidden prompt. A non-interactive run fails closed when a required value is unavailable.

The framework never writes credential values to repository files, tenant profiles, command-line arguments, logs, screenshots, traces, artifacts, exception messages, or reports.

## 3. Component view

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
    J[GitHub env / OS keyring / secure prompt] --> K[common.secrets]
    K --> C
    L[Fixed tenant profile / registry] --> D
```

The diagram describes the intended architecture. It does not mean live execution is currently enabled.

## 4. Responsibilities

| Component | Responsibility | Must not do |
|---|---|---|
| common/configuration.py | Load and validate the fixed pilot tenant identity and canonical origin | Store credentials or grant permission |
| common/authorization.py | Check owner authorization, date, tenant and requested scope | Infer missing approvals |
| common/live_safety.py | Check approved IST window, exam confirmation, emergency-contact confirmation and live-enable switch | Replace durable quota accounting or an operational kill switch |
| common/guardrails.py | Exact-host validation, request-method policy, pacing, redaction and local kill-file check | Allow arbitrary target URLs or general writes |
| common/secrets.py | Resolve values from process environment, OS keyring, or secure prompt | Persist, print, or rotate credentials |
| ui/conftest.py | Compose pytest fixtures and enforce browser-session restrictions | Contain feature-specific test logic |
| ui/pages/ | Reusable page interactions | Decide business pass/fail criteria |
| bdd/features/ | Readable scenarios with test-case traceability | Contain credentials or implementation code |
| ui/tests/ | Bind scenarios to Page Objects and assert expected results | Bypass shared safety controls |

## 5. Test lifecycle

1. pytest discovers tests and markers.
2. The fixed tenant profile is loaded and validated.
3. Live browser tests remain skipped unless explicitly enabled.
4. If enabled in a future approved release, the runtime base URL must match the canonical origin in the tenant profile; authorization and preflight must pass before browser navigation.
5. Required credentials are resolved through the common secret provider.
6. The browser uses one worker and the shared navigation throttle.
7. Requests are checked against the exact host and method policy.
8. Assertions compare observed behavior with approved expected results.
9. Evidence is redacted and the run status is recorded.

A collected test is not an executed test. A successful offline unit test is not a live application test.

## 6. Tenant and authorization boundary

The current profile is Madhavi's Academy:

- Tenant ID: `madhavis-academy`
- Host: `madhavis-academy.evalytics.in`
- Profile: `automation/config/tenant_profiles/functional.toml`

The runtime value of `EVALYTICS_BASE_URL` must exactly match the canonical origin in the approved tenant profile and the exact-host allow-list. It is not an unrestricted URL override.

The application repository remains read-only. The QA framework does not create academies or tenants. No other tenant is permitted by the current authorization. A future tenant selector must resolve through the authorization-backed registry and require QA-admin activation under ADR-0007.

A clone/fork is independently controlled by its owner. Modified copies are not official QA-reviewed releases. Governed runs must use an approved immutable release/ref and shared authorization, quota, concurrency, and stop controls.

## 7. Current M02 status

M02 Authentication and Session is the first UI automation pilot.

- `LoginPage` encapsulates login-page interactions.
- `m02_authentication.feature` preserves traceability to EVA-TC0104, EVA-TC0105 and EVA-TC0106.
- These scenarios are design/collection artifacts, not executed test results.
- TC0104 and TC0105 are negative-authentication/security-related scenarios. The owner approved manual security checks only; do not run these as automated live checks.
- TC0106 remains preparation/collection-only pending a written functional-only classification.

## 8. Live execution status: BLOCKED

Owner authorization is recorded in `docs/governance/AUTHORIZATION.md` as `Approved with limits`. It covers Madhavi's Academy and states GitHub Actions access, but does not explicitly confirm user-owned-repository or local-machine live execution.

Live execution remains blocked until all mandatory controls are implemented, reviewed and tested, including:

- Written owner confirmation for the intended execution context.
- Exact tenant and feature-scope authorization.
- Current IST time-window and exam-date confirmation.
- Emergency-contact confirmation and a tested stop procedure.
- Durable cumulative quota accounting across all execution sources.
- Enforced API, email, AI and browser-audit limits before those activity types are enabled.
- A shared concurrency-one lock and an operational kill switch.
- Verified credential handling and redaction.
- End-to-end offline safety rehearsal and explicit QA approval to enable a run.

Do not set `EVA_LIVE_TESTS_ENABLED=1` or run the browser suite against Evalytics while these gates remain unresolved. No live test result is implied by successful offline CI.

## 9. Explicitly deferred

- Durable cross-channel usage ledger and atomic reservations.
- Global concurrency lock shared by manual, GitHub, and local execution.
- Central policy service and owner portal/dispatch broker.
- Durable central kill switch with runner polling/stop signaling.
- Multi-tenant registry extension and QA-admin activation workflow.
- API, email, AI and browser-performance test runners.
- Automated security testing, production tenant-isolation testing, load/stress/soak and parallel execution.

These capabilities must be designed and verified before enabling their respective execution paths.

## 10. Acceptance checks for this baseline

- Shared unit tests run without network access.
- BDD tests can be collected without launching a browser.
- Canonical runtime values are resolved from an injected environment.
- Keyring and secure-prompt providers are covered by offline unit tests.
- The runtime base URL must match the fixed approved tenant profile.
- CI remains offline-only and does not contact Evalytics.
- No credential values or private owner contact details are committed.
- Live execution remains disabled until all readiness blockers and execution-context approvals are closed.
