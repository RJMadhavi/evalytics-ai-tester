# ADR-0009: Central credential vault and execution-context access control

- **Status:** Accepted architecture; offline policy prototype implemented; provider selection and production adapter pending
- **Decision date:** 2026-12-18
- **Decider:** Madhavi Joshi (QA project owner)
- **Related:** ADR-0007, ADR-0008, AUTHORIZATION.md, CREDENTIAL-VAULT-ARCHITECTURE.md, GITHUB-ACTIONS-SECRETS-LIFECYCLE.md, TENANT-REGISTRY-DESIGN.md, USAGE-LEDGER-DESIGN.md
- **Scope:** Central storage and controlled retrieval of Evalytics synthetic test-account credentials. This ADR does not authorize live execution or account creation.

## Context

The test framework must support one owner/admin test account, at least two teacher accounts, and at least 300 student accounts. Credentials must be retained securely and reused across test runs. Hundreds of individual GitHub Actions environment secrets would be difficult to administer and are not the desired long-term account store.

The user approved Option B: support the official QA repository's GitHub Actions, a user's own GitHub Actions repository, and local execution. The framework must remain repository-independent, but each execution context must authenticate independently. A clone or fork must never inherit official QA credentials.

The existing canonical names are EVALYTICS_BASE_URL, EVALYTICS_USERNAME, and EVALYTICS_PASSWORD. The existing official QA GitHub environment secrets must not be deleted or migrated as part of this ADR. The current Python environment/keyring/prompt resolver is a bootstrap source, not a central vault.

## Decision

### 1. Central vault and separated registries

Adopt a central, provider-independent credential-vault architecture for application account credentials.

Keep four concerns separate:
1. Authorization registry: whether a tenant, activity, suite, and execution context are permitted.
2. Tenant/account registry: non-secret tenant/account identity, role, lifecycle, suite eligibility, and opaque vault references.
3. Credential vault: username/login identifiers, passwords, and any future approved authentication secrets.
4. Execution identity and policy: which workload or human may retrieve or manage a particular account credential.

Credentials do not grant authorization. A tenant URL, username, password, account reference, or successful vault lookup cannot authorize a test.

### 2. Execution surfaces (Option B)

The architecture supports:
- Official QA repository — GitHub Actions.
- User-owned repository — GitHub Actions.
- Local execution — authenticated developer machine.

Each surface authenticates independently:
- GitHub Actions uses workload identity federation, preferably GitHub OIDC, with exact trust conditions.
- Local execution uses a named human identity through a supported device/interactive login with MFA and a short-lived session.

A user-owned repository must be separately registered and explicitly allowed by vault policy. It never receives the official QA repository's credentials by inheritance. A local checkout similarly receives no access merely because the code was cloned.

### 3. Least-privilege, account-level access

Access policy must bind caller identity to tenant, authorization version, execution context, repository/ref/workflow or human identity, suite, account role, immutable account reference, and requested operation.

- The owner/admin credential is privileged and available only to the narrowly reviewed official provisioning/admin workflow after all required gates are satisfied.
- Teacher suites may retrieve only their assigned teacher account credentials.
- Student suites may retrieve only their assigned student account credentials.
- Test runners cannot list or export the account pool.
- A restricted provisioner may create a pending secret only within the approved QA account namespace and may not overwrite existing accounts or bulk-export credentials.
- User-owned repositories and local operators receive only separately assigned account namespaces after independent registration and approval.
- Unknown identities, unregistered repositories, unapproved execution contexts, unknown account references, or missing policy dependencies are denied by default.

### 4. Account inventory target

The initial inventory design supports:
- 1 existing owner/admin testing account;
- at least 2 teacher accounts;
- at least 300 student accounts.

The account references and metadata are stored in the account registry. Secret values are stored only in the central vault. The framework must retrieve one requested account/field at a time, not all credentials in a role pool.

The account target is not a statement that accounts already exist and is not permission to create them immediately. Account provisioning remains subject to the current tenant authorization, QA_ synthetic-data convention, email limits, and separate live-readiness gates.

### 5. Provider-neutral framework interface

Adopt one provider-neutral CredentialProvider contract for execution identity, account-specific read, pending account-secret creation, activation, rotation, and revocation. Tests and Page Objects must not depend on a specific vault SDK.

