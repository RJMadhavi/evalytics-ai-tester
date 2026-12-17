# Evalytics automation framework

This directory contains the Python/pytest automation framework for the Evalytics QA project. The framework is deliberately small: pytest is the test runner, Playwright is the UI driver, pytest-bdd is used for readable business scenarios, and Page Objects hold reusable UI interactions.

## Framework layout

```text
automation/
├── common/             # shared configuration, authorization, safety, secrets
│   └── tests/           # offline unit tests for shared components
├── config/              # non-secret tenant identity and exact host allow-list
├── data/factories/      # synthetic test-data factories
├── ui/
│   ├── pages/           # Page Objects
│   └── tests/           # pytest / BDD UI scenarios
├── reports/             # generated local run evidence (never commit secrets)
├── bdd/features/        # Gherkin feature files
├── pytest.ini
└── requirements.txt
```

## Design rules

1. Test cases and approved expected results remain the source of truth.
2. Tests use Page Objects for UI interactions; assertions stay in test steps or focused assertion helpers.
3. Tenant profiles contain non-secret identity/routing only. They do not grant authorization.
4. Credentials are injected by the execution environment and retrieved through `common.secrets.get_secret`. Never commit, print, or report secret values.
5. Authorization and safety checks are centralized in `common.authorization`, `common.live_safety`, and `common.guardrails`.
6. UI execution is sequential, uses one browser, and enforces at least two seconds between document navigations.
7. CI is offline-only. It must not launch a browser against Evalytics.
8. A test is not Passed or Failed until it has actually executed and its evidence has been recorded.

## Install and run offline checks

From the repository root:

```bash
python -m pip install -r automation/requirements.txt
PYTHONPATH=automation python -m pytest automation/common/tests -q
PYTHONPATH=automation python -m pytest --collect-only automation/ui/tests/test_m02_authentication_bdd.py -q
```

The first command runs only local unit tests. The second collects BDD scenarios without launching a browser or contacting Evalytics.

## Current M02 status

M02 Authentication and Session is the first UI automation pilot.

- `LoginPage` encapsulates login-page interactions.
- `m02_authentication.feature` preserves traceability to EVA-TC0104, EVA-TC0105 and EVA-TC0106.
- These scenarios are design/collection artifacts, not executed test results.
- TC0104 and TC0105 are negative-authentication/security-related scenarios. The owner approved manual security checks only; do not run these as automated live checks.
- TC0106 concerns input validation, which the owner also classified as manual-only for security checks. It remains preparation/collection-only unless the owner clarifies a functional-only scope in writing.

## Live execution status: BLOCKED

Owner authorization is recorded in `docs/governance/AUTHORIZATION.md` as `Approved with limits`. That approval is not permission to bypass technical readiness controls.

Live execution remains blocked until all mandatory controls are implemented, reviewed and tested, including:

- Exact tenant and feature-scope authorization.
- Current IST time-window and per-run exam-date confirmation.
- Emergency-contact confirmation and a tested stop procedure.
- Durable cumulative quota accounting across manual and automated activity.
- Enforced API, email, AI and browser-audit limits before those activity types are enabled.
- A shared concurrency-one lock and an operational kill switch.
- Verified credential handling and redaction.
- End-to-end offline safety rehearsal and explicit QA approval to enable a run.

Do not set `EVA_LIVE_TESTS_ENABLED=1` or run the browser suite against Evalytics while these gates remain unresolved. No live test result is implied by successful offline CI.

## Extension policy

Add API clients/tests only when the API test scope is designed and the applicable rate/volume ledger is available. Add execution dispatch, owner scheduling, and portal integration as a separate control-plane project; do not put broker or portal responsibilities into Page Objects or test cases. Load, spike, stress, endurance/soak, automated security scanning, penetration testing, AI-agent testing, production tenant-isolation testing, and parallel execution remain out of scope under the current authorization.
