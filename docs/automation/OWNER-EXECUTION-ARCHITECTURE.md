# Owner-operated execution architecture

- **Status:** Approved target architecture; implementation not yet approved or complete
- **Date:** 2026-12-17
- **Related decisions:** ADR-0007 (tenant registry); ADR-0008 (owner access without repository write permission)
- **Related designs:** `OWNER-OPERATED-EXECUTION.md`, `TENANT-REGISTRY-DESIGN.md`, `USAGE-LEDGER-DESIGN.md`

## 1. Executive summary

The owner needs operational control over approved QA runs, not source-control authority. The owner-facing portal is therefore a separate control plane. The QA repository remains the source of truth for reviewed test code, test cases, workflow definitions, and framework configuration. The owner cannot edit those artifacts and does not receive repository write permission or direct GitHub Actions dispatch permission.

A restricted service identity acts as a broker between the portal and GitHub Actions. It dispatches only a fixed reviewed workflow using validated identifiers. The portal stores schedules and run requests; a scheduler revalidates them at run time. Every immediate or scheduled run must pass through the same authorization-backed tenant registry, suite registry, shared usage ledger, global concurrency lock, time/blackout checks, emergency controls, and audit process.

The shared usage ledger is a central coordination service, not merely a reporting spreadsheet. It prevents cumulative quota bypass when requests originate from the portal, scheduler, or QA operations. It atomically reserves usage and the single-run lock before dispatch; usage is settled from runner-reported events and reconciled conservatively.

This is a target design. The portal, broker, registry, ledger, scheduler, global lock, and owner-facing reporting are not currently implemented or verified. No live execution is enabled by this document.

## 2. Goals and non-goals

### Goals

- Let the owner request an approved test suite immediately or schedule it for an allowed time.
- Let the owner monitor status, request cancellation, and view appropriately redacted reports.
- Prevent owner access from modifying QA code, workflows, repository settings, or secrets.
- Keep test code and workflow definitions under normal QA branch/PR review.
- Enforce tenant-specific written authorization and suite-level permission mapping.
- Share cumulative quota and concurrency state across all execution channels.
- Provide auditable identity, request, authorization, code-version, usage, and outcome traceability.
- Fail closed before application traffic if any required control is unavailable or uncertain.

### Non-goals

- Giving the owner a GitHub collaborator role for test operation.
- Allowing arbitrary URL, branch, workflow, command, script, or code input.
- Allowing the owner to register/activate tenants or expand authorization.
- Allowing the owner to edit tests, workflows, framework configuration, or secrets.
- Enabling currently declined test types or additional tenants.
- Replacing the QA repository, changing the Evalytics application, or modifying the application repository.
- Selecting a vendor or hosting provider in this design.

## 3. Architectural boundaries

### Control plane

The control plane receives owner requests and governs what may run. It contains:
- Owner portal and identity integration.
- Role/permission enforcement.
- Tenant and suite registry read APIs.
- Request and schedule management.
- Authorization/preflight service.
- Shared usage ledger and concurrency lock.
- Dispatch broker and scheduler.
- Audit log and report access API.

### Execution plane

The execution plane performs only the approved work:
- Fixed GitHub Actions workflow from the protected QA repository ref.
- GitHub-hosted runner.
- Reviewed Python/pytest/Playwright/API test code.
- Runner-side guardrails and stop monitors.
- Usage event reporting and redacted evidence upload.

The execution plane cannot grant authorization. The control plane cannot replace test-code review. Both must independently validate the run contract.

## 4. Component architecture diagram

