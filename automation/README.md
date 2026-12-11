# Automation

Python + pytest + Playwright automation for Evalytics. The existing framework is being hardened before any application-facing tests are enabled.

## Layout

```
automation/
  common/       Network-free guardrails and report-sanitization helpers
  config/       Exact tenant allow-list
  ui/           Browser tests, fixtures, and page objects
  pytest.ini
  requirements.txt
```

## Set up

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r automation/requirements.txt
playwright install chromium
cd automation
```

## Run network-free checks

```bash
python -m pytest common/tests -q
```

These tests do not open a browser or contact Evalytics. The GitHub CI workflow runs this network-free test group only.

## Live UI test safety gates

Live UI tests are disabled by default. Without an explicit enable flag, pytest skips the UI tests before navigating to any application URL.

The following conditions are all required before a UI test can contact the application:

1. The governance authorization must be completed and confirmed for the test type.
2. Set `EVA_LIVE_TESTS_ENABLED=1` explicitly for the run.
3. Set `EVA_BASE_URL` to an HTTPS URL on the exact hostname in `config/allowed-hosts.json`.
4. The emergency kill switch must be off.
5. Write requests remain blocked unless the individual test has `@pytest.mark.writes_ok` and `EVA_ALLOW_WRITES=1` is explicitly set.
6. Tests must run sequentially. Parallel pytest-xdist workers are rejected.

The current exact host entry identifies the QA tenant only. It does **not** mean the Draft authorization document is complete or that a live run is currently permitted.

## Safety controls

| Control | Behaviour |
|---|---|
| Exact allow-list | Only the hostname listed in `config/allowed-hosts.json` is allowed. Apex domain, other tenants, wildcard hosts, and environment-based host additions are rejected. |
| No default target | There is no fallback to `https://evalytics.in`. |
| HTTPS only | The configured target must use HTTPS. |
| Read-only by default | POST, PUT, PATCH, and DELETE are blocked unless both write gates are satisfied. |
| Sequential execution | Parallel pytest-xdist workers are rejected. |
| Navigation throttle | At least 2 seconds between guarded document navigations; `EVA_MIN_INTERVAL` may increase this, never reduce it. |
| Emergency stop | Set `EVA_KILL=1` or create `.local/KILL`. |
| Report hygiene | Query strings are removed from reported URLs and credential-like report fields are redacted. |

Do not enable live tests until `docs/governance/AUTHORIZATION.md` is complete and the written evidence and limits have been recorded and checked. This work does not modify that authorization document.

## Important

- Do not run `pytest ui` against Evalytics as part of routine CI.
- Do not use a real customer's tenant.
- Do not add additional hostnames without a separately reviewed change.
- Do not put passwords, API keys, OAuth tokens, or other secrets in test data reports or logs.
