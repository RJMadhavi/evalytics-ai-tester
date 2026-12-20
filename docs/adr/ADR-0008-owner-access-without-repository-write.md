# ADR-0008: Repository-independent execution without QA repository write access

- **Status:** Accepted
- **Decision date:** 2026-12-17
- **Decision update:** 2026-12-17
- **Decider:** Madhavi Joshi (QA project owner)
- **Related:** ADR-0007; `docs/governance/AUTHORIZATION.md`; `docs/automation/OWNER-OPERATED-EXECUTION.md`; `docs/automation/OWNER-EXECUTION-ARCHITECTURE.md`; `docs/automation/GITHUB-ACTIONS-SECRETS-LIFECYCLE.md`; `docs/automation/USAGE-LEDGER-DESIGN.md`; `docs/automation/CI-COST-CONTROL-POLICY.md`
- **Scope:** QA repository access, credential sourcing, and local/GitHub-hosted execution. This ADR does not authorize a new tenant or enable live execution.

## Related authorization intake artifacts

- [Owner authorization request email template](../governance/templates/OWNER-AUTHORIZATION-REQUEST-EMAIL.md)
- [Owner authorization response email template](../governance/templates/OWNER-AUTHORIZATION-RESPONSE-EMAIL.md)
- [Authorization evidence ingestion and versioning design](../governance/AUTHORIZATION-INGESTION-DESIGN.md)
- [Current authorization and scope record](../governance/AUTHORIZATION.md)

These artifacts define how written permission is requested, received, verified, versioned and activated. They do not alter the execution-context approvals or enable live execution by themselves.

## Context

The QA framework must remain maintainable by QA while being usable by authorized people who do not have write access to the official QA repository. A user may want to run the same framework through GitHub Actions in their own repository or from a local computer.

The framework must not depend on a particular GitHub repository name. It should consume a stable runtime configuration/credential contract supplied by the environment that executes it. The same Python, pytest, Playwright, Page Object Model, and pytest-bdd code should be reusable in the official repository, a user's clone/fork, and a local checkout.

The official repository is `RJMadhavi/evalytics-ai-tester`. Its main branch and protected QA-owned files must remain under QA control. A user's fork or separate clone is an independent repository; changes there do not modify the official repository, but they also do not automatically remain QA-reviewed.

The current owner authorization is recorded in `docs/governance/AUTHORIZATION.md`. It covers only Madhavi's Academy and its stated limits. The record explicitly permits GitHub Actions access, but does not yet explicitly confirm user-owned-repository or local-machine execution. Those execution contexts must not be enabled against the live tenant until the owner confirms them in writing and the required technical controls are ready. Other tenants require separate written authorization and QA-admin registration under ADR-0007.

## Decision

### 1. Official repository integrity and access

1. The official QA repository remains the source of truth for QA test cases, framework code, workflows, authorization records, and governance documentation.
2. Only authorized QA maintainers may modify or merge changes into the official repository's protected main branch and protected QA-owned files.
3. Non-QA users may read, clone, or fork the repository. Cloning/forking does not grant write access to the upstream repository.
4. A user's fork or separate clone is independently controlled by that user. Changes in that copy do not change the official repository.
5. A modified fork/clone must not be described as an official QA-reviewed release. Officially governed runs must use a reviewed, immutable QA release/ref and the approved execution controls.

### 2. Repository-independent secret contract

1. The framework uses the same canonical environment-variable names regardless of which repository or computer runs it:
   - `EVALYTICS_BASE_URL`
   - `EVALYTICS_USERNAME`
   - `EVALYTICS_PASSWORD`
2. GitHub Actions workflows map the executing repository's GitHub Actions **environment secrets** to these environment variables. The framework reads the injected variables; it does not call the GitHub Secrets API and does not depend on the repository name.
3. The official QA repository retains its own protected environment secrets. A user-owned repository must configure its own environment secrets with the same names. It receives no access to secrets stored in the official QA repository.
4. Use GitHub Actions environment secrets, not broad repository secrets, for tenant runtime credentials where the workflow can use a protected environment. The workflow/environment selection must be controlled by reviewed configuration and the authorization-backed tenant registry, not arbitrary user-supplied secret or environment names.
5. The tenant ID is a non-secret selector. It must resolve to an active tenant registry record under ADR-0007. The canonical target URL must be checked against that record and the runner allow-list; a user-supplied URL or credential does not grant permission to test a host.
6. Secret values must never be committed, placed in workflow inputs, command-line arguments, URLs, screenshots, traces, artifacts, exception messages, or logs.

