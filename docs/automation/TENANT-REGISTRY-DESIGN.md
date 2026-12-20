# Tenant registry — technical design

- **Status:** Design approved; implementation pending separate review
- **Date:** 2026-12-16
- **Decision authority:** ADR-0007

## 1. Purpose and invariants

The registry is the authoritative list of tenant targets that the owner may request. It is not a tenant discovery service and does not create Evalytics academies or tenants.

Non-negotiable invariants:

1. No free-form target URL reaches the runner.
2. Only a QA administrator can activate or change a tenant record.
3. Every active record maps to a separately verified written authorization.
4. Every run revalidates authorization and limits.
5. Unknown, expired, revoked, suspended, or incomplete records are not runnable.
6. The application repository and application configuration remain untouched.
7. Current authorization remains limited to Madhavi's Academy.

## 2. Record model

A tenant registry record should contain the following logical fields (the eventual storage schema may differ):

| Field | Meaning |
|---|---|
| tenant_registry_id | Immutable internal ID, not derived from a user-supplied URL |
| display_name | Safe owner-facing academy label |
| tenant_identifier | Verified canonical Evalytics tenant identifier |
| canonical_origin | Exact HTTPS origin |
| allowed_host | Exact hostname permitted for requests |
| environment | Production, staging, or other explicitly authorized environment |
| lifecycle_status | pending_review, active, suspended, expired, retired |
| authorization_id | Link to the authorization metadata record |
| authorization_version | Immutable version/hash/reference of the permission snapshot |
| approved_suite_ids | Explicit allow-list of suite IDs or capabilities |
| valid_from / valid_until | Effective dates, including timezone rules |
| permitted_days / permitted_window | Approved operating schedule |
| blackout_calendar_ref | Private/controlled reference to exam or blackout dates |
| concurrency_limit | Explicitly authorized concurrency |
| rate_and_volume_limits | API, email, AI, browser audit and other applicable limits |
| session_duration_limit | Maximum allowed run/session duration |
| data_policy | Synthetic-data prefix, allowed operations, retention and cleanup constraints |
| secret_reference_names | Names of secret references only; never values |
| private_contact_reference | Private pointer only; no contact detail in public metadata |
| created_by / reviewed_by | QA administrator identities |
| created_at / reviewed_at / updated_at | Audit timestamps |
| change_reason | Required reason for each material change |

Do not store the original authorization email, phone number, WhatsApp details, credentials, cookies, personal student data, or security findings in a public repository.

## 3. Authorization metadata

Authorization metadata is a structured interpretation of the written owner approval, not a replacement for the evidence. It should include:

- Authorizing party and their authority.
- Evidence location/reference held privately.
- Evidence type and date.
- Verifier and verification timestamp.
- Exact target identity and environment.
- Effective and expiry dates.
- Approved and explicitly declined activities.
- Limits and stop conditions.
- Change/revocation status.

A second reviewer is desirable for a new tenant or material scope change. If a second reviewer is unavailable, the QA administrator must record the single-review limitation and must not weaken any check.

## 4. Canonicalization and host validation

- Accept only a registry ID from the owner request; do not accept a URL.
- Resolve the registry ID server-side to its canonical origin.
- Require HTTPS and exact hostname equality.
- Reject user-info, nonstandard ports, path/query/fragment in the configured origin, wildcard hosts, suffix-only matches, redirects to unapproved hosts, and unexpected DNS/host changes where these can be safely detected.
- Never treat `*.evalytics.in` as an authorization allow-list.
- Never infer tenant identity from an email address, academy name, or arbitrary subdomain.
- Any change to the canonical host requires QA-admin review and fresh authorization verification.

## 5. Lifecycle

| State | Meaning | Runnable? |
|---|---|---|
| pending_review | Request received; evidence not fully verified | No |
| active | QA admin verified current authorization and all required controls | Yes, subject to per-run checks |
| suspended | Temporarily disabled by owner, QA admin, or safety event | No |
| expired | Authorization validity ended | No |
| retired | No longer offered for future runs; retained for audit | No |

State transitions must be audited. Expiry should automatically make a tenant non-runnable even if a background status update fails; the date check is authoritative.

## 6. Registration workflow

