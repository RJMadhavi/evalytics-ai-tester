---
title: Authorization Evidence Ingestion and Versioning Design
status: Proposed design
---

# Authorization evidence ingestion and versioning design

## 1. Purpose and boundary

Define a controlled, auditable process for receiving written testing authorization, preserving its original evidence, translating the owner's decisions into structured metadata, and activating a version only after independent QA-admin verification and technical controls are ready.

This document is a design specification, not an implementation or activation. It does not authorize testing, change the current Madhavi's Academy authorization, enable another tenant, or approve additional execution contexts. The current record remains governed by [Testing Authorization and Scope](AUTHORIZATION.md).

## 2. Core principles

1. **Evidence, interpretation, verification and activation are separate.** Receiving an email or signed letter is not approval validation; verification is not activation.
2. **Original evidence stays private.** Store original emails with headers and attachments, or original signed letters, in a restricted private evidence store. Never commit them to this public repository.
3. **Metadata is sanitized.** The QA repository may contain only the minimum non-sensitive authorization metadata and a private evidence reference. Do not publish private contact details, full email addresses, signatures, credentials, tokens, or sensitive findings.
4. **Human verification is mandatory.** A QA administrator checks the sender/signer's identity and authority, scope, dates, limits, conflicts and evidence integrity. Do not automatically activate based on parsed email text.
5. **Versions are immutable.** Never edit an activated authorization in place. Renewal, amendment, scope expansion, replacement, or narrowing creates a new version linked to its predecessor.
6. **Fail closed.** Missing, ambiguous, conflicting, expired, revoked, unverified, or technically unenforceable requirements block governed live execution.
7. **Authorization is not execution evidence.** An active authorization does not mean any test has run or passed.

## 3. Evidence receipt and private storage

On receipt:

1. Record the received timestamp with time zone, channel (email or signed letter), receiving QA administrator, and a unique evidence ID.
2. Preserve the original email including full headers, body, and attachments, or the original signed document. Do not rely only on a copied message body.
3. Calculate a SHA-256 digest for the preserved original and attachments; record the digest in the private evidence index and the sanitized authorization metadata where appropriate. A hash supports integrity checking; it does not prove sender identity or authority.
4. Store evidence in an access-controlled, encrypted, version-preserving location with access logging, backup, retention and deletion rules. Restrict access to designated QA administrators.
5. Keep private contact details and any verification correspondence in the same restricted evidence boundary. Do not put them in public issues, PRs, reports or repository history.

The public QA repository stores only a non-secret evidence_ref such as a private vault record identifier. It must not contain a publicly resolvable URL or a link that exposes the evidence.

## 4. Identity and authority verification

The QA administrator must:

- Verify the sender address or signature against a previously trusted owner contact, not solely against details supplied in the new message.
- Where identity or authority is uncertain, confirm through an independent, previously known channel.
- Confirm that the person has authority over the exact application, tenant and environment named.
- Resolve conflicting instructions, amendments, revocations, dates, limits and execution-context decisions before proceeding.
- Record who verified the evidence, when, the verification method category, and the outcome. Keep private details and correspondence in the restricted evidence store.

If sender identity, signer authority, or scope cannot be verified, mark the evidence rejected or pending review; do not activate.

## 5. Authorization types and predecessor rules

The response template requires one of these authorization types:

| Type | Meaning | Predecessor requirement |
|---|---|---|
| NEW | First authorization record for the specified tenant/environment | No predecessor; record NONE |
| RENEWAL | New validity period for an existing authorized scope | Previous authorization ID and version required |
| AMENDMENT | Change to one or more terms of an existing authorization | Previous authorization ID and version required |
| SCOPE_EXPANSION | Add activities, tenants, environments or execution contexts | Previous authorization ID and version required; each added scope still requires explicit approval |
| REPLACEMENT | New record explicitly replaces an earlier record | Previous authorization ID and version required |

A reduction or restriction of scope is also a new version (normally an amendment or replacement); it must not silently edit the active record. A different tenant or environment requires its own explicit authorization and tenant registration. A renewal does not imply that old schedules resume.