### 3. Local execution and credential providers

1. The same framework may be run locally from a clone or checkout.
2. Local credential resolution uses the same canonical names. Supported sources are:
   - the process environment, for controlled non-interactive use;
   - the operating system credential store (macOS Keychain, Windows Credential Manager, or Linux Secret Service/keyring);
   - a hidden interactive prompt as a non-persistent fallback.
3. Local credentials must not be stored in repository files, committed `.env` files, plaintext configuration, shell history, command-line arguments, or test reports.
4. The framework must fail closed when a required credential is missing. It must not silently substitute another tenant's credentials.
5. OS-keyring integration is an implementation capability and must be tested on supported operating systems before it is described as production-ready. Keyring entries use the tenant-scoped service namespace `evalytics-qa:<tenant-id>` so credentials for different tenants cannot collide.

### 4. Execution contexts

| Context | Source code | Credential source | Governance boundary |
|---|---|---|---|
| Official QA GitHub Actions | Protected QA repository/ref | Official repository's protected environment secrets | QA-reviewed release and central authorization/safety controls |
| User-owned GitHub Actions | User's clone/fork | That repository's own environment secrets, using the same names | Independent copy; live use requires explicit owner approval for this execution context and required central controls |
| QA local execution | Reviewed QA release | OS credential store, environment, or secure prompt | Reviewed release and required central authorization/safety controls |
| User local execution | User's clone/fork | User's OS credential store, environment, or secure prompt | Independent copy; live use requires explicit owner approval for this execution context and required central controls |

The framework is repository-independent; the authorization and trust model is not. A user-owned repository or local clone can be modified by its owner. Such a modified copy cannot be treated as QA-controlled merely because it originated from this repository.

### 5. Authorization, tenant selection, and shared controls

1. Credentials are authentication material, not authorization. Supplying a tenant ID, URL, username, or password does not make a tenant eligible for testing.
2. Only tenant IDs present in the authorization-backed registry may be selected for governed execution. Only a QA administrator may register, activate, suspend, or retire a tenant after independently verifying that tenant's written authorization, as defined by ADR-0007.
3. The current approved tenant remains Madhavi's Academy only. No additional tenant is authorized by this ADR.
4. Before live execution from a user-owned repository or local machine is enabled, obtain written owner confirmation that the relevant execution context is permitted. The current authorization's GitHub Actions approval must not be assumed to cover arbitrary user-owned repositories or local execution.
5. All officially governed execution entry points must use the same central authorization/policy service, durable usage ledger, atomic quota reservations, global concurrency-one lock, emergency stop, and audit trail. Local counters or workflow-local counters are not authoritative.
6. If the central authorization/ledger/lock/stop service is unavailable or cannot make a reliable decision, governed live execution fails closed before application traffic.
7. A user-controlled copy can be modified to bypass local checks. Therefore, a clone/fork is not a technical security boundary. Official QA reporting must distinguish governed runs on reviewed releases from independent/unverified runs. Any additional enforcement needed to prevent direct traffic outside the governed runner must be designed separately; this ADR does not claim that client-side checks can prevent a determined user from bypassing them.

### 6. Owner-operated portal and dispatch

1. The owner-facing portal/control plane remains a separate, optional operational interface for requesting, scheduling, monitoring, and cancelling approved runs without QA repository write permission.
2. The owner does not receive QA repository write access, workflow-edit permission, direct Actions dispatch permission, or access to official QA secrets.
3. A broker may dispatch only a fixed reviewed workflow/ref with allow-listed tenant and suite identifiers. It must not accept arbitrary URLs, branches, scripts, shell commands, workflow paths, secret names, or secret values.
4. The portal/broker is not an authorization-granting authority. Tenant and suite eligibility is determined by the authorization-backed registry and runtime policy controls.
5. The exact GitHub App/broker permission set, portal identity provider, hosting, database, and queue remain subject to separate threat modelling and implementation review.

## 7. Authorization expiry, renewal, and retained QA assets