1. Owner submits a registration request identifying the tenant and intended test purpose.
2. System creates a non-runnable `pending_review` request. It must not probe the supplied tenant.
3. QA administrator obtains written authorization from the tenant owner through a trusted channel.
4. QA administrator verifies the authorizing party, exact target, dates, permitted activities, limits, blackout periods, emergency contact, data rules, and reporting conditions.
5. QA administrator maps each permission to a reviewed suite and enforceable runtime control.
6. QA administrator records metadata and private evidence reference.
7. QA administrator activates the record only after all required controls have been implemented and tested offline.
8. A run request revalidates the current authorization and registry record.

If the owner supplies incomplete or conflicting details, retain the request as pending or reject it. Do not infer permission from prior tenant authorization.

## 7. Suite mapping

The tenant registry must not contain a broad boolean such as `testing_allowed=true`. It must map specific capabilities/suites to explicit owner-approved scope. A tenant authorized for functional UI tests is not automatically authorized for security, performance, API, AI, or multi-tenant tests.

For the current Madhavi's Academy record, the mapping must reflect `docs/governance/AUTHORIZATION.md` exactly. Manual-only security permission must not enable automated security scenarios. No load/stress/soak or AI-agent suite may be mapped under the current authorization.

## 8. Audit events

Record immutable events for:

- Registration requested.
- Evidence verified or rejected.
- Tenant activated, suspended, expired, or retired.
- Authorization scope/limit changed.
- Suite mapping changed.
- Owner run request accepted or blocked.
- Emergency stop/cancellation.
- Credential reference rotated (never record secret values).

Each event records actor, timestamp, tenant ID, old/new state or version, and reason. Do not include private evidence or sensitive data in event payloads.

## 9. Security and operational tests required before activation

Offline tests must cover unknown IDs, URL injection attempts, suffix-host confusion, expired and revoked authorizations, invalid dates/timezones, suite mismatch, missing limits, state transitions, role separation, audit completeness, and tampered registry records.

Activation must remain blocked until the authorization checker, runtime allow-list, quota ledger, global concurrency lock, stop controls, and report redaction are all reconciled with the tenant record.

## 10. Authorization expiry and renewal

The registry lifecycle status and the authorization validity dates are separate safeguards. The `valid_until` date is authoritative: an authorization is expired when that date/time is reached, regardless of a stale `active` lifecycle flag, cached portal state, valid credentials, or an already-created schedule. The preflight service and runner must check validity at request acceptance, dispatch, and immediately before the first target request.

On expiry:
- The tenant becomes non-runnable for all governed live execution.
- Individual-case, feature-suite, and full-regression requests are blocked.
- Pending schedules are paused or marked blocked and are not automatically replayed.
- Existing QA assets and history are retained; expiry does not delete test cases, automation, reports, evidence references, defect links, or prior authorization versions.
- Offline-only validation may continue only when it cannot contact the tenant or consume its quotas.

Renewal workflow:
1. The owner supplies new written authorization identifying the exact tenant/environment, validity dates, permitted and declined activities, limits, and any changed conditions.
2. The QA administrator verifies the authorizing party and evidence privately, checks all scope and safety details, and records the evidence reference without publishing the original email or private contact information.
3. Create a new immutable authorization version and audit event. Retain the previous version and its historical dates; do not overwrite the evidence or backdate the renewal.
4. Reconcile approved suite IDs, test-case eligibility, time windows, quotas, blackout rules, stop conditions, and required technical controls against the new approval.
5. Keep the tenant non-runnable until all required controls are implemented and verified. Only the QA administrator may activate the renewed version.
6. Do not automatically resume schedules or queued run requests. The owner must review and resubmit or confirm them; normal preflight checks apply.

A renewal for the same tenant may retain its stable registry ID while advancing the authorization version. A different tenant or environment requires a separate registration and written authorization. A scope expansion requires explicit written approval and enforceable controls for the added capability. Credentials or a portal request never renew or activate authorization.

There is no implicit grace period. If renewal is not verified by expiry, live execution remains blocked. The owner may continue to view the test inventory and historical reports and request renewal, but cannot run live tests until activation is complete.


## Credential references (no secret values)

