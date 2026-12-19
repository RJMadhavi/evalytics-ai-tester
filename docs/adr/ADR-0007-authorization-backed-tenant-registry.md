# ADR-0007: Authorization-backed tenant registry and QA-admin registration

- **Status:** Accepted
- **Date:** 2026-12-16
- **Deciders:** Madhavi Joshi (QA project owner)
- **Related:** ADR-0006; `docs/governance/AUTHORIZATION.md`; `docs/governance/CAPACITY-RULES.md`
- **Scope:** QA framework and owner-operated test-request experience only. This ADR does not authorize application testing or change the application repository.

## Context

ADR-0006 established a fixed single-tenant functional pilot and reserved an extension point for future individually approved tenant profiles. The owner-operable execution requirement adds a user experience in which the application owner can choose the tenant for a requested run. That flexibility must not turn an arbitrary URL into an authorized target.

The current written authorization, recorded in `docs/governance/AUTHORIZATION.md`, covers only `https://madhavis-academy.evalytics.in`, from 2026-12-13 through 2027-03-31, and only the activities and limits stated there. It does not authorize another tenant, production multi-tenancy testing, load/spike/stress/soak testing, vulnerability scanning, penetration testing, automated security testing, AI-agent testing, or parallel execution.

## Decision

1. Provide an owner-facing tenant selector backed only by a centrally maintained tenant registry.
2. The owner may select an existing registered tenant for which a current, verified authorization record exists. The UI must not accept a free-form URL as an execution target.
3. **Only a QA administrator may register, activate, change, suspend, or retire a tenant profile.** The owner may request a new tenant registration, but cannot make it runnable.
4. Before registration, the QA administrator must obtain and independently verify tenant-specific written authorization, confirm its issuer, effective dates, exact tenant identity/host, permitted test types, limits, operating window, stop conditions, data rules, and emergency contact. Ambiguity means no registration.
5. A tenant is runnable only when its registry record is active and its authorization is current, verified, and compatible with the requested suite. Selection is not authorization.
6. Authorization is evaluated for every run, not only when the tenant is added. Expired, revoked, suspended, missing, contradictory, or unverifiable authorization fails closed.
7. The registry stores references and operational metadata, not private evidence, credentials, personal data, or private emergency-contact details. Original authorization evidence and sensitive contacts remain in an approved private location.
8. Every run records the selected tenant registry ID and authorization-record version/reference so the target and permission basis are auditable.
9. The current Madhavi's Academy authorization remains the only active authorization unless and until another tenant is separately verified and registered. No additional tenant is implied by this ADR.

## Rationale

- **Separate choice from permission:** the owner can identify the intended target without being able to grant testing authority.
- **Prevent arbitrary-target execution:** rejecting free-form URLs and unknown tenant IDs reduces accidental requests to unrelated customer or production environments.
- **Independent verification:** the person requesting a run should not be the sole authority who converts a new target into an executable target.
- **Least privilege:** each tenant receives only the suites, dates, hours, quotas, data permissions, and stop conditions in its own authorization.
- **Continuous validity:** checking authorization at run time prevents a previously registered tenant from remaining executable after expiry, revocation, or a scope change.
- **Auditability:** recording registry and authorization versions makes it possible to explain which permission set governed a run.
- **Preserve the pilot:** this design adds a governed extension path without changing the current single-tenant authorization or enabling production tenant-isolation testing.

## Alternatives considered

| Alternative | Decision | Reason |
|---|---|---|
| Owner enters any tenant URL and runs tests | Rejected | A URL is an address, not proof of authorization; this creates arbitrary-target risk. |
| Owner can self-register a tenant and run immediately | Rejected | The requester could unintentionally or deliberately bypass independent scope verification. |
| Owner can self-register, but a separate approval toggle is required | Rejected for this project | It still mixes registration authority with request authority and makes accidental activation easier; the QA-admin gate is clearer. |
| Hard-code Madhavi's Academy forever | Rejected as the long-term architecture | It prevents a controlled future extension, although the current authorization remains limited to this tenant. |
| QA administrator registers only after written authorization is verified | **Selected** | Clear separation of duties, explicit evidence, fail-closed behavior, and auditable permission boundaries. |

## Consequences

- A tenant registry and QA-admin registration workflow are required before multi-tenant selection is implemented.
- Tenant records need lifecycle states such as `pending_review`, `active`, `suspended`, `expired`, and `retired`.
- The owner UI must show only eligible tenants and explain why a tenant is unavailable without exposing private evidence.
- The execution service must revalidate tenant, suite, authorization dates, limits, and safety controls at dispatch and immediately before execution.
- Registry changes require reviewable audit events.
- No runtime capability to create an academy, create a tenant, enumerate tenants, or probe arbitrary subdomains is permitted.
- This ADR does not select a database, hosting provider, authentication provider, or GitHub dispatch mechanism. Those require a separate technical design and security review.
- The application repository remains read-only. All implementation belongs in the QA repository or a separately approved QA-owned service.

## Registration checklist

A QA administrator must not activate a tenant until all applicable fields are verified:

- Legal/operational identity of the authorizing owner and authority to grant permission.
- Exact tenant identifier, academy identity, HTTPS origin, and allowed hostname.
- Written authorization evidence reference, verifier, verification date, effective date, expiry date, and revocation status.
- Explicitly approved test types and test-case/suite restrictions.
- Per-run, daily, monthly, and spend limits as applicable.
- Permitted days, hours, timezone, exam blackout dates, concurrency, and request pacing.
- Permitted test accounts, synthetic-data rules, email rules, and cleanup rules.
- Emergency stop contact availability and stop conditions.
- Reporting and private security-disclosure requirements.
- A tested mapping from each permission to enforceable runtime controls.

## Revisit when

- A second tenant is proposed.
- The owner-facing request experience or registry is ready for implementation.
- The authorization evidence, verification process, or operator roles change.
- A tenant is suspended, expires, or its owner changes the approved scope.