1. Tenant authorization is time-bounded. The authorization `valid_until` value is authoritative; once the validity period ends, governed live execution is blocked even if a scheduled job, cached UI state, credential, or background lifecycle update still exists.
2. At expiry, the tenant becomes non-runnable. New individual-case, feature-suite, and full-regression requests are blocked; pending schedules are paused or marked blocked; running work must not be newly dispatched. The execution service must recheck expiry at request acceptance, dispatch, and immediately before the first application request.
3. Expiry does not delete or invalidate QA assets. Test cases, automation code, framework releases, reports, evidence references, defect traceability, and historical authorization records are retained under the repository's retention and privacy rules. Offline checks that do not contact the tenant may continue.
4. Renewal requires new written owner approval. A QA administrator verifies the authorizing party, exact tenant/environment, effective dates, approved and declined activities, operating limits, emergency arrangements, and any scope changes. The original approval record is immutable; renewal creates a new authorization version/evidence reference and audit event.
5. The same tenant registry identity may be retained for a renewal only after QA-admin verification. The authorization version, validity dates, permitted capabilities, suite mappings, limits, and evidence reference must be updated as a reviewed new version. Any tenant or environment change requires separate registration and authorization.
6. Credentials, a request from the owner, a portal toggle, or an expired record's old suite mapping cannot renew authorization or reactivate a tenant. Only the QA administrator may activate the new verified authorization version after the required controls are implemented and checked.
7. Renewal does not automatically resume old schedules. The owner must review and resubmit or explicitly confirm pending requests; each request is revalidated against the renewed scope and current controls.
8. The portal may accept a renewal request at any time, but a live run may start only inside the renewed authorization's permitted operating window and after all blackout, quota, concurrency, stop, and other preflight checks pass.
9. If renewal is not obtained, live execution remains blocked. The owner may still review the inventory and historical reports and run offline-only validation. No automatic grace period or implicit extension is permitted.

## 8. Owner test selection levels and inventory eligibility

1. The owner-facing control plane is intended to support three request granularities: an individual test case, a reviewed feature/suite, and the full eligible regression set.
2. The owner may view the broader test inventory, but visibility does not mean every candidate test is automated, approved, or runnable. Each case must expose a truthful eligibility state, such as automated and eligible, manual-only, not yet automated, blocked by authorization, blocked by dependency/data, or retired.
3. An individual case is runnable only when it has reviewed automation, belongs to an approved suite, is mapped to the selected tenant's current authorization, and passes all runtime preflight controls. Manual-only cases may be documented and reported but cannot be dispatched as automated tests.
4. Feature suites and full regression include only cases eligible under the current tenant authorization and reviewed suite definitions. The system must show excluded cases and safe reasons rather than silently implying full coverage.
5. The owner may select and request execution but may not edit test definitions, change expected results, alter suite membership, or override eligibility and authorization controls.

## Rationale

- **One framework:** test code does not change based on repository name or execution location.
- **Plug-and-play GitHub secrets:** each executing repository supplies the same environment variable names from its own protected GitHub environment.
- **No upstream write access:** users can experiment in their own copy without changing the official QA repository.
- **Local usability:** the same secret contract works with OS credential stores or secure prompts.
- **Separate authentication and authorization:** credentials do not grant permission to test an arbitrary tenant.
- **Honest trust boundary:** user-owned copies are not represented as QA-reviewed after modification.
- **Consistent limits:** governed runs share one ledger, concurrency lock, and stop mechanism across execution contexts.

## Alternatives considered

| Alternative | Decision | Reason |
|---|---|---|
| Give non-QA users write access to the official QA repository | Rejected | They do not need to modify the official source of truth to execute tests. |
| Require a separate execution repository for every user | Rejected as a mandatory requirement | It adds repository administration and breaks the repository-independent plug-and-play model. A separate execution repository may still be evaluated for a specific broker/security boundary. |
| Hard-code repository-specific secret names or repository identity into the framework | Rejected | It prevents reuse in a clone or local checkout. |
| Store local credentials in committed configuration or plaintext files | Rejected | It creates avoidable credential exposure. |
| Let any user-supplied tenant URL run immediately | Rejected | A URL and credentials are not proof of authorization. |
| Treat a fork as automatically QA-approved | Rejected | A fork owner can change workflows, dependencies, guards, and test code. |
| Shared framework with per-repository secrets and local credential providers | **Selected** | Supports multiple execution contexts while preserving the official repository boundary and a common configuration contract. |

## Consequences and implementation requirements