The current automation/common/secrets.py environment/keyring/prompt resolver is transitional. Adapt it behind the provider interface only after a vault provider is selected and a migration plan is reviewed.

### 6. Audit, lifecycle, and failure behavior

Vault and registry operations must emit append-only audit metadata without secret values. Account lifecycle states include pending, active, suspended, rotation_pending, revoked, and retired. No bulk credential export is permitted to test runners.

If identity, policy, registry, vault, or audit dependencies are unavailable or uncertain, credential access and provisioning fail closed. A failed or uncertain account-creation outcome must be reconciled before retry; do not automatically delete application accounts as compensation.

### 7. Authorization boundary

The current owner authorization covers the approved Madhavi's Academy tenant and explicitly mentions GitHub-hosted runner access. It does not explicitly confirm live execution from user-owned GitHub repositories or local machines. This ADR defines architecture support only. Keep those live access policies disabled until the owner confirms those execution contexts in writing and the shared authorization, quota, concurrency, and stop controls are implemented and reviewed.

The application repository remains permanently read-only. No live Evalytics tests, account creation, secret migration, or vault provisioning is authorized by this ADR.

## Consequences

- Hundreds of account credentials can be managed centrally without hundreds of GitHub environment secrets.
- GitHub Actions and local execution use different identity mechanisms but the same account-level policy.
- The official QA repository remains isolated from user-owned copies.
- Owner/admin credentials receive stronger restrictions than teacher/student credentials.
- The framework requires an account registry and a provider adapter in addition to the current environment/keyring resolver.
- Provider cost, hosting, recovery, and operational ownership remain undecided.

## Alternatives considered

| Alternative | Decision | Reason |
|---|---|---|
| Store every account as an individual GitHub environment secret | Rejected as the long-term design | Poor fit for a 300+ account pool and independent execution surfaces |
| Store one large JSON blob containing all accounts in one secret | Rejected | Increases blast radius, weakens account-level access, and makes rotation/audit/redaction harder |
| Commit account credentials in files or encrypted repository data | Rejected | Repository distribution and key management create unnecessary exposure |
| Store all credentials only in local keychains | Rejected | Does not provide a shared source for official and user-owned GitHub Actions |
| Central vault with independent workload/human identities and account-level policies | **Selected** | Supports all approved architecture surfaces while keeping credential and authorization boundaries separate |

## Implementation gates

1. Select a provider in a separate technology decision after comparing GitHub OIDC, local human MFA/device login, per-account policies, audit, recovery, availability, and cost.
2. The provider-neutral CredentialProvider Protocol, normalized identity/account policy evaluator, and in-memory fake-vault tests are implemented for offline validation.
3. Continue testing repository/ref/workflow identity constraints and local human identity constraints offline; the current prototype does not cryptographically verify identity tokens.
4. Continue testing role isolation, one-account retrieval, pending/active lifecycle, rotation/revocation, no-bulk-export, audit completeness, and fail-closed dependency outages.
5. Integrate the selected provider using fake/non-production credentials.
6. Review migration of existing official QA environment secrets separately. Do not delete or rotate them during the design phase.
7. Review account provisioning and live-readiness controls before creating any teacher/student accounts.

## Acceptance criteria

- Official QA GitHub Actions, registered user-owned GitHub Actions, and approved local execution are supported by one provider-neutral interface.
- Each execution surface authenticates independently.
- A clone/fork alone grants no vault access.
- User-owned workflows cannot retrieve official QA owner/admin credentials.
- Account-level role and suite restrictions are enforced by the vault policy, not only by test code.
- The design supports at least 2 teacher and 300 student account references.
- Test runners cannot list or export all credentials.
- Credential values never enter repository files, test data, workflow artifacts, logs, screenshots, traces, or reports.
- Unknown or unavailable identity, policy, registry, vault, or audit services deny access.
- Offline tests use fictional accounts and do not contact Evalytics.
- No provider is treated as selected and no live access is enabled until the remaining gates are approved.

## Supersession

This ADR supplements ADR-0008. It supersedes only the credential-storage and credential-source implementation direction where ADR-0008 or older lifecycle text assumes that each repository's GitHub environment secrets and local keyring are the final long-term credential store. ADR-0008's repository-independence, no-inheritance, execution-context distinction, and live-authorization restrictions remain in force.