## 6. Sanitized authorization metadata schema

The following is a logical schema for the authorization registry. It is illustrative and is not a live configuration file or a grant of permission.

    {
      "authorization_id": "AUTH-<unique-id>",
      "version": 1,
      "authorization_type": "NEW",
      "supersedes": { "authorization_id": null, "version": null },
      "evidence": {
        "evidence_id": "EVID-<unique-id>",
        "evidence_ref": "private-vault-record-id",
        "evidence_type": "owner_email",
        "sha256": "<64-hex-digest>",
        "received_at": "<ISO-8601-with-offset>",
        "received_via": "email"
      },
      "approver": {
        "display_name": "<sanitized-name-or-role>",
        "authority_status": "verified",
        "verified_by": "<qa-admin-id>",
        "verified_at": "<ISO-8601-with-offset>"
      },
      "target": {
        "application_id": "evalytics",
        "tenant_id": "<registered-tenant-id>",
        "authorized_origins": ["https://<exact-approved-host>"]
      },
      "validity": {
        "valid_from": "<ISO-8601-with-offset>",
        "valid_until": "<ISO-8601-with-offset>"
      },
      "activities": { "<activity-key>": { "decision": "approved_with_limits", "scope": [], "limits": {} } },
      "execution_contexts": {
        "official_qa_github_actions": { "decision": "approved", "constraints": {} },
        "user_owned_github_actions": { "decision": "not_specified", "constraints": {} },
        "tester_local": { "decision": "not_specified", "constraints": {} },
        "owner_operated_runner": { "decision": "not_specified", "constraints": {} }
      },
      "data_rules": {},
      "operating_window": {},
      "quotas": {},
      "exclusions": [],
      "stop_conditions": [],
      "lifecycle_state": "pending_review",
      "reviewed_by": null, "reviewed_at": null,
      "activated_by": null, "activated_at": null
    }

Schema rules:

- Store explicit decisions as approved, approved_with_limits, declined, or not_specified; do not collapse declined and unspecified.
- Every approved activity must have its required scope and measurable limits. An empty limits object is not an unlimited approval.
- Record exact tenant IDs and canonical origins; never accept a runtime-supplied arbitrary URL.
- Store execution-context decisions separately. Approval for official QA GitHub Actions does not imply approval for user-owned Actions or local execution.
- Keep contact details, credentials and private evidence content out of this metadata.
- Validate date/time values, time zones, units, quota windows, currency, and limit semantics before a record can progress.

## 7. Lifecycle states

received → pending_review → verified → controls_pending → active

Terminal or blocking states include rejected, expired, revoked, and superseded.

| State | Meaning | Live execution |
|---|---|---|
| received | Evidence arrived; not yet reviewed | Blocked |
| pending_review | Identity, authority or terms are being checked | Blocked |
| verified | Evidence and owner decisions verified; technical controls not yet confirmed | Blocked |
| controls_pending | Required technical safeguards are being implemented or tested | Blocked |
| active | QA administrator completed every gate and recorded activation | Eligible only within scope and runtime preflight |
| rejected | Evidence invalid, authority absent, or terms unacceptable | Blocked |
| expired | Validity period ended | Blocked |
| revoked | Owner withdrew permission | Blocked immediately |
| superseded | A later version replaced this version | Blocked |

All state transitions must produce an append-only audit event with the prior and new state, actor, timestamp, reason, and authorization version. Revocation must block immediately; no pending workflow or cached state may continue dispatching new requests.

## 8. Verification and activation checklist

Before activation, a QA administrator must confirm all of the following:

- [ ] Original evidence is preserved in the private evidence store and its reference is valid.
- [ ] Evidence integrity digest is recorded; sender/signer identity and authority are independently verified.
- [ ] Authorization type and predecessor ID/version are correct; no predecessor is overwritten.
- [ ] Exact application, tenant ID, environment and canonical origin are verified.
- [ ] Effective start/end dates, time zone, permitted days/hours and blackout handling are explicit.
- [ ] Every activity has an explicit decision, scope and measurable limits.
- [ ] Each execution context has an explicit decision; unspecified contexts remain blocked.
- [ ] Data rules, test-account boundaries, email/AI quotas, performance limits and cost caps are complete where applicable.
- [ ] Exclusions and stop conditions are explicit and technically enforceable.
- [ ] Conflicts with prior versions, owner instructions and existing registry mappings are resolved.
- [ ] Shared quota ledger, concurrency lock, emergency stop, audit trail, credential redaction and runner allow-list are implemented and verified for the intended execution context.
- [ ] Runtime checker and tenant/suite mappings consume this exact active version and fail closed on unknown or missing data.
- [ ] QA administrator records reviewer, activation actor, timestamp and decision.

If any item is incomplete, the record remains non-active. No manual status edit or credential change may bypass a failed gate.

## 9. Versioning, renewal, amendment and revocation

- Preserve every received evidence item and authorization version. Never delete or rewrite a prior approval to make it appear that newer terms were always in effect.
- A renewal creates a new version with a new evidence reference and explicit predecessor linkage. It does not create an automatic grace period.
- An amendment or scope expansion creates a new version; the prior version remains historically intact. Newly added activities or execution contexts are blocked until specifically approved and activated.
- A replacement explicitly marks the predecessor as superseded only when the new version is verified and activated according to policy.
- A narrowing of scope also creates a new version. If it reduces risk or records a revocation, apply the restrictive decision immediately as a stop control while the new record is processed.
- Revocation is an immediate block. Preserve the revocation evidence and audit event; do not wait for a replacement authorization.
- Expiry blocks live execution. QA assets and historical reports remain retained. Renewal never automatically resumes schedules; the owner must re-submit or explicitly confirm requests after activation.

## 10. Migration of the currently recorded authorization

The owner email dated 2026-12-13 is already recorded in [AUTHORIZATION.md](AUTHORIZATION.md) as the current authorization evidence, with an end date of 2027-03-31. If this design is implemented, migrate it as an existing authorization record/version 1, not as a newly received authorization, renewal, or scope expansion.

The migration must:

1. Preserve the original email privately and create a private evidence reference and integrity digest.
2. Verify the exact original message, sender and owner authority against the source mailbox; do not rely solely on this public summary.
3. Transcribe only the decisions and limits actually present in the email and reconcile them with the current authorization record.
4. Keep unspecified execution contexts and unresolved controls blocked. In particular, do not infer local or user-owned GitHub Actions permission.
5. Preserve the existing fail-closed behavior: the current runtime checker still requires reconciliation and must not be bypassed by changing Approved with limits to Approved.
6. Record a migration audit event and QA-admin review; activation is a separate decision after the implementation and all safeguards pass.

This design document does not claim that migration, evidence hashing, verification, or activation has been performed.

## 11. Privacy, retention and audit

- Private evidence storage must use least-privilege access, encryption at rest/in transit, access logs, backup and a documented retention/deletion policy.
- Retention must preserve legal/business requirements and the ability to explain which authorization version governed a historical run.
- Public repository records should reference evidence using opaque private IDs only. Do not store private mailbox URLs, email headers, phone numbers, signatures, or original messages.
- Audit events must record evidence receipt, verification, control review, activation, renewal, amendment, revocation, expiry and supersession without duplicating sensitive content.
- QA run records must capture authorization ID/version and execution context so results can be traced to the exact approval that governed the run.

## 12. Related artifacts

- [Authorization and scope](AUTHORIZATION.md)
- [Owner authorization request email template](templates/OWNER-AUTHORIZATION-REQUEST-EMAIL.md)
- [Owner authorization response email template](templates/OWNER-AUTHORIZATION-RESPONSE-EMAIL.md)
- [Tenant registry design](../automation/TENANT-REGISTRY-DESIGN.md)
- [Owner-operated execution model](../automation/OWNER-OPERATED-EXECUTION.md)
- [ADR-0008](../adr/ADR-0008-owner-access-without-repository-write.md)
