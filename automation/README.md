# Automation

## Offline checks (no Evalytics traffic)

Run from the repository root:

```bash
PYTHONPATH=automation python -m pytest automation/common/tests -q
```

These tests do not open a browser or contact Evalytics.

## Live UI tests — blocked until authorization is recorded

The browser suite has no default URL. It stops unless:
1. `EVA_BASE_URL` is set to the approved tenant origin.
2. That exact hostname appears in `automation/config/allowed-hosts.json`.
3. `docs/governance/AUTHORIZATION.md` has status `Approved`, current dates, the exact tenant, a private evidence reference, and explicit permission for the requested test type.
4. `EVA_LIVE_TESTS_ENABLED=1` is explicitly set for the run.
5. The kill switch is off.

The allow-list is only a technical fence; it does not grant permission. Draft or incomplete authorization blocks live tests.

After approval, an explicitly started UI run would use:

```bash
EVA_LIVE_TESTS_ENABLED=1 PYTHONPATH=automation EVA_BASE_URL="https://madhavis-academy.evalytics.in" python -m pytest automation/ui -q
```

Do not run while authorization remains Draft or incomplete.

| Rule | Implementation |
|---|---|
| Exact target | Exact hostname from JSON; apex and other tenants not implicitly allowed. |
| HTTPS | HTTP, user-info URLs, nonstandard ports and unlisted hosts blocked. |
| Authorization | Checks Approved status, dates, tenant, evidence reference and test type. |
| Read-only | GET, HEAD and OPTIONS allowed; writes need a test marker and functional approval. |
| Sequential | pytest-xdist parallel workers rejected; agent workflow has concurrency lock. |
| Delay | At least 500 ms Playwright slow motion and 2 seconds between document navigations. Conservative implementation defaults, not owner-specified rate limits. |
| Kill switch | `EVA_KILL=1` or `.local/KILL`. |
| Network boundary | Every browser request must use HTTPS and exact allow-listed host. |
| Reports | Redacted request metadata; report helpers recursively redact credential-like fields. |

CI runs Markdown lint and offline unit tests only. It does not contact Evalytics. AI-agent runs require separate explicit AI-agent permission. Open PR #1 remains untouched and unmerged.
