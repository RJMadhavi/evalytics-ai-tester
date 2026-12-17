# GitHub Actions secrets: storage, access, and lifecycle

- **Status:** Approved target design; not implemented or provisioned
- **Date:** 2026-12-17
- **Related:** ADR-0007, ADR-0008, `OWNER-EXECUTION-ARCHITECTURE.md`, `TENANT-REGISTRY-DESIGN.md`, `USAGE-LEDGER-DESIGN.md`
- **Owner requirement:** Use GitHub Actions secrets for execution credentials.

## 1. Decision

Use **GitHub Actions environment secrets** for tenant-specific runtime credentials, as requested by the application owner. Do not substitute an external secrets manager as the primary design without the owner's agreement.

The target location is the dedicated execution repository (preferred separation in the owner-operated architecture), in a protected environment dedicated to the authorized tenant, for example `evalytics-madhavis-academy`. The QA source repository remains the reviewed source of test code and documentation; it should not hold live tenant credentials. If the separate execution repository has not yet been created and secured, do not provision production credentials in the QA source repository as a shortcut.

Environment secrets are preferred over broad repository secrets because they are exposed only to jobs that reference that environment, and environment protection rules can gate access. The workflow must reference the exact approved environment; arbitrary environment names are forbidden. See the GitHub documentation on [environment secrets](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments) and [secrets](https://docs.github.com/en/actions/concepts/security/secrets).

## 2. What belongs where

| Information | Storage | Notes |
|---|---|---|
| Tenant ID, canonical origin, active/suspended state | Tenant registry | Non-secret metadata only; exact approved host is enforced independently by runner allow-list. |
| Authorization evidence reference, scope, dates, limits, version | Authorization registry | Never store owner email contents or private evidence in workflow inputs. |
| Test account email / username | Protected tenant profile or approved non-secret configuration | Only designated synthetic QA account identifiers; do not confuse identifiers with passwords. |
| Passwords, API tokens, SMTP credentials, other runtime credentials | GitHub Actions environment secrets | Secret values are injected only into the approved job and never returned to the owner portal. |
| Secret name/version, purpose, tenant binding, status, change ticket/PR, timestamps | Credential metadata registry / audit log | Metadata only. Never store the secret value or a recoverable copy. |
| Active credential version selection | Reviewed workflow configuration / protected control-plane metadata | Must resolve only to an allow-listed secret name for the selected tenant and credential purpose. No owner-supplied secret name. |
| GitHub App private key / broker credential | Dedicated broker's protected secret storage, separate from tenant runtime secrets | Never expose it to the runner or owner. Prefer short-lived installation tokens after app authentication. |

The tenant registry must not contain passwords or token values. The credential metadata registry may identify a secret by its GitHub environment and secret name, but must not contain the value.

## 3. Environment and access boundary

1. Create one GitHub Actions environment per approved tenant (or a stricter equivalent boundary), initially only for Madhavi's Academy.
2. Configure deployment branch restrictions to the fixed protected execution ref. Do not allow pull-request refs or arbitrary branches to receive live secrets.
3. Configure required reviewers/protection rules where supported by the repository plan and environment configuration. A job must not receive environment secrets until protection rules pass.
4. Only the QA repository/ execution-repository administrator or explicitly delegated QA secret custodian may create, rotate, or delete secrets. The owner can request an operational run but receives no GitHub repository access, secret-management permission, or secret value.
5. Only the fixed reviewed workflow may reference the environment. Do not accept an environment name, secret name, secret value, branch, workflow path, or command from the owner.
6. Keep workflow token permissions minimal. Do not grant the runner `secrets: write` or repository administration. The runner receives only the secret values explicitly mapped into the approved process.
7. Do not expose secrets in command-line arguments, URLs, test parameters, screenshots, traces, artifacts, exception messages, or logs. Pass them through process environment variables or supported secret inputs and redact any derived sensitive values.

GitHub notes that environment secrets are available only to jobs referencing that environment, and only after required environment protection rules pass. Environment secrets are not a substitute for runner isolation; the design uses GitHub-hosted runners and no self-hosted runner.

## 4. Secret naming and immutable versioning

Treat every credential value as an immutable version. Never rotate a credential by overwriting the currently active secret name.

Example names (illustrative only; no secrets have been created):

- `EVA_MADHAVIS_ACADEMY_LOGIN_PASSWORD_V001`
- `EVA_MADHAVIS_ACADEMY_LOGIN_PASSWORD_V002`
- `EVA_MADHAVIS_ACADEMY_API_TOKEN_V001`

A new credential value gets a new versioned secret name. The active-version pointer is changed only through a reviewed and audited configuration change. The workflow's mapping must be a closed allow-list; it must not interpolate arbitrary user-controlled secret names. The implementation must prove the selection mechanism works in offline tests before any live credential is provisioned.

This avoids replacing the prior value during routine rotation and preserves a rollback option. GitHub secret values cannot be retrieved in plaintext after they have been stored. Updating a secret with the same name replaces its value; deletion removes that named secret. Therefore, versioning is the rollback mechanism, not an assumption that GitHub can reveal an older value.

## 5. Lifecycle procedures

### Create

1. Confirm the tenant is active and the exact credential purpose is authorized.
2. Confirm the execution environment and fixed workflow boundary are in place.
3. Generate or receive the credential through an approved private channel; never place it in a PR, issue, chat transcript, source file, or workflow input.
4. Create a new versioned GitHub environment secret.
5. Record metadata only: tenant ID, environment, secret name, credential purpose, version, creator, timestamp, authorization reference, and status.
6. Add the new version to the reviewed allow-list/configuration; do not activate it until the change is reviewed.
7. Verify configuration without printing or retrieving the secret value. Any functional credential verification must remain subject to the current authorization and live-execution gates.

### Update / rotate

1. Treat rotation as **create-new-version then switch**, not overwrite.
2. Create `V002` while `V001` remains unchanged.
3. Review and approve the active-version mapping change through the QA PR process.
4. Confirm the runner can resolve the new version using an offline fixture. Do not contact Evalytics merely to test secret plumbing.
5. Activate the new mapping only after all applicable operational gates and separate run authorization are satisfied.
6. Retain the previous version for a defined, documented rollback window. The retention period must be agreed before implementation; do not invent one.
7. If rollback is required, switch the mapping back to the prior version through the same controlled process and audit it.

If an immediate compromise is suspected, disable the affected account/token at its issuer and stop runs; do not rely only on changing the selected version. Record the incident and revoke affected secret versions.

### Delete / revoke

1. Confirm the credential is no longer referenced by any active workflow, pending run, or rollback plan.
2. Revoke or rotate it at the credential issuer where applicable. Deleting a GitHub secret does not invalidate a password/token already issued by the target service.
3. Delete the specific versioned GitHub environment secret.
4. Mark its metadata record `revoked` or `retired`; preserve the audit event and references. Never delete historical audit metadata to hide the change.
5. Verify the workflow fails closed if it attempts to resolve a retired/missing version. Do not silently fall back to another tenant or credential.
6. Retain no plaintext backup in GitHub, the registry, CI artifacts, logs, or the QA repository.

### Emergency response

- Owner may activate the central execution kill switch and request immediate cancellation.
- The owner cannot reset the kill switch or change secrets directly.
- QA administrator/secret custodian investigates, revokes compromised credentials, records the incident, and confirms all active jobs are stopped.
- Only a QA administrator may reset the latched kill switch after review and explicit clearance.
- Secret rotation does not replace the central kill switch, and the kill switch does not revoke a compromised credential.

## 6. Audit requirements

Record create, activate, rotate, rollback, revoke, and delete events with actor, timestamp (UTC), tenant ID, credential purpose, secret name/version, environment, reason, related PR/change reference, and outcome. Never record secret values, hashes of low-entropy passwords, or screenshots containing secret values.

GitHub's secret APIs and UI do not provide a read-back path for the stored plaintext. Audit records prove which named version was configured and when; they do not prove the secret's value. Access reviews should verify who can administer the execution repository and environment.

## 7. Required implementation checks (offline first)

- A job without the exact tenant environment cannot access tenant environment secrets.
- An unapproved ref cannot reach the live environment.
- Owner-supplied tenant, environment, secret name, URL, branch, workflow, or command values are rejected.
- Missing, retired, or unknown secret version blocks before target traffic.
- The selected secret is passed only to the intended process and never appears in logs, artifacts, traces, screenshots, or reports.
- Rotation creates a new name and leaves the old value untouched until explicit retirement.
- Rollback changes only the active version mapping.
- Delete/revoke leaves an immutable audit record and causes missing/retired versions to fail closed.
- Workflow and broker identities cannot read back or disclose stored secret values to the owner.
- These checks run offline and do not contact Evalytics.

## 8. Current status

This is a design decision, not a claim that GitHub environments or secrets have been created. No live tenant secret has been provisioned by this PR. The separate execution repository, environment protection configuration, secret custodian process, version selector, audit store, and offline lifecycle tests remain implementation work. Live execution remains blocked by the existing authorization/runtime readiness gates.

## References

- [GitHub Actions secrets](https://docs.github.com/en/actions/concepts/security/secrets)
- [Using secrets in GitHub Actions](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)
- [Contexts reference: secrets context and index syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts)
- [Deployments and environments](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)
