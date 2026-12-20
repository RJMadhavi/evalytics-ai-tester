# Offline authorization safeguards

- **Status:** Implemented for offline validation; live-execution readiness not established
- **Purpose:** Validate authorization document structure, effective dates, exact tenant/origin, requested activity scope, and fail-closed behavior without contacting Evalytics.
- **Test data:** Unit tests use fictional authorization records only. Those records are not approvals and must never be copied into the live authorization document.

## 1. Trust boundary

The module automation/common/authorization.py reads the local docs/governance/AUTHORIZATION.md file and returns validation problems. It does not retrieve, authenticate, or verify the original private email/letter. A non-placeholder evidence reference is a metadata check only; it is not proof of sender identity, authority, integrity, or authenticity. Evidence verification remains a separate QA-admin governance activity.

A passing offline authorization unit test means only that the fictional fixture satisfies the parser's declared rules. It does not mean:
- The current owner evidence has been independently verified.
- A tenant is active in a tenant registry.
- The owner approved a particular execution context.
- Runtime quotas, global concurrency, scheduling, or stop controls are operational.
- Live testing is enabled or safe.

## 2. Implemented validation

The offline authorization parser validates:

1. Front matter exists and contains unique id, title, and status fields.
2. Required authorization metadata fields exist and are not placeholders.
3. The status is exactly Approved or Approved with limits; Draft, missing, expired, revoked, or unknown statuses block.
4. Start, end, and owner-confirmation dates are real YYYY-MM-DD calendar dates.
5. The validity period is ordered and the supplied validation date is within the inclusive start/end dates.
6. The owner-confirmation date falls within the authorization validity period.
7. The target is an exact HTTPS origin with no user-info, non-default port, path, query, or fragment.
8. The target hostname appears explicitly in the authorization tenant field and passes the exact host allow-list.
9. Each requested activity maps to one explicit authorization table row. Missing, duplicate, ambiguous, blank, or declined decisions block.
10. Approved-with-limits rows have non-placeholder limits.
11. A row marked manual-only cannot authorize automated execution.
12. Unknown execution modes block.

Additional scope-boundary rules: scope decisions are read only from the explicitly named `Permitted testing scope` section; similarly formatted tables elsewhere cannot grant permission. An empty requested-scope list or blank requested scope also blocks authorization.

The checker does not infer permission from a related activity, a credential, a tenant URL, or a broad status. In particular, security subcategories map to the owner's single Security testing row, which is manual-only under the current authorization and therefore blocks automated execution.

## 3. Fictional offline test coverage

automation/common/tests/test_authorization.py contains a fictional record with a reserved test tenant hostname and fictional evidence reference. Tests cover:
- Valid limited approval.
- Inclusive start and expiry dates.
- Not-yet-effective and expired authorization.
- Invalid/impossible dates and reversed validity period.
- Missing/malformed/duplicate front matter.
- Missing or placeholder evidence metadata.
- Confirmation date outside the validity period.
- Wrong tenant, wildcard tenant, non-origin URL, user-info, and non-standard port.
- Missing, explicitly declined, manual-only, placeholder-limit, and duplicate scope rows.
- Unknown execution mode and require_authorization raising a blocking error.

All tests are local unit tests. They must not import browser fixtures, read real credentials, send HTTP requests, or contact the Evalytics tenant.

## 4. Remaining live-execution gates

This work does not implement or certify the following controls:
- Durable shared usage/quota ledger across manual and automated activity.
- Global concurrency-one lock across all execution entry points.
- Owner-operated request/dispatch service.
- Fresh per-run exam-calendar and emergency-contact confirmation.
- Independent out-of-band emergency stop and runner reconciliation.
- Execution-context approval for user-owned GitHub Actions and local live execution.
- Final credential-vault provider, workload identity, and vault access policy.
- End-to-end evidence verification and immutable authorization registry activation.

The current authorization remains limited to madhavis-academy.evalytics.in. Keep EVA_LIVE_TESTS_ENABLED unset. Do not set the login POST path by guessing or probing. No live test should be started because this parser or its offline tests pass.

## 5. Offline validation command

~~~bash
python -m pip install -r automation/requirements.txt
PYTHONPATH=automation python -m pytest automation/common/tests -q
~~~

A successful result is evidence only that the offline unit-test suite passed for the tested commit. It is not an application test result or live-readiness approval.
