# ADR-0008: Owner execution access without QA repository write permission

- **Status:** Accepted
- **Date:** 2026-12-17
- **Decider:** Madhavi Joshi (QA project owner)
- **Related:** ADR-0007; `docs/automation/OWNER-OPERATED-EXECUTION.md`; `docs/automation/OWNER-EXECUTION-ARCHITECTURE.md`; `docs/automation/USAGE-LEDGER-DESIGN.md`
- **Scope:** QA repository access model and owner-operated execution architecture.

## Context

The application owner must be able to request, run, schedule, monitor, and cancel approved tests. The owner must not receive permission to modify the QA repository's test code, test cases, workflow definitions, or repository settings merely to operate the test service.

Giving the owner repository write access or direct Actions write access would couple operational use to source-control privileges. It would also make it harder to prove that the owner can only request a pre-reviewed suite with fixed parameters.

The current GitHub Actions workflow is offline CI. This ADR does not convert it into a live execution workflow and does not authorize live testing.

## Decision

1. Provide a separate owner-facing portal/control plane. The owner authenticates to that service, not to the QA repository's write interface.
2. The owner has no QA repository write permission, no workflow-edit permission, no direct GitHub Actions dispatch permission, and no access to repository secrets.
3. The control plane authenticates the owner and authorizes only defined operational actions: request an approved suite, schedule/cancel a request, inspect permitted run status, and view redacted reports.
4. The control plane uses a dedicated machine identity (preferably a GitHub App or equivalent broker identity) to request a specific approved workflow run. That machine identity is not shared with the owner.
5. The integration must use least privilege: repository contents permission read-only; no contents write permission; no administration permission; no pull-request write permission; and only the minimum Actions permission needed for the chosen dispatch/cancellation/reporting API operations. The exact permission set must be verified against current GitHub API requirements before implementation.
6. The control plane may dispatch only a fixed workflow on a protected, approved ref. It accepts only validated tenant registry IDs, suite IDs, and bounded scheduling/request metadata. It must not accept arbitrary URLs, branch names, scripts, shell commands, workflow paths, secret names/values, or executable code from the owner.
7. Workflow definitions and test code remain reviewed QA-repository artifacts. Changes require the existing QA branch/PR review process. The owner portal cannot edit them.
8. Owner scheduling is stored as schedule records in the control plane and shared ledger. A scheduler service revalidates each schedule at execution time and dispatches the fixed workflow. Owner scheduling must not require owner edits to YAML or commits to the QA repository.
9. The shared usage ledger and global concurrency lock are authoritative across owner requests, scheduled dispatches, and QA/admin-initiated runs. A workflow-local counter is not authoritative.
10. The control plane, scheduler, dispatcher, and runner use distinct identities and narrowly scoped credentials. Secrets are never returned to the owner or written to logs.
11. The portal and dispatch service are not permission-granting authorities. A tenant/suite/run is eligible only when the authorization-backed registry and runtime controls approve it under ADR-0007.
12. This ADR does not select the portal hosting provider, identity provider, database, queue, GitHub App deployment model, or final GitHub permission set. These require a threat model and implementation ADR.

## Rationale

- **Separation of duties:** the owner is an execution requester, while QA administrators control authorization registration and QA engineers maintain test code.
- **Least privilege:** owner capabilities are expressed as application-level actions, not repository roles.
- **Code integrity:** the owner cannot change tests, workflows, dependencies, or execution scripts that will run against a production tenant.
- **Constrained dispatch:** a machine identity can invoke a fixed workflow without exposing its credential or granting the owner that identity's GitHub permissions.
- **Auditability:** portal identity, request ID, authorization version, suite version, and workflow run ID can be correlated.
- **Consistent scheduling:** schedules are data records governed by the same authorization, quota, and lock checks as immediate requests.
- **Central quota enforcement:** all execution entry points use the same ledger, preventing manual and scheduled runs from bypassing cumulative limits.

## Alternatives considered

| Alternative | Decision | Reason |
|---|---|---|
| Give owner QA repository write access | Rejected | Unnecessarily permits source changes and risks accidental or intentional modification of tests/workflows. |
| Give owner direct GitHub Actions write access | Rejected | Couples run operation to repository-level workflow privileges and exposes more control than the owner needs. |
| Let owner edit workflow inputs or YAML to schedule tests | Rejected | Makes workflow changes part of routine operation and weakens code review and scheduling governance. |
| Allow owner to trigger arbitrary workflow/ref/command | Rejected | Could become arbitrary code execution or target selection. |
| Separate portal with a constrained service identity and fixed dispatch contract | **Selected** | Gives the owner operational control while keeping repository modification and dispatch credentials outside the owner's hands. |

## Consequences

- A portal/API, identity and role model, schedule service, dispatch broker, durable ledger, global lock, and audit store are required.
- A dedicated machine identity must be provisioned and reviewed; it must not be a shared human account or owner credential.
- The machine identity's actual GitHub permission scope must be validated experimentally in a non-production/offline repository or safe test context before use.
- The workflow must validate every input again. Portal validation alone is insufficient.
- Fixed workflow/ref selection and protected-branch controls are mandatory.
- Cancellation requires a separate control path that remains effective even if the browser or test runner is unresponsive.
- Reports must be redacted and exposed through the portal's read-only reporting API.
- The owner must not be asked to accept a GitHub collaborator invitation for the purpose of running tests.
- No live execution capability is enabled by this ADR.

## Security acceptance criteria

- Owner identity has no write permission to the QA repository.
- Owner identity has no direct permission to dispatch or cancel GitHub workflows.
- Owner cannot modify workflow files, test code, repository secrets, branch protection, or settings.
- The machine identity cannot write repository contents or administer the repository.
- Dispatch is restricted to a fixed reviewed workflow and protected ref; inputs are strict allow-listed IDs.
- Workflow rejects unknown input, unauthorized tenant/suite combinations, stale authorization versions, and any arbitrary URL/command/ref.
- A portal compromise alone cannot bypass authorization, quota, global concurrency, or kill-switch checks.
- Owner can only view reports permitted by role and tenant scope.
- All requests, schedule changes, dispatches, cancellations, and denials are audited.
- Offline tests demonstrate the above without contacting Evalytics.

## Revisit when

- The GitHub App/API permission set is confirmed.
- The portal identity provider and role model are selected.
- The scheduler, ledger, and dispatch broker implementation is proposed.
- GitHub's workflow dispatch or cancellation API behavior changes.

## Addendum — GitHub Actions secret custody

The owner-required credential store is GitHub Actions **environment secrets**, scoped to the dedicated execution repository and its exact approved tenant environment. This supersedes any ambiguous reference in this ADR to a generic "secret manager" as the primary tenant-credential store. An external secret manager is not selected.

The owner has no access to create, read, update, or delete these secrets. A designated QA administrator/secret custodian performs those operations. The QA source repository must not contain live tenant credentials. The owner-facing portal accepts no secret values, secret names, environment names, or credential-management commands.

Credential values are versioned using new secret names for each rotation. Do not overwrite the active name for routine rotation. The active version changes only through reviewed configuration and an auditable process. GitHub does not provide plaintext read-back of stored secret values; same-name updates replace the value and deletion removes that name. See [GitHub Actions secrets lifecycle](../automation/GITHUB-ACTIONS-SECRETS-LIFECYCLE.md).

The preferred execution boundary is a separate execution repository, with the QA source repository read-only to the dispatcher. Until that repository and environment are secured, do not place live credentials in the QA source repository as a temporary shortcut. This remains a target design; no credentials are provisioned by this ADR.