```mermaid
flowchart TB
    Owner[Application Owner]
    Admin[QA Administrator]
    Engineer[QA Engineer]
    subgraph CP[Restricted Control Plane]
      Portal[Owner Portal]
      IAM[Identity and Role Service]
      API[Request API]
      Registry[Tenant and Suite Registries]
      Authz[Authorization and Preflight Engine]
      Scheduler[Schedule Service]
      Ledger[(Shared Usage Ledger)]
      Lock[Global Concurrency Lock]
      Broker[Constrained Dispatch Broker]
      Audit[(Append-only Audit Store)]
      Reports[Redacted Report API]
    end
    subgraph GH[QA Repository and GitHub Actions]
      Repo[Protected QA Repository]
      Workflow[Fixed Reviewed Workflow]
      Runner[GitHub-hosted Runner]
      Tests[Reviewed Test Code]
    end
    Target[Only explicitly authorized Evalytics tenant]

    Owner --> Portal
    Admin --> Registry
    Engineer --> Repo
    Portal --> IAM
    Portal --> API
    API --> Registry
    API --> Authz
    API --> Ledger
    API --> Lock
    API --> Audit
    Scheduler --> Authz
    Scheduler --> Ledger
    Scheduler --> Lock
    Scheduler --> Broker
    Authz --> Registry
    Broker --> Workflow
    Repo --> Workflow
    Workflow --> Runner
    Runner --> Tests
    Runner --> Target
    Runner --> Ledger
    Runner --> Audit
    Runner --> Reports
    Reports --> Portal
    Broker --> Audit
```

**Interpretation:** the owner interacts only with the portal. The broker's machine identity invokes a fixed workflow. Test execution is not dispatched directly by the owner's browser. The ledger and lock sit in the control plane and are shared by every route into execution.

## 5. Trust boundaries and credentials

| Boundary | Identity / credential | Allowed capability | Explicitly excluded |
|---|---|---|---|
| Owner browser to portal | Owner's portal identity/session | Submit requests, manage own permitted schedules, view permitted status/reports, request cancellation | GitHub token, repository write, workflow edit, secrets |
| QA administrator to registry administration | Separate QA-admin identity with MFA/strong authentication | Verify evidence, activate/suspend tenant, map suites and limits | Owner impersonation; bypass of owner authorization |
| Portal API to control services | Service-to-service identity | Invoke validated request, schedule, ledger, audit operations | Direct target access or arbitrary dispatch |
| Dispatch broker to GitHub | Dedicated machine identity, preferably GitHub App | Dispatch/cancel only as narrowly required for a fixed workflow | Contents write, repository administration, owner-visible credential |
| Workflow to runner | GitHub-provided job token with minimum permissions | Checkout reviewed code read-only, upload constrained artifacts, report status | Broad repository write, unneeded API scopes |
| Runner to tenant | Tenant-specific test secrets from secure secret store | Only approved test account and approved target | Real student data, other tenants, secret logging |
| Runner to ledger/control plane | Short-lived workload identity | Reserve/settle usage, acquire/release lock, poll stop state | Registry administration, authorization editing |

The exact GitHub App permission set must be verified against the APIs actually selected. The intended baseline is repository contents read-only and no administration or contents-write permission, with only the minimum Actions permission needed for fixed dispatch and cancellation. GitHub's Actions permission may be broader than a single workflow operation; this residual risk must be assessed before implementation. Do not assume the permission is workflow-file-specific.

## 6. Owner request and dispatch sequence

```mermaid
sequenceDiagram
    actor Owner
    participant Portal
    participant API as Control API
    participant Auth as Authorization/Preflight
    participant Ledger as Shared Ledger
    participant Broker as Dispatch Broker
    participant GH as GitHub Actions
    participant Runner
    participant Target as Approved Tenant

    Owner->>Portal: Select tenant, suite, run time
    Portal->>API: Submit request (IDs only)
    API->>Auth: Validate identity, tenant, suite, authorization
    Auth-->>API: Eligible / blocked with reason
    API->>Ledger: Atomic reserve quota + concurrency slot
    Ledger-->>API: Reservation + run ID / blocked
    API->>Broker: Create dispatch outbox item
    Broker->>GH: Dispatch fixed workflow on protected ref
    GH->>Runner: Start approved job
    Runner->>Auth: Revalidate signed run contract and kill state
    Runner->>Ledger: Claim reservation / heartbeat
    Runner->>Target: Execute approved sequential tests
    Target-->>Runner: Responses
    Runner->>Ledger: Usage events and settlement
    Runner-->>API: Outcome, stop events, evidence refs
    API-->>Portal: Status and redacted report
    Portal-->>Owner: Show outcome and usage
```

### Required ordering

1. Validate the portal identity and role.
2. Resolve tenant and suite IDs from server-side registries; ignore or reject any URL or executable input.
3. Validate authorization version, date range, suite mapping, time window, exam calendar, emergency contact confirmation, and tenant lifecycle.
4. Atomically reserve all applicable quota dimensions and the global concurrency slot.
5. Persist a dispatch-outbox record in the same transaction as the reservation.
6. A broker dispatches the fixed workflow using an idempotency key. It does not accept a user-selected workflow path or ref.
7. The runner verifies the run contract, code SHA, tenant/suite binding, and stop state before any target request.
8. Usage is metered and reported. Settlement is idempotent.
9. Release the lock only after the runner is confirmed stopped and usage has been settled or conservatively retained.

A network call to GitHub must not occur while holding a database transaction open. The transactional outbox avoids losing a reserved request between database commit and dispatch. If dispatch outcome is uncertain, retain the reservation and reconcile the workflow run before retrying.

## 7. Owner scheduling model

The owner schedules a suite in the portal. The schedule is a data record, not a change to GitHub workflow YAML.

```mermaid
flowchart TD
    A[Owner creates schedule] --> B[Validate tenant and suite]
    B --> C[Validate current authorization and schedule policy]
    C --> D{Valid request?}
    D -- No --> X[Reject and audit]
    D -- Yes --> E[Persist schedule record]
    E --> F[Scheduler wakes at due time]
    F --> G[Revalidate authorization, blackout, quota, lock, kill switch]
    G --> H{All controls pass?}
    H -- No --> I[Mark blocked; notify owner]
    H -- Yes --> J[Reserve ledger capacity]
    J --> K[Dispatch fixed workflow]
    K --> L[Track run and settle usage]
```

Schedule requirements:
- Store tenant registry ID/version, suite ID/version, requested time/timezone, requester, recurrence (if ever allowed), and policy snapshot reference.
- The current authorization permits no more than one scheduled GitHub Actions run per day. Do not assume recurring schedules are permitted without verifying the precise policy.
- Revalidate at actual dispatch time; a schedule accepted yesterday may be invalid today.
- A schedule cannot outlive tenant authorization expiry or exceed current policy.
- Owner cancellation of a pending schedule prevents dispatch. Cancellation of a running job invokes the independent stop/cancel path.
- A scheduled run counts against the same quotas and global concurrency as an immediate run.
- Scheduler outage must not cause a catch-up burst. Missed schedules should be marked missed/blocked, not replayed automatically.

## 8. Shared ledger as the coordination authority

The ledger is shared by:
- Owner-triggered immediate requests.
- Owner-created scheduled requests.
- QA-admin/QA-engineer initiated runs, if separately permitted.
- Any future approved manual process that consumes the same owner-authorized resources.

No caller receives a private quota allowance. The ledger maintains tenant + authorization + quota-period buckets and supports:
- Atomic multi-dimensional reservations.
- API rate tokens and daily request count.
- Email daily count.
- AI daily/monthly call count and monthly spend.
- Browser audit daily count.
- Scheduled-run daily count.
- Run-level performance duration.
- Global concurrency-one lock.
- Append-only usage and audit events.

### Ledger interaction diagram

```mermaid
flowchart LR
    Portal[Owner Portal Requests]
    Sched[Scheduler]
    QA[QA Operations]
    Gate[Central Preflight and Policy Gate]
    Tx[Atomic Reservation Transaction]
    Buckets[(Quota Buckets)]
    Reservations[(Reservations)]
    Lock[(Global Run Lock)]
    Outbox[(Dispatch Outbox)]
    Runner[GitHub Runner]
    Events[(Usage Events)]
    Reconcile[Settlement and Reconciliation]

    Portal --> Gate
    Sched --> Gate
    QA --> Gate
    Gate --> Tx
    Tx --> Buckets
    Tx --> Reservations
    Tx --> Lock
    Tx --> Outbox
    Outbox --> Runner
    Runner --> Events
    Events --> Reconcile
    Reconcile --> Buckets
    Reconcile --> Reservations
    Reconcile --> Lock
```

### Reservation states

