# Automation

## Current pilot

The first implementation slice is M02 Authentication and Session for the fixed Madhavi's Academy tenant:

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

The first BDD slice implements the M02 test case `EVA-TC0106` (required fields and email-format validation). The browser suite fails closed unless:

1. `EVA_LIVE_TESTS_ENABLED=1` is explicitly set.
2. The fixed tenant profile is enabled and its exact hostname is allow-listed.
3. `docs/governance/AUTHORIZATION.md` has status `Approved`, current dates, the exact tenant, a private evidence reference, and explicit permission for Automated UI testing.
4. The kill switch is off.

The current authorization document is Draft and contains placeholders. Live browser execution is therefore blocked. Do not change the authorization record on the owner's behalf.

Once the owner-confirmed authorization is recorded and reviewed, the intended command is:

```bash
EVA_LIVE_TESTS_ENABLED=1 PYTHONPATH=automation python -m pytest automation/ui/tests/test_m02_authentication_bdd.py -q
```

Do not run this command while authorization remains Draft or incomplete.

## Guardrails

| Rule | Implementation |
|---|---|
| Fixed target | Single explicit TOML profile; no runtime URL override or tenant discovery. |
| Exact target | Exact hostname from JSON; apex and other tenants are not implicitly allowed. |
| HTTPS | HTTP, user-info URLs, nonstandard ports and unlisted hosts are blocked. |
| Authorization | Checks Approved status, dates, tenant, private evidence reference and requested test type. |
| Read-only by default | GET, HEAD and OPTIONS allowed; writes need a test marker and explicit functional approval. |
| Sequential | pytest-xdist parallel workers are rejected. |
| Delay | At least 500 ms Playwright slow motion and 2 seconds between document navigations. These are conservative implementation defaults, not owner-specified rate limits. |
| Kill switch | `EVA_KILL=1` or `.local/KILL`. |
| Network boundary | Browser requests must use HTTPS and the exact allow-listed host. |
| Reports | Credential-like fields are recursively redacted; no credentials or session tokens belong in reports. |

CI remains offline-only. AI-agent runs, security testing, tenant-isolation testing, performance, load, stress and soak testing remain separate capabilities requiring their own explicit written authorization and limits. Parallel execution remains disabled. Open PR #1 remains untouched and unmerged.