- Protect the official main branch and QA-owned paths with repository permissions, branch protection/rulesets, required reviews, and CODEOWNERS as available.
- Keep the canonical secret names stable across the official repository and user-owned repositories.
- Provide a GitHub Actions example that maps the executing repository's environment secrets to the canonical environment variables.
- Implement environment, OS-keyring, and secure-prompt providers behind one secret-provider interface.
- Validate tenant ID, canonical origin, authorization, scope, time window, exam blackout, quotas, concurrency, and stop conditions independently of secret retrieval.
- Keep the current fixed-tenant pilot fixed until a separately authorized tenant registry extension is implemented and reviewed.
- Add audit metadata identifying execution source (official GitHub, user-owned GitHub, QA local, or user local), repository/ref or release identity, tenant ID, authorization version, and credential-source type. Never record credential values.
- Do not enable live execution from user-owned repositories or local machines until owner confirmation and the required shared controls have been verified.
- Preserve the existing owner portal/broker architecture as a future control-plane capability; it is not implemented by this ADR.
- No application repository changes are permitted.

## Security acceptance criteria

- A non-QA user cannot push to or merge into the official QA repository's protected main branch.
- A user can clone/fork the repository without receiving official repository secrets.
- A GitHub Actions run reads only secrets configured in the repository/environment that executes it.
- The same canonical secret names work in the official repository and a user-owned repository.
- Local execution can retrieve credentials without writing plaintext values into repository files or logs.
- Missing credentials, unknown tenant IDs, mismatched URLs, expired/revoked authorization, unapproved scopes, exceeded quotas, concurrency conflicts, and active stop conditions fail closed.
- User-controlled code is never labelled as an official QA-reviewed release.
- All governed execution contexts share the same durable quota ledger, global concurrency lock, and emergency stop.
- Offline tests demonstrate secret-source selection and failure behavior without contacting Evalytics.
- No live execution capability is enabled merely by accepting this ADR.

## CI validation and cost control

1. Routine pull-request validation is offline-only. It must not contact Evalytics, authenticate to the tenant, send email, invoke live AI services, or consume owner-authorized application quotas.
2. Offline CI must not receive tenant credentials. The canonical runtime secrets are reserved for a separately authorized execution path.
3. Run the smallest useful checks for the changed files: documentation lint for docs-only changes; relevant offline pytest tests for framework changes; and collection-only validation for BDD scenarios where appropriate.
4. Prefer one standard GitHub-hosted Linux runner with sequential validation steps. Avoid matrices, parallel jobs, unnecessary duplicate triggers, scheduled CI, and artifact/cache storage unless a documented need justifies them.
5. Live Evalytics execution is never an automatic PR or push check. It requires a separate manually gated workflow and the central authorization, quota, concurrency, and emergency-stop controls.
6. The official QA repository is public. Under GitHub's current policy, standard GitHub-hosted runners in public repositories are free; larger runners and storage have separate billing rules. A user's private clone may draw from that repository owner's included compute allowance and may incur charges after it is exhausted. Usage is charged to the repository owner. Local execution does not consume GitHub Actions runner minutes.
7. The detailed trigger, path-selection, validation, and billing guidance is maintained in [the CI validation and cost-control policy](../automation/CI-COST-CONTROL-POLICY.md). Recheck GitHub's current billing documentation before enabling Actions in a private user-owned repository.

## Revisit when

- The owner confirms or declines user-owned GitHub Actions and local live execution.
- The central policy service, ledger, lock, and emergency stop are implemented and tested.
- A second tenant is proposed and separately authorized.
- OS-keyring integration is validated on macOS, Windows, and Linux.
- A threat model determines whether a reusable workflow, separate execution repository, broker, or network boundary is needed.
- GitHub Actions environment or reusable-workflow behavior changes.

## Decision update — central credential vault (2026-12-18)

ADR-0009 records the accepted central credential-vault architecture and supersedes only the long-term credential-storage/source details in this ADR where they describe each repository's GitHub environment secrets and local keyring as the final store. The repository-independent framework, Option B execution surfaces, independent repository identities, no-inheritance rule, and live-authorization restrictions in this ADR remain in force.

The long-term credential source is a central provider-independent vault. Official QA GitHub Actions, separately registered user-owned GitHub Actions, and authenticated local execution must each authenticate independently. The owner/admin application account is restricted to a reviewed provisioning/admin workflow; teacher/student suites retrieve only their assigned account credentials. User-owned repositories and local clones do not inherit official QA credentials.

The current official GitHub environment secrets and the current environment/keyring/prompt resolver remain unchanged as transitional/bootstrap mechanisms. No secrets are migrated, deleted, or rotated by this decision. No vault provider has been selected, no vault has been provisioned, and no new account has been created. See [ADR-0009](ADR-0009-central-credential-vault-and-access-control.md) and [the credential-vault architecture](../automation/CREDENTIAL-VAULT-ARCHITECTURE.md).