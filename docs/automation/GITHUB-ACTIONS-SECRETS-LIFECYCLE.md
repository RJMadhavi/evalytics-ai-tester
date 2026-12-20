# Execution credentials: storage, access, and lifecycle

## Architecture update — central credential vault (2026-12-18)

**Current target decision:** ADR-0009 and [the central credential-vault architecture](CREDENTIAL-VAULT-ARCHITECTURE.md) supersede any conflicting older wording below about per-repository GitHub environment secrets or local keychains as the final long-term account-credential store.

- The long-term source for application account credentials is one central, provider-independent vault.
- Official QA GitHub Actions, separately registered user-owned GitHub Actions, and authenticated local execution are supported through independent identities and account-level policies (Option B).
- GitHub OIDC is the preferred workload identity for Actions; local access uses a named human identity with MFA and short-lived authentication. No long-lived shared vault token.
- User-owned repositories do not inherit the official QA identity, namespace, or credentials. A clone/fork alone grants no access.
- The owner/admin account is privileged and restricted to a narrowly reviewed provisioning/admin workflow. Teacher/student suites receive only their assigned account references.
- The current GitHub environment secrets and current environment/keyring/prompt resolver are transitional/bootstrap mechanisms. Do not delete, rotate, migrate, or replace the existing secrets in this design-only change.
- The existing canonical names remain compatibility names for the current pilot; the larger account pool uses account-specific vault references rather than hundreds of GitHub secrets.
- No vault provider has been selected. Provider selection, implementation, migration, and live access remain separate gated work.

This update is architecture support, not authorization. The current owner approval does not explicitly confirm live execution from user-owned repositories or local machines. Those policies remain disabled until written confirmation and the shared execution controls are complete.


- **Status:** Approved design direction; implementation and live execution remain gated
- **Date:** 2026-12-17
- **Related:** ADR-0007, ADR-0008, `OWNER-EXECUTION-ARCHITECTURE.md`, `TENANT-REGISTRY-DESIGN.md`, `USAGE-LEDGER-DESIGN.md`, [CI validation and cost-control policy](CI-COST-CONTROL-POLICY.md)
- **Owner requirement:** Use GitHub Actions encrypted secrets for GitHub-hosted execution credentials.

## 1. Decision

The automation framework uses one repository-independent credential contract. The executing repository or local computer supplies the values; the framework does not depend on a particular repository name.

Canonical names:

- `EVALYTICS_BASE_URL`
- `EVALYTICS_USERNAME`
- `EVALYTICS_PASSWORD`

Additional credentials, when separately approved and implemented, must use the `EVALYTICS_` prefix and be documented by purpose. Do not rename the three existing environment secrets without a separate migration decision.

For GitHub Actions, store tenant credentials as **environment secrets** in the repository that runs the workflow:

- Official QA execution uses the official QA repository's protected environment secrets.
- A user-owned clone/fork uses secrets configured by that repository's owner in that repository's own protected environment.
- A user-owned repository never receives or inherits the official QA repository's secret values.
- The same secret names are used in every repository so the framework remains plug-and-play.

A separate execution repository is not a mandatory prerequisite for this model. It may still be considered later if the broker threat model requires a separate boundary.

For local execution, use the operating system credential store (through a supported keyring provider), process environment variables, or a hidden interactive prompt. Keyring entries use the tenant-scoped service namespace `evalytics-qa:<tenant-id>`; for the current pilot, the service is `evalytics-qa:madhavis-academy`. Do not persist credentials in the repository.

## 2. Credential and configuration separation

| Information | Storage/source | Rules |
|---|---|---|
| Tenant ID | CLI/workflow selector or approved non-secret configuration | Must resolve to an active registry record; never grants authorization by itself. |
| Canonical tenant origin | Authorization-backed tenant registry / fixed tenant profile | Must be exact-host allow-listed. A user-supplied URL is not trusted merely because it is supplied as a secret. |
| `EVALYTICS_BASE_URL` | Executing repository's protected environment secret or local credential/configuration provider | Compare with the registry's canonical origin; reject mismatches. |
| `EVALYTICS_USERNAME` | Executing repository's protected environment secret or local credential store/prompt | Use only for the selected, authorized tenant. |
| `EVALYTICS_PASSWORD` | Executing repository's protected environment secret or local credential store/prompt | Never print, persist in repository files, or include in reports. |
| Authorization evidence, scope, dates, limits, version | Private authorization record and non-secret registry metadata | Never put private evidence or contact details in workflow inputs. |
| Credential source/type and non-secret audit reference | Run metadata / security audit stream | Do not record credential values or password hashes. |

The current pilot remains fixed to Madhavi's Academy. Tenant selection for additional academies is not available until each tenant has separate written authorization and is registered by a QA administrator under ADR-0007.

## 3. GitHub Actions setup

Each repository that is intended to run GitHub-hosted tests configures its own protected GitHub Actions environment and adds the canonical secrets there.

Example workflow mapping:

```yaml
jobs:
  offline-or-approved-run:
    runs-on: ubuntu-latest
    environment: evalytics
    env:
      EVALYTICS_BASE_URL: ${{ secrets.EVALYTICS_BASE_URL }}
      EVALYTICS_USERNAME: ${{ secrets.EVALYTICS_USERNAME }}
      EVALYTICS_PASSWORD: ${{ secrets.EVALYTICS_PASSWORD }}
    steps:
      - uses: actions/checkout@v4
      - name: Run the selected QA command
        run: python -m pytest
```

This is an illustrative mapping only. It does not enable live execution. The actual workflow must use a protected reviewed ref, least-privilege token permissions, exact tenant/suite allow-lists, and all applicable execution gates.

Requirements:

1. Use environment secrets rather than broad repository secrets where possible.
2. Configure the environment with the intended protection rules and deployment-branch restrictions.
3. Map only the required secret values into the job/process environment.
4. Do not expose secrets to pull-request code from forks or other untrusted workflow contexts.
5. Never accept secret names, secret values, environment names, branch names, workflow paths, URLs, or commands as free-form owner/user inputs.
6. A user-owned repository's owner is responsible for protecting that repository's own secrets. The official QA repository's permissions and secrets remain independent.
7. Do not assume that a user-owned repository run is an officially governed QA run. It must use a reviewed release and the central policy controls to be reported as governed.

## 4. Local execution

The local provider uses the same canonical names as GitHub Actions.

Supported source order for the local implementation:

1. Explicit process environment values, for controlled non-interactive execution.
2. The user's OS credential store/keyring (macOS Keychain, Windows Credential Manager, or Linux Secret Service, where a supported backend is available).
3. A hidden interactive prompt when a terminal is available and no value was found.

The implementation must fail closed if the required value is missing or empty. A missing value in a non-interactive run must not trigger an indefinite prompt or silently use a different tenant's value.

Never store credential values in:

- committed files, tenant TOML/JSON/YAML, or test data;
- plaintext `.env` files in the repository;
- command-line arguments or shell history;
- URLs, screenshots, traces, browser recordings, artifacts, logs, exception text, or reports.

A local credential provider retrieves values only. It does not create accounts, change passwords, authorize a tenant, or grant permission to test.

## 5. Access and trust boundaries

- Only QA maintainers administer the official QA repository and its official environment secrets.
- A user-owned clone/fork is a separate repository. Its owner configures and protects its own secrets.
- The owner-facing portal does not receive or display tenant passwords and does not manage user-owned repository secrets.
- The tenant registry and usage ledger contain metadata only, never secret values.
- The runner resolves a tenant ID through the authorization-backed registry. The exact target host is validated independently of the credential source.
- A modified user-owned copy is not a QA-reviewed release. Officially governed execution must use an approved immutable release/ref and the shared policy controls.
- A user-controlled local or forked runner can be modified to bypass client-side checks. Do not claim that local code alone can prevent a determined user from bypassing the framework. Any stronger enforcement must be designed at the central execution/network boundary.

## 6. Rotation, revocation, and audit

The canonical environment-variable names remain stable so the same workflow and framework work across repositories. Credential rotation changes the stored value behind the stable name; it does not require a code change or a new variable name.

For each rotation, the authorized credential custodian must:

1. Confirm the tenant remains active and the credential purpose is authorized.
2. Rotate or replace the credential at its issuer using the issuer's supported process.
3. Update the value in each approved execution repository/environment that is intended to use it. User-owned repositories are managed by their owners; the QA custodian must not assume access to them.
4. Update the local OS credential store for any approved local operator who needs the credential.
5. Record non-secret metadata: tenant ID, credential purpose, stable secret name, repository/environment or local source type, actor, timestamp, reason, authorization reference, and outcome.
6. Verify configuration without printing or retrieving the stored plaintext.
7. Revoke compromised credentials at their issuer and stop affected runs. Deleting a GitHub secret alone does not invalidate a credential already issued by the target service.

GitHub does not provide plaintext read-back of stored secrets. If a prior credential must be restored, obtain a valid replacement from the issuer and update the stable secret name through the approved process. Do not assume GitHub retains a readable prior value.

Never store secret values, low-entropy password hashes, or recoverable credential copies in the registry, usage ledger, audit log, issue, pull request, chat, or report.

## 7. Required implementation checks (offline first)

- The same canonical names are resolved in the official QA repository and a test user-owned repository.
- A workflow receives only the secrets explicitly mapped from its own repository/environment.
- A missing or empty environment value fails closed.
- Local environment, keyring, and prompt providers return the requested value without logging it.
- A non-interactive local run fails clearly when a value is missing.
- A keyring backend failure does not cause a fallback to another tenant's credential.
- An unapproved tenant ID, mismatched base URL, expired authorization, or disallowed suite blocks before application traffic.
- A user-supplied secret/environment name cannot select arbitrary credentials.
- No credential value appears in logs, screenshots, traces, artifacts, exception messages, or reports.
- No live Evalytics request is made by these checks.

## 8. Live-execution gate

The current owner authorization is limited to Madhavi's Academy and its stated scope/limits. It records GitHub Actions access but does not yet explicitly confirm user-owned-repository or local-machine execution. Do not enable those live execution contexts until the owner confirms them in writing and the shared authorization, quota, concurrency, and stop controls are implemented and reviewed.

No additional tenant is authorized by this document. Each additional tenant requires its own written authorization and QA-admin registry activation under ADR-0007.


## 9. CI and secret isolation

Routine pull-request CI is offline-only and must not receive the canonical tenant secrets. Offline validation does not need `EVALYTICS_BASE_URL`, `EVALYTICS_USERNAME`, or `EVALYTICS_PASSWORD`. Keep secret mapping out of general PR validation workflows.

If a separately authorized live workflow is implemented, inject credentials only into the narrowest execution step that needs them, not at workflow or job scope where unrelated actions and checkout steps can inherit them. The workflow must also pass the authorization-backed tenant, quota, concurrency, and stop gates before application traffic.

See [CI validation and cost-control policy](CI-COST-CONTROL-POLICY.md) for the recommended PR checks, trigger policy, and billing distinctions between the public QA repository and private user-owned clones.
