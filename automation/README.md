# Evalytics automation framework

This directory contains the repository-independent Python/pytest automation framework for the Evalytics QA project. pytest is the test runner, Playwright is the UI driver, pytest-bdd supports readable business scenarios, and Page Objects hold reusable UI interactions.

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
├── requirements.txt
└── requirements-local.txt
```

## Repository-independent credential contract

The framework uses the same canonical names in the official QA repository, a user-owned clone/fork, and local execution:

- `EVALYTICS_BASE_URL`
- `EVALYTICS_USERNAME`
- `EVALYTICS_PASSWORD`

For GitHub Actions, map the executing repository's own GitHub Actions environment secrets to these environment variables. A user-owned repository does not receive the official QA repository's secret values.

For local use, install the optional keyring dependency:

```bash
python -m pip install -r automation/requirements-local.txt
```

The keyring service is tenant-scoped as `evalytics-qa:<tenant-id>`. For the current pilot, store each value through the OS keyring prompt:

```bash
keyring set evalytics-qa:madhavis-academy EVALYTICS_BASE_URL
keyring set evalytics-qa:madhavis-academy EVALYTICS_USERNAME
keyring set evalytics-qa:madhavis-academy EVALYTICS_PASSWORD
```

If a keyring value is missing and an interactive terminal is available, the provider prompts without echoing the value. Non-interactive execution fails closed when a required value is unavailable.

Never commit credentials, put them in tenant TOML/JSON/YAML, pass passwords as command-line arguments, or print/report secret values. The base URL must match the canonical origin in the approved tenant profile; it is not an arbitrary URL override.

## Authorization validation

The offline authorization parser and its fictional-record unit tests are documented in [OFFLINE-AUTHORIZATION-SAFEGUARDS.md](../docs/automation/OFFLINE-AUTHORIZATION-SAFEGUARDS.md). Run them with the shared offline unit-test command below. A passing parser test does not verify private owner evidence, activate a tenant, or enable live execution.

## Design rules

1. Test cases and approved expected results remain the source of truth.
2. Tests use Page Objects for UI interactions; assertions stay in test steps or focused assertion helpers.
3. Tenant profiles contain non-secret identity/routing only. They do not grant authorization.
4. Authorization and safety checks are centralized in `common.authorization`, `common.live_safety`, and `common.guardrails`.
5. UI execution is sequential, uses one browser, and enforces at least two seconds between document navigations.
6. CI is offline-only. It must not launch a browser against Evalytics.
7. A test is not Passed or Failed until it has actually executed and its evidence has been recorded.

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
- TC0106 remains preparation/collection-only pending a written functional-only classification.

## Live execution status: BLOCKED

Owner authorization is recorded in `docs/governance/AUTHORIZATION.md` as `Approved with limits`. It covers Madhavi's Academy and states GitHub Actions access, but does not explicitly confirm user-owned-repository or local-machine live execution.

Live execution remains blocked until all mandatory controls are implemented, reviewed and tested, including written owner confirmation for the execution context, tenant/scope authorization, IST window and exam checks, emergency contact, durable shared quota accounting, concurrency-one lock, emergency stop, and credential redaction.

Do not set `EVA_LIVE_TESTS_ENABLED=1` or run the browser suite against Evalytics while these gates remain unresolved. No live test result is implied by successful offline CI.

## Extension policy

Add API clients/tests only when the API test scope is designed and the applicable rate/volume ledger is available. Add execution dispatch, owner scheduling, and portal integration as a separate control-plane project; do not put broker or portal responsibilities into Page Objects or test cases. Load, spike, stress, endurance/soak, automated security scanning, penetration testing, AI-agent testing, production tenant-isolation testing, and parallel execution remain out of scope under the current authorization.