- `requested`: request received; no resources reserved.
- `blocked`: a policy check failed; no target traffic.
- `reserved`: all applicable quota dimensions and concurrency lock acquired.
- `dispatch_pending`: transaction committed; broker has not confirmed dispatch.
- `dispatched`: GitHub workflow run ID correlated.
- `running`: runner claimed the reservation and heartbeat is current.
- `settling`: run ended; final usage is being reconciled.
- `settled`: actual use recorded and unused reservation released.
- `uncertain`: runner/dispatch outcome cannot be confirmed; retain conservative charge and lock until reconciled.
- `cancelled` / `aborted`: stopped; consumed or uncertain usage remains accounted.

State changes must be idempotent and auditable. Do not reset counters when a workflow is retried.

## 9. Ledger data model (logical)

| Entity | Key fields | Purpose |
|---|---|---|
| tenant_authorization | tenant_id, auth_version, valid_from, valid_until, scope_hash, state | Immutable permission snapshot reference |
| quota_bucket | tenant_id, auth_version, dimension, period_start, period_end, limit, reserved, consumed | Current quota totals |
| run_request | request_id, requester_id, tenant_id, suite_id, requested_at, requested_mode, state | User intent and lifecycle |
| reservation | reservation_id, request_id, dimension, reserved_amount, consumed_amount, state, idempotency_key | Reserve/settle one quota dimension |
| run_lock | lock_key, owner_run_id, lease_expiry, heartbeat, state | Enforce concurrency one across channels |
| schedule | schedule_id, requester_id, tenant_id, suite_id, due_at, timezone, state, policy_version | Owner-managed scheduled request |
| dispatch_outbox | outbox_id, request_id, workflow_id, fixed_ref, payload_hash, state, attempts | Reliable broker dispatch |
| usage_event | event_id, request_id, dimension, amount, occurred_at, source, idempotency_key | Append-only usage evidence |
| audit_event | event_id, actor, action, object_id, before_hash, after_hash, reason, occurred_at | Governance and traceability |
| stop_signal | request_id, signal, actor, reason, occurred_at | Cancellation and emergency stop |

Store event times in UTC and evaluate quotas in the authorization timezone. For the current tenant, daily/monthly quota periods use Asia/Kolkata. The overnight permitted window must be evaluated carefully across midnight. Unclear period accounting blocks execution until implementation rules are agreed.

## 10. Failure and recovery behavior

| Failure | Required behavior |
|---|---|
| Portal unavailable | No new owner requests; already running job follows runner stop controls |
| Identity provider unavailable | Deny new requests and privileged changes |
| Registry/authorization service unavailable | Block before target traffic |
| Ledger unavailable or stale | Block; no local counter fallback |
| Atomic reservation conflict | Retry idempotently or block; never oversubscribe |
| Lock unavailable or stale | Block new execution; reconcile current run |
| GitHub dispatch timeout/unknown result | Keep reservation; query for matching run before retry |
| Runner disappears | Mark usage uncertain; retain reservation/lock until reconciliation |
| Usage report missing | Conservatively retain charge; no quota refund |
| Owner cancellation | Persist stop signal; broker/runner stop; preserve consumed usage |
| Kill switch activated | Stop dispatch and signal active runner independently |
| Report store unavailable | Do not expose raw logs; retain run status and retry safe report publication |

## 11. Reporting and owner visibility

The owner may view:
- Request/run ID, selected tenant and suite.
- Requester and request time.
- Scheduled or actual start/end time.
- State and safe block/stop reason.
- Test outcome counts and approved high-level summary.
- Quota usage and remaining capacity, only when ledger data is reliable.
- Redacted report/evidence references.

The owner must not receive:
- Repository write or workflow-edit capability.
- Secrets, cookies, passwords, tokens, private emergency contact details.
- Real student records or private security findings.
- Raw unredacted runner logs.
- Arbitrary shell output or access to the runner environment.

## 12. Security controls and threat model

| Threat | Control |
|---|---|
| Owner account compromise | MFA, session controls, rate limits, revoke sessions, audit; portal roles do not grant GitHub rights |
| Arbitrary target injection | Registry ID only; exact canonical origin; no URL input; runner-side allow-list |
| Suite/input manipulation | Versioned suite registry; enum IDs; strict schema; reject unknown fields |
| Dispatch credential theft | Dedicated broker identity, secret manager, short-lived token where possible, rotation, no browser exposure |
| Workflow supply-chain/code tampering | Protected branch, PR review, pinned actions/dependencies, fixed workflow/ref, contents read-only |
| Quota race/double booking | Atomic reservation, idempotency keys, shared ledger, global lock |
| Scheduler replay | Unique schedule/run IDs, no catch-up burst, dispatch outbox, once-per-day enforcement |
| Portal bypass | Server-side revalidation in broker and runner; portal is not the trust boundary |
| Runner abandonment | Heartbeats, leases with safe recovery, conservative reservation retention, out-of-band stop |
| Report/data leakage | Redaction, role-scoped report API, no secrets or student data, private security finding handling |

## 13. Implementation phases and gates

1. **Architecture and threat model:** review ADR-0007/0008, this design, identity/role model, and trust boundaries.
2. **Offline control-plane prototype:** implement request validation, registry lookup, ledger transactions, outbox, and audit using simulated tenants and fake dispatch.
3. **GitHub integration proof:** validate the dedicated machine identity's exact permissions and fixed-workflow dispatch in an offline/safe test context. Do not use the live Evalytics tenant.
4. **Runner contract:** verify signed/immutable run contract, runner-side validation, heartbeat, metering, cancellation, and kill switch offline.
5. **Owner portal prototype:** request, schedule, status, cancellation, redacted reports; verify owner cannot access repository write functions.
6. **Security and failure testing:** test role separation, API abuse, replay, concurrency, dispatch ambiguity, ledger outage, stop behavior, secret redaction.
7. **Separate readiness review:** reconcile authorization, runtime controls, owner contact, exam calendar, quota history, and all live blockers. Live execution requires separate explicit approval.

## 14. Acceptance criteria

- Owner can authenticate to portal without QA repository write access.
- Owner has no direct GitHub Actions permission and cannot modify repository contents, workflows, settings, or secrets.
- Only a dedicated machine identity can dispatch the fixed workflow.
- Machine identity cannot write repository contents or administer the repository.
- Arbitrary URL, workflow, branch/ref, command, script, secret, or code input is rejected.
- Immediate and scheduled requests use the same authorization, ledger, lock, and audit pipeline.
- Ledger reservations are atomic, durable, idempotent, and shared across all run channels.
- A duplicate dispatch or retry cannot double-consume quotas or create overlapping runs.
- Authorization is rechecked at schedule creation, dispatch, and runner start.
- Cancellation and emergency stop do not depend on portal/browser responsiveness.
- Reports are role-scoped and redacted.
- All acceptance tests run offline without Evalytics traffic.
- Design and implementation status are clearly distinguished; no live execution is enabled until separately approved.

## 15. Decisions still deferred

- Portal framework/hosting and owner identity provider.
- MFA/session policy and owner account recovery.
- QA-admin authentication and approval workflow.
- GitHub App versus another dispatch broker and exact permission set.
- Whether a reusable workflow, separate execution repository, broker, or network boundary is justified by the final threat model.
- Ledger database and transaction/locking technology.
- Queue/outbox implementation and scheduler hosting.
- OS-keyring integration and runner credential-source identity.
- Report/evidence store and retention.
- Alerting/notification channel and emergency stop operator model.

## 17. Authorization expiry and renewal lifecycle

Authorization is a time-bounded permission record, not a permanent tenant property. The registry's `valid_until` date is authoritative. The control plane and runner must check it at request acceptance, scheduled dispatch, and immediately before the first application request. Expiry blocks governed live execution even if credentials remain valid or a schedule was created earlier.

At expiry:
- Block new individual-case, feature-suite, and full-regression live requests.
- Pause or mark pending schedules as blocked; do not dispatch them.
- Do not automatically resume queued requests after renewal.
- Preserve test inventory, reviewed automation, framework releases, historical reports, evidence references, defect traceability, and authorization history.
- Continue only offline checks that cannot contact the tenant or consume owner-authorized application quotas.

