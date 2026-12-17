# Automation

> **Current architecture direction — 2026-12-16.** The owner-facing request experience is intended to let the owner select a tenant and reviewed suite. The owner cannot register or activate a tenant. Only a QA administrator may activate a tenant after verifying its own written authorization (ADR-0007). The current authorization still covers only Madhavi's Academy. The owner portal, tenant registry, durable shared usage ledger, global concurrency lock, and constrained dispatch integration are design requirements and are not yet implemented/verified. The current fixed-tenant code must not be treated as supporting arbitrary owner-selected tenants. See [owner-operated execution requirements](../docs/automation/OWNER-OPERATED-EXECUTION.md), [tenant registry design](../docs/automation/TENANT-REGISTRY-DESIGN.md), and [usage ledger design](../docs/automation/USAGE-LEDGER-DESIGN.md).

## Current pilot

The current implementation pilot is M02 Authentication and Session for the fixed Madhavi's Academy tenant:

- Academy: Madhavi's Academy
- Tenant ID: `madhavis-academy`
- Origin: `https://madhavis-academy.evalytics.in`
- Profile: `automation/config/tenant_profiles/functional.toml`

The profile contains identity and routing only. It must not contain credentials, student data or permission grants. The pilot does not create academies or tenants and does not select tenants dynamically. The exact hostname must also remain in `automation/config/allowed-hosts.json`.

## Offline checks (no Evalytics traffic)

Run from the repository root:

```bash
PYTHONPATH=automation python -m pytest automation/common/tests -q
```

These tests use local files and temporary test data. They do not open a browser or contact Evalytics.

## BDD browser tests — blocked until authorization is valid

The current BDD design slice includes `EVA-TC0104` (incorrect password), `EVA-TC0105` (unregistered email), and `EVA-TC0106` (required fields and email-format validation). These are implemented scenarios, not executed test results. The browser suite fails closed unless:

1. `EVA_LIVE_TESTS_ENABLED=1` is explicitly set.
2. The fixed tenant profile is enabled and its exact hostname is allow-listed.
3. `docs/governance/AUTHORIZATION.md` has status `Approved`, current dates, the exact tenant, a private evidence reference, and explicit permission for Automated UI testing.
4. The kill switch is off.

The owner has now provided formal written authorization by email dated 2026-12-13; see `docs/governance/AUTHORIZATION.md` for the approved scope and limits. However, the current authorization checker still expects the legacy exact status `Approved` and does not enforce all newly approved time-window, usage and stop limits. The authorization record intentionally uses `Approved with limits`, so the existing checker continues to fail closed. Live browser execution remains blocked until the checker and runtime guardrails are reviewed and updated in a separate change. Do not change the status to bypass the gate.

Once the owner-confirmed authorization is recorded and reviewed, the intended command is:

```bash
EVA_LIVE_TESTS_ENABLED=1 PYTHONPATH=automation python -m pytest automation/ui/tests/test_m02_authentication_bdd.py -q
```

Do not run this command until the authorization checker and runtime guardrails have been reconciled, reviewed and tested against the 2026-12-13 owner limits.

## Guardrails

| Rule | Implementation |
|---|---|
| Fixed target | Single explicit TOML profile; no runtime URL override or tenant discovery. |
| Exact target | Exact hostname from JSON; apex and other tenants are not implicitly allowed. |
| HTTPS | HTTP, user-info URLs, nonstandard ports and unlisted hosts are blocked. |
| Authorization | Checks Approved status, dates, tenant, private evidence reference and requested test type. |
| Read-only by default | GET, HEAD and OPTIONS allowed. Only POST to the exact `EVA_LOGIN_POST_PATH` may be allowed when a scenario has `login_submit_ok`; the path must be explicitly established. PUT, PATCH and DELETE remain blocked. |
| Sequential | pytest-xdist parallel workers are rejected. |
| Delay | At least 500 ms Playwright slow motion and a shared session-wide minimum of 2 seconds between document navigations. |
| Kill switch | `EVA_KILL=1` or `.local/KILL`. |
| Network boundary | Browser requests must use HTTPS and the exact allow-listed host. |
| Reports | Credential-like fields are recursively redacted; no credentials or session tokens belong in reports. |

CI remains offline-only. Low-volume API performance and browser performance audits are permitted only within the exact limits in `docs/governance/AUTHORIZATION.md`; the runtime guardrails must be updated before these activities are enabled. Security checks are manual only. Automated security tests, AI-agent runs, production tenant-isolation testing, load, spike, stress and soak testing are not authorized. Parallel execution remains disabled. Open PR #1 remains untouched and unmerged.


## M02 negative authentication scenarios

The BDD pilot includes design-level scenarios for:

- `EVA-TC0104`: reject an incorrect password with the generic login error.
- `EVA-TC0105`: reject an unregistered email with the same generic login error.

These scenarios submit authentication requests and are therefore marked `login_submit_ok`; this marker does not grant general write access. They also require distinct authorization scopes:

- `auth_negative` requires an explicit `Security testing, authentication and lockout` approval with complete limits in `docs/governance/AUTHORIZATION.md`.
- `unregistered_identity` requires an explicit `Security testing, authentication and account enumeration` approval. This scope is not currently present in the authorization table and must not be inferred from the wrong-password permission.

Provide `EVA_TEST_EMAIL`, `EVA_UNREGISTERED_EMAIL` and `EVA_INVALID_PASSWORD` through a secure local secret store only. Do not commit their values or print them in test output. The test cases each make one invalid login submission if eventually executed. Only the exact login POST path may be allowed: set `EVA_LOGIN_POST_PATH` to the verified absolute path after it has been established from approved documentation or evidence. If it is unset or does not exactly match the request path, the POST is blocked. Any cumulative attempt limit, account recovery procedure and monitoring must be confirmed before execution.

**Execution remains blocked:** the current authorization record is Draft and contains unresolved placeholders. Do not set `EVA_LIVE_TESTS_ENABLED=1` or run these scenarios against Evalytics until the owner-confirmed authorization record is complete and all required scopes and limits are validated. CI only collects the BDD scenarios; it does not launch a browser or contact the application.

## Current execution status clarification

The authorization record is `Approved with limits`, not Draft. This does not mean live execution is ready. Runtime authorization, emergency contact confirmation, exam-date confirmation, cumulative quota accounting across manual and GitHub activity, global concurrency enforcement, emergency-stop behavior, and full guardrail review remain prerequisites. The owner authorization permits manual security checks only; TC0104/TC0105 must not be treated as approved automated live security checks, and TC0106 remains preparation-only pending classification. PR #44 is a draft review proposal and is not merged; its code must be reviewed and tested offline before it can be relied on. No live Evalytics test has been executed as a result of these documentation changes.

## GitHub Actions secrets

The owner-required target is GitHub Actions **environment secrets**, scoped to the dedicated execution repository and fixed approved-tenant environment. Do not put live tenant credentials in this QA source repository. The tenant profile and registry hold non-secret identity/routing/authorization metadata only; passwords and tokens remain in the GitHub environment.

Only the QA secret custodian manages create, rotate, rollback, revoke, and delete operations. Rotation uses a new versioned secret name and a reviewed active-version switch; do not overwrite the active secret for routine rotation. The owner cannot see or manage secrets, and no owner-supplied secret/environment name is accepted. The design is not yet provisioned or implemented. See [GitHub Actions secrets lifecycle](../docs/automation/GITHUB-ACTIONS-SECRETS-LIFECYCLE.md).