The tenant registry must not store passwords, API tokens, SMTP credentials, or other secret values. It may store non-secret metadata identifying the credential purpose, approved source type, and reference needed by the execution adapter. The reference must not contain a recoverable secret.

For GitHub Actions, the executing repository supplies its own environment secrets using the canonical names `EVALYTICS_BASE_URL`, `EVALYTICS_USERNAME`, and `EVALYTICS_PASSWORD`. For local execution, the same names are resolved through an OS credential store/keyring, process environment, or secure prompt. The registry does not need to know or read the secret value.

The tenant registry binds the tenant ID to its canonical origin, authorization, approved suite, limits, and lifecycle state. It must not accept a free-form URL, arbitrary environment name, secret name, or credential value from the owner at run time. The runner compares the configured base URL with the registry's canonical origin and exact-host allow-list.

A GitHub environment or a set of credentials does not activate a tenant. Only a QA administrator may register and activate a tenant after independently verifying its written authorization. The current registry remains limited to Madhavi's Academy. See [ADR-0008](../adr/ADR-0008-owner-access-without-repository-write.md) and [execution credential storage and lifecycle](GITHUB-ACTIONS-SECRETS-LIFECYCLE.md).

## Authorization evidence intake and version history

Tenant registration consumes a QA-admin-verified authorization version; it does not parse owner email and activate a tenant automatically. Use the [owner request template](../governance/templates/OWNER-AUTHORIZATION-REQUEST-EMAIL.md) and [owner response template](../governance/templates/OWNER-AUTHORIZATION-RESPONSE-EMAIL.md) for written intake. The [authorization ingestion design](../governance/AUTHORIZATION-INGESTION-DESIGN.md) specifies the private evidence store, sanitized metadata schema, evidence references and hashes, predecessor linkage, lifecycle/audit events, and activation checks. Preserve every prior version; renewal, amendment, scope expansion, replacement, and narrowing create a new immutable version. Unknown, ambiguous, expired, rejected, or unverified records remain non-runnable.

## Account credential references and access policy

The tenant registry remains the authority for tenant identity, canonical origin, authorization version, permitted scope, limits, and lifecycle. Account credentials are managed through the separate account registry and central vault defined in [ADR-0009](../adr/ADR-0009-central-credential-vault-and-access-control.md) and [the credential-vault architecture](CREDENTIAL-VAULT-ARCHITECTURE.md).

The account registry may associate a tenant and account reference with a role, synthetic alias, lifecycle status, allowed suite IDs, and opaque vault reference. It must not store login passwords, tokens, or other secret values. The vault must resolve one account reference and one requested credential field at a time; test runners must not list or export the complete account pool.

A tenant becoming active does not automatically activate every account or grant every execution surface access. Each read/write operation is separately constrained by the authenticated workload or human identity, tenant, authorization version, execution context, suite, account role, account reference, and operation. Unknown or unavailable identity, policy, registry, vault, or audit dependencies fail closed.

The initial account-pool design supports one existing owner/admin test account, at least two teachers, and at least 300 students. The owner/admin credential is restricted to the official provisioning/admin workflow. Teacher/student suites receive only their assigned role-specific account references. This inventory target is not evidence that accounts exist and does not itself authorize account creation.

The current official GitHub environment secrets remain unchanged until a provider is selected, integrated, and separately approved for migration. User-owned GitHub repositories and local execution do not inherit official credentials. Their live vault policies remain disabled until the owner confirms those execution contexts in writing and all central controls are verified.

## Authorization evidence intake and version history

Tenant registration consumes a QA-admin-verified authorization version; it does not parse owner email and activate a tenant automatically. Use the [owner request template](../governance/templates/OWNER-AUTHORIZATION-REQUEST-EMAIL.md) and [owner response template](../governance/templates/OWNER-AUTHORIZATION-RESPONSE-EMAIL.md) for written intake. The [authorization ingestion design](../governance/AUTHORIZATION-INGESTION-DESIGN.md) specifies the private evidence store, sanitized metadata schema, evidence references and hashes, predecessor linkage, lifecycle/audit events, and activation checks. Preserve every prior version; renewal, amendment, scope expansion, replacement, and narrowing create a new immutable version. Unknown, ambiguous, expired, rejected, or unverified records remain non-runnable.