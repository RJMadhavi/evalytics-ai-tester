# Central credential-vault architecture and access control

- **Status:** Architecture approved; offline access-policy prototype implemented; provider selection and production adapter pending
- **Decision basis:** User-approved Option B — support official QA GitHub Actions, user-owned GitHub Actions, and local execution.
- **Related:** ADR-0008, ADR-0009, GITHUB-ACTIONS-SECRETS-LIFECYCLE.md, TENANT-REGISTRY-DESIGN.md, USAGE-LEDGER-DESIGN.md, AUTHORIZATION.md
- **Scope:** Credential storage, identity, retrieval, account inventory, access control, audit, and lifecycle. This document does not authorize live execution or account creation.

## 1. Decision and objectives

Use one central, provider-independent credential-vault architecture for the Evalytics test-account credentials. The same framework must be able to request credentials from the approved vault through three execution surfaces:

1. Official QA repository — GitHub Actions.
2. User-owned repository — GitHub Actions.
3. Local execution — an authenticated developer machine.

All execution surfaces authenticate independently. Cloning or forking the QA repository does not grant access to the vault, the official repository's credentials, or Madhavi's Academy accounts.

The vault is the authoritative store for application account credentials. The tenant/account registry stores non-secret metadata and secret references only. The authorization registry remains the authority for permission to test. These are separate responsibilities:

- **Authorization:** whether an activity, tenant, suite, and execution context are permitted.
- **Account registry:** which synthetic accounts exist, their roles/status, and which vault references belong to them.
- **Credential vault:** the secret values required to authenticate as a specific account.
- **Execution identity:** which workflow or person is asking for a credential and what that identity may access.

A valid credential never grants test authorization.

## 2. Initial account inventory target

The initial account-pool design must support at least:

| Account role | Minimum target | Intended use |
|---|---:|---|
| Owner/Admin | 1 existing test account | Controlled provisioning and administrative workflows |
| Teacher | 2 | Teacher authentication and teacher-specific functional workflows |
| Student | 300 | Student authentication and student-specific functional workflows |
| **Total** | **303** | **One owner/admin plus 302 teacher/student accounts** |

The existing owner/admin account was created specifically for testing. Its credentials must be treated as privileged administrative credentials, not as a general-purpose test-user credential.

The account counts are a design target, not evidence that the accounts have been created or permission to create them immediately. Account provisioning remains subject to the approved tenant, synthetic-data rules, email limits, application workflow, and live-execution gates. If each new account requires one email, the current owner limit of 20 emails/day is a shared ceiling across all test-email workflows; the account plan must reserve capacity and use controlled batches. Do not assume every account requires an email or that all daily email capacity is available for account creation.

## 3. Logical architecture

~~~mermaid
flowchart TB
    subgraph Callers["Execution surfaces"]
      Official["Official QA GitHub Actions"]
      UserRepo["User-owned GitHub Actions"]
      Local["Local developer machine"]
    end

    Identity["Identity and workload authentication"]
    Policy["Central access-policy decision"]
    Registry["Tenant and account registry<br/>metadata + secret references"]
    Vault["Central credential vault<br/>secret values"]
    Runner["Evalytics QA framework<br/>CredentialProvider interface"]
    Audit["Append-only security audit events"]

    Official --> Identity
    UserRepo --> Identity
    Local --> Identity
    Identity --> Policy
    Policy --> Registry
    Policy --> Vault
    Registry --> Runner
    Vault --> Runner
    Runner --> Audit
    Policy --> Audit
    Vault --> Audit
~~~

The provider implementation must preserve these boundaries. The test framework must not contain provider-specific SDK calls in Page Objects or test cases.

## 4. Secret and metadata model

### 4.1 Credential values

The vault stores the secret values for each account, including the login identifier and password. Where an application account later uses additional authentication material, store it as a separately named secret field with its own purpose and policy.

Use a stable logical reference such as:

~~~text
tenant/madhavis-academy/accounts/owner-admin/owner-admin-001
tenant/madhavis-academy/accounts/teacher/teacher-001
tenant/madhavis-academy/accounts/teacher/teacher-002
tenant/madhavis-academy/accounts/student/student-001
...
tenant/madhavis-academy/accounts/student/student-300
~~~

These are logical paths, not provider-specific secret names. The final provider adapter may map them to its native secret identifiers.

Do not put passwords or other secret values in GitHub environment variables as the long-term account store, repository files, TOML/JSON/YAML, test data files, command-line arguments, workflow inputs, logs, screenshots, traces, artifacts, or reports.

### 4.2 Non-secret account registry

The registry stores metadata needed to select and govern an account:

| Field | Purpose |
|---|---|
| account_ref | Immutable logical account reference |
| tenant_id | Authorization-backed tenant ID |
| role | owner_admin, teacher, or student |
| synthetic_alias | Non-secret test alias, e.g. QA_TEACHER_001 |
| lifecycle_status | pending, active, suspended, rotation_pending, revoked, retired |
| vault_secret_ref | Opaque pointer to the vault entry; never the value |
| allowed_suite_ids | Reviewed suites permitted to use this account |
| created_by_run_id | Run that provisioned the account, if applicable |
| created_at / updated_at | Audit timestamps |
| last_verified_at | Last successful credential/account validation |
| change_reason | Required reason for material changes |

The account registry should not expose passwords. The login identifier/email should be held in the vault where it is treated as credential material; the registry uses a synthetic alias and immutable account reference. Do not store real student information.

### 4.3 Account selection

Tests request an account by immutable reference or an approved selector such as tenant + role + suite. The provider returns only the requested account's required fields. It must not return a whole role pool or all 300 student credentials to a test process.

A selector is resolved server-side through the account registry. Unknown, inactive, mismatched-tenant, or suite-ineligible accounts fail closed.

## 5. Identity and access control

### 5.1 Independent caller identities

| Execution surface | Authentication to the vault | Required restrictions |
|---|---|---|
| Official QA GitHub Actions | GitHub OIDC workload identity | Exact repository identity, protected ref, reviewed workflow, approved GitHub environment, expected OIDC audience |
| User-owned GitHub Actions | Separately registered GitHub OIDC workload identity | Exact owner/repository identity, approved workflow/ref/environment, separate namespace/policy; no inheritance from official QA identity |
| Local execution | Human identity through the provider's interactive/device authorization flow with MFA | Named user, approved group/role, tenant/account assignment, short-lived session; no shared static vault token |

The final provider must support short-lived authentication for workloads and humans. Do not create a long-lived vault token and commit it to the repository or store it as a GitHub secret.

For GitHub OIDC, the trust policy must constrain at least the immutable repository identity where supported, repository owner, ref, workflow identity/path, environment, and audience. A repository name alone is not sufficient. Untrusted pull-request code, forks, arbitrary branches, and unreviewed workflows must not receive credential access.

For local access, use the provider's supported human login/device flow with MFA. A short-lived session token may be held in the operating system credential store. Do not cache the application account passwords in a local plaintext file.

### 5.2 Account-level authorization

Access is decided using both caller identity and account attributes:

- tenant ID;
- execution surface and repository/user identity;
- protected ref and workflow identity for GitHub;
- authorization version and execution-context approval;
- suite ID and test purpose;
- account role and immutable account reference;
- requested operation (read, create, rotate, revoke);
- account lifecycle status.

The policy must deny by default. A caller may not broaden access by changing a test parameter, secret path, environment name, tenant URL, role, or account ID.

### 5.3 Least-privilege role model

| Principal | Allowed operations | Explicitly denied |
|---|---|---|
| QA administrator | Register account references; approve access policies; suspend/revoke; review audit metadata | Read/export all plaintext credentials as a routine operation |
| Account provisioner (restricted workflow identity) | Create a pending secret for a new QA_ account; activate only after provisioning verification; write only within the approved tenant/account namespace | Read owner/admin secret unless the provisioning step specifically requires it; overwrite existing accounts; bulk export; delete account pools |
| Official QA test runner | Read only the account references and fields required by its approved suite | List/read the entire vault; create or rotate credentials unless explicitly running the provisioner capability |
| Registered user-owned workflow | Read only its separately assigned account namespace after independent registration and approval | Read official QA owner/admin credentials or another repository's namespace |
| Approved local QA operator | Read only assigned accounts through a short-lived human session | Bulk export, shared static token, access to accounts outside assigned role/tenant |
| Application owner / run requester | Request approved tests and view permitted run metadata | Direct vault access, plaintext passwords, policy editing, secret rotation, or repository write access |

The owner/admin application account is a privileged credential. It is available only to the narrowly reviewed official provisioning/admin workflow after all required authorization and runtime controls are approved. It must not be injected into general PR CI, student tests, teacher tests, or untrusted fork workflows.

### 5.4 Execution-context approval remains separate

The current owner authorization explicitly covers GitHub-hosted runner access to the approved tenant. It does not explicitly confirm live execution from user-owned GitHub repositories or local machines. The architecture supports those surfaces, but their live vault policies must remain disabled until the owner confirms those execution contexts in writing and the central controls are implemented and reviewed.

A vault policy cannot create owner authorization. QA-admin registration of a user-owned repository or local operator also cannot expand the owner's scope.

## 6. Provisioning and credential lifecycle

### 6.1 Controlled account creation

The account-provisioning workflow is a distinct, privileged capability. It must not be embedded as unrestricted setup behavior in every test run.

Proposed lifecycle:

1. Select an active tenant and a reviewed provisioning suite.
2. Generate a synthetic identity with the required QA_ prefix and a strong unique password in memory.
3. Create a pending account-registry entry and pending vault credential reference.
4. Create the account through the approved Evalytics workflow.
5. Verify the account creation result without logging the password or exposing real user data.
6. Mark the account and vault reference active only after the application result is confirmed.
7. Record the account reference, role, run ID, and audit event; never record the secret value.

Failure handling:
- If the vault cannot create the pending secret, do not submit the account-creation action.
- If account creation fails, revoke the pending secret and record a safe failure reason.
- If account creation succeeds but vault activation or registry update fails, stop provisioning, mark the account as requiring reconciliation, and do not retry account creation blindly.
- If the outcome is uncertain, preserve the pending record and reconcile before retrying.
- Do not automatically delete the application account as compensation. Cleanup/deletion requires its own approved workflow and must not perform bulk deletion.

The application account-creation behavior, required fields, invitation/verification behavior, and whether a password can be assigned directly must be confirmed from approved test design before implementing the provisioner.

### 6.2 Reuse and rotation

- Reuse active synthetic accounts across regression runs where test isolation permits.
- Use separate account references for separate roles and test purposes.
- Rotate credentials through a controlled process; update the vault value and record an audit event.
- A failed or uncertain rotation must not silently replace the active credential.
- Revoked or suspended accounts are not returned to tests.
- The owner/admin credential has a stricter rotation and access policy than teacher/student credentials.
- Do not print secrets to verify that a rotation succeeded.

### 6.3 Retention and cleanup

Synthetic accounts may remain in the academy for regression reuse under the owner-approved data rules. Keep the account inventory and credential references until the account is formally retired. Do not bulk-delete accounts or secrets. Retiring a credential does not automatically delete the corresponding Evalytics account.

## 7. Framework integration contract

The framework should expose one provider-neutral interface. Proposed logical operations:

~~~python
class CredentialProvider:
    def authenticate_execution_context(self): ...
    def get_account_credential(self, tenant_id, account_ref, field): ...
    def create_pending_account_credential(self, tenant_id, account_ref, values, metadata): ...
    def activate_account_credential(self, tenant_id, account_ref): ...
    def rotate_account_credential(self, tenant_id, account_ref, field, value): ...
    def revoke_account_credential(self, tenant_id, account_ref, reason): ...
~~~

The provider-neutral Protocol and normalized access-policy evaluator are implemented in automation/common/credential_access.py. The in-memory fake provider and fictional identity/account tests are in automation/common/tests/test_credential_access.py. This is an offline policy prototype only: it does not authenticate real GitHub OIDC tokens, perform human login, persist secrets, or connect to a vault provider. Provider-specific adapters remain unimplemented. Tests and Page Objects must depend only on the interface.

The provider must:
- resolve account references through the tenant/account registry;
- verify caller identity and policy for every read/write operation;
- return only the requested account field;
- avoid logging returned values;
- reject unknown fields, tenants, accounts, operations, and selectors;
- use short-lived authorization and bounded secret leases where supported;
- emit audit metadata without secret values;
- fail closed when identity, policy, registry, vault, or audit dependencies are unavailable.

The current common/secrets.py environment/keyring/prompt implementation is a local/bootstrap provider, not a central vault integration. It must be adapted behind the common interface only after a provider and migration plan are approved. Do not silently change the existing canonical credential contract or remove the current GitHub environment secrets during this design phase.

## 8. Audit and monitoring

Record append-only events for:
- workload or human authentication success/failure;
- policy allow/deny decisions;
- credential read (account reference and field name, never value);
- pending account secret created, activated, rotated, suspended, revoked, or retired;
- account-registry lifecycle change;
- failed vault access, unusual access volume, or policy denial;
- credential access by execution context, repository/ref/workflow or local identity;
- emergency suspension or access revocation.

Each event includes timestamp, caller identity, tenant ID, account reference, operation, run/request ID, authorization version, policy version, outcome, and safe reason. Never record passwords, login identifiers where not needed, tokens, cookies, private owner contact details, real student data, or secret values.

Alert and block on unexpected bulk reads, repeated denials, access from an unregistered repository, access to owner/admin credentials by a non-provisioning workflow, or use outside the approved execution context.

## 9. Threats and controls

| Threat | Required control |
|---|---|
| Repository clone attempts to inherit official secrets | Vault does not trust repository contents; independent OIDC identity and exact trust policy |
| Compromised user-owned repository | Separate namespace and limited account subset; no owner/admin credential; owner approval required |
| Malicious pull-request code | No OIDC/vault permission in untrusted PR workflows; protected ref/environment checks |
| Student test reads teacher/admin credentials | Account-level role/suite policy; single-account field retrieval |
| Test parameter changes secret reference | Server-side registry resolution; reject arbitrary paths |
| Vault or registry outage | Fail closed before account creation or application traffic |
| Secret printed in logs or artifacts | Redaction, no debug dumps, narrow step scope, log/evidence review |
| Stale credential or abandoned account | Lifecycle status, last-verified metadata, controlled rotation/revocation |
| Bulk credential extraction | No list/export permission for runners; rate/volume anomaly detection |
| Compromised local machine | MFA, short-lived sessions, OS-protected token cache, revocation, limited account assignment |

## 10. Provider selection — deliberately deferred

No central vault product is selected by this ADR. Provider selection must compare:
- GitHub OIDC federation and exact trust conditions;
- human device authorization/MFA for local execution;
- secret-level or path-level access policies;
- short-lived tokens/leases and audit event quality;
- tenant/account namespace isolation;
- availability and failure behavior;
- encryption/key management, backup, recovery, and retention;
- integration effort for Python;
- cost and operational ownership.

The selected provider must support both GitHub workload identity and human local identity without requiring long-lived shared credentials. A provider that cannot enforce per-account access or independent repository trust is not acceptable.

## 11. Implementation phases and acceptance criteria

1. Review this architecture and ADR-0009.
2. Select a provider and record a separate technology decision.
3. Extend the offline fake-vault/policy prototype where provider-specific claims or lifecycle behavior require it.
4. Test official-repository, user-owned-repository, and local identity claims; verify that clone/fork does not grant access.
5. Test account-level read/write isolation, role separation, secret rotation/revocation, audit completeness, outage behavior, and no-bulk-export.
6. Integrate the selected provider behind CredentialProvider using non-production/fake credentials first.
7. Plan migration of the existing owner/admin credential from current GitHub environment secrets only after provider integration and access policy are reviewed.
8. Create teacher/student accounts only after separate live-readiness review and authorization gates.

Acceptance criteria:
- One provider-neutral interface supports all three execution surfaces.
- Each surface authenticates independently.
- Official QA credentials are never inherited by a user-owned repository or local clone.
- A user-owned repository receives no access merely by cloning the repository.
- The owner/admin account is restricted to the approved provisioning/admin workflow.
- Teacher and student suites can retrieve only their assigned account credentials.
- The system supports at least two teacher and 300 student account references without creating hundreds of GitHub secrets.
- Account provisioning stores a credential before enabling reuse and handles partial failures without blind retries or automatic deletion.
- The registry contains references and metadata only; secret values remain in the vault.
- Missing identity, policy, registry, vault, or audit service blocks access.
- No secrets appear in repository files, workflow artifacts, logs, screenshots, traces, or reports.
- All architecture and policy tests run offline with fictional identities and accounts.
- No live access is enabled by completing this design.

## 12. Explicit non-goals

This design does not:
- select or provision a vault product;
- migrate the existing GitHub environment secrets;
- create, change, or delete Evalytics accounts;
- grant access to official credentials to user-owned repositories or local machines;
- authorize user-owned/local live execution;
- alter the Evalytics application repository;
- implement an owner portal, dispatch broker, quota ledger, or global lock.