Renewal is a controlled authorization-version change:
1. The owner supplies new written approval for the exact tenant and environment.
2. A QA administrator verifies the authorizing party, validity period, scope, declined activities, limits, blackout/time-window rules, emergency arrangements, and evidence.
3. The system records a new immutable authorization version and audit event. The prior authorization record is retained; it is not overwritten.
4. Suite mappings and enforceable controls are reconciled with the renewed scope. Any scope expansion remains disabled until its controls are implemented and reviewed.
5. A QA administrator activates the renewed version only after required controls are verified. Credentials, portal requests, or an old active flag cannot renew authorization.
6. The owner reviews and resubmits or confirms any desired runs/schedules. Every request is revalidated; renewal does not itself trigger a run.

The portal may accept renewal requests outside the permitted run window. Actual execution remains restricted to the renewed authorization's allowed window and all current preflight controls. If approval is not renewed, live execution remains blocked with no grace period or automatic extension.

## 18. Owner test selection and truthful availability

The owner interface supports three request levels: an individual test case, a reviewed feature/suite, and the full eligible regression set. The owner may browse the complete test inventory, but the interface must distinguish candidate cases from executable automation.

Each test case should expose an explicit state, including automated and currently eligible, manual-only, not yet automated, blocked by authorization/scope, blocked by missing data or dependency, or retired. Individual execution is allowed only for reviewed automation mapped to an approved suite and the current tenant authorization. Suite and regression requests include only eligible cases and must disclose excluded cases with safe reasons. The owner can request runs but cannot edit test cases, expected results, suite membership, or eligibility.

## 19. Expiry and renewal acceptance criteria

- An authorization whose validity has ended is non-runnable even if a scheduled run or cached portal view says otherwise.
- Expiry is checked by the authoritative service and again by the runner before application traffic.
- No live run is dispatched after expiry; pending schedules do not silently roll forward.
- Prior authorization versions and audit events remain available for traceability.
- Renewal requires new written evidence, QA-admin verification, a new authorization version, and revalidation of suite mappings and controls.
- No automatic grace period, credential-based renewal, or automatic restart is possible.
- Offline-only validation and access to retained QA assets remain available after expiry.
- The owner can distinguish individual cases, feature suites, full eligible regression, manual-only cases, and blocked/not-yet-automated cases.

## 16. Repository-independent execution and credential handling

The automation framework is repository-independent. It uses the same canonical runtime names in the official QA repository, a user-owned clone/fork, and local execution: `EVALYTICS_BASE_URL`, `EVALYTICS_USERNAME`, and `EVALYTICS_PASSWORD`.

For GitHub Actions, the repository that runs the workflow supplies its own GitHub Actions **environment secrets** using those names. The official QA repository retains its own protected environment secrets. A user-owned repository must configure its own values; it receives no access to official QA secrets. A separate execution repository is not mandatory for this plug-and-play model.

For local execution, the same names are resolved from process environment variables, an OS credential store/keyring, or a hidden interactive prompt. Keyring entries are tenant-scoped under `evalytics-qa:<tenant-id>` so credentials for different tenants cannot collide. Credentials are never stored in tenant profiles, committed files, plaintext `.env` files, command-line arguments, or reports. The keyring provider must be validated on each supported operating system before being described as production-ready.

The tenant registry stores non-secret tenant identity, canonical origin, authorization state/version, permitted scope, limits, and non-secret credential-source metadata. It never stores a password or token. The tenant ID must resolve to an active, authorization-backed registry record; the runner compares the configured base URL with that record and its exact-host allow-list. Arbitrary URLs and owner-supplied secret/environment names are rejected.

The same framework can execute from the official QA repository, a user-owned GitHub repository, or a local checkout. A user-owned copy is independently controlled and may be modified; it is not an official QA-reviewed release. Governed execution must use a reviewed immutable release/ref and the shared policy controls. User-owned GitHub Actions and local live execution remain disabled until the owner explicitly confirms those execution contexts and the central authorization, quota, concurrency, and stop controls are implemented and verified.

The usage ledger stores only non-secret credential-source references and run metadata. It must never store credential values, password hashes, or reversible representations. See [execution credential storage and lifecycle](GITHUB-ACTIONS-SECRETS-LIFECYCLE.md).