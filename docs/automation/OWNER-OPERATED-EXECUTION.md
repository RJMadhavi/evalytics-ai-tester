# Owner-operated test execution — requirements and operating model

- **Status:** Approved design direction; implementation not yet approved or complete
- **Date:** 2026-12-16
- **Related:** ADR-0006, ADR-0007, ADR-0008, [owner-operated execution architecture](OWNER-EXECUTION-ARCHITECTURE.md), `docs/automation/TENANT-REGISTRY-DESIGN.md`, `docs/automation/USAGE-LEDGER-DESIGN.md`

## 1. Purpose

Provide the Evalytics owner with a safe, understandable way to request approved QA runs without requiring the owner to edit test code, change framework configuration, or receive broad write access to the QA repository.

The owner is a run requester, not an authorization administrator. The QA administrator maintains the tenant registry and verifies authorization. The execution controls are authoritative; the web interface is not a safety boundary by itself.

## 2. Roles and separation of duties

| Role | May do | Must not do |
|---|---|---|
| Application owner / run requester | Select an eligible tenant; choose an eligible suite or test group; request an immediate or approved scheduled run; view permitted reports; request stop/cancel | Register or activate tenants; edit authorization limits; supply arbitrary execution URLs; override quota, time, concurrency, or kill controls |
| QA administrator | Verify written authorization; register, activate, suspend, expire, and retire tenant profiles; map permissions to suites; review run requests and audit records | Expand owner-granted scope; treat a technical capability as authorization; expose private authorization evidence |
| Execution service | Validate request, authorization, limits, and run state; reserve usage; dispatch approved work; enforce stop conditions; record results | Infer permission from UI choices; run when a required control or ledger is unavailable |
| QA engineer | Maintain test cases, framework, evidence quality, and run review | Bypass central controls or report unexecuted tests as passed/failed |

## 3. Owner request journey

1. Authenticate the owner using an identity mechanism approved for the owner portal.
2. Show only active tenants with current verified authorization. Do not expose free-form URL entry.
3. Owner selects a tenant. The interface displays the academy label, safe tenant alias, authorization validity dates, and available suite names. Do not display private evidence, secrets, or private contact details.
4. Owner selects a suite/test group from a registry of reviewed suites. The interface shows its category and applicable constraints.
5. Owner selects an allowed run mode: immediate/manual request or a schedule that fits the authorization. Scheduling is never a way to bypass the permitted window, exam dates, once-per-day limit, or current authorization.
6. The request is submitted to the execution service. A request is not yet a run.
7. The service validates the tenant, suite, authorization, date/time, exam blackout, emergency contact confirmation, quota ledger, concurrency lock, kill switch, and all suite-specific limits.
8. If any check fails or cannot be verified, the request is marked `Blocked` with a safe reason. No application traffic is sent.
9. If all checks pass, the service atomically reserves applicable capacity and dispatches one sequential run.
10. The service monitors execution, records usage and stop events, releases the concurrency lock, and publishes a redacted report.
11. The owner can request cancellation. Cancellation must stop the run safely; it does not erase usage already consumed.

## 4. Owner-facing controls

Required interface fields:

- Tenant: selection from active registry records only.
- Suite: selection from reviewed suite registry only.
- Run mode: request now or select an allowed schedule.
- Optional business context: short purpose/reference; no sensitive student data.
- Confirmation: the owner understands the selected tenant and suite.

The interface must display:

- Selected tenant and suite.
- Whether the request is eligible, pending, blocked, running, completed, or aborted.
- Safe explanation for a blocked request.
- Applicable high-level limits and remaining quota when reliable data is available.
- Run ID, start/end time in IST, initiating identity, commit/workflow reference, and report link.
- A stop/cancel action while a run is active.

The interface must never display a false positive "ready" state based only on client-side checks. The execution service performs authoritative checks again at dispatch and immediately before the first request.

## 5. Tenant registration and authorization

A new tenant is not selectable until a QA administrator has completed the registration checklist in ADR-0007. The owner can submit a registration request, but the request remains non-runnable until independently verified and activated.

The current authorization covers only Madhavi's Academy. The current tenant may be presented as the sole selectable tenant only after its registry entry is reconciled with the December 13 authorization and runtime controls. The owner UI must not imply that a future tenant is authorized merely because it appears in a registration request.

## 6. Suite registry and eligibility

Suites are named, versioned, reviewed units of work. Each suite declares:

- Stable suite ID and version.
- Test type/category (functional UI, BDD, API functional, approved low-volume API performance, browser audit, AI/LLM evaluation, or offline-only).
- Required authorization capability.
- Allowed tenant classes/IDs.
- Test-case IDs and code revision.
- Maximum duration and concurrency.
- Expected API, email, AI-call, AI-spend, and browser-audit consumption where applicable.
- Required secrets by name only (never secret values).
- Data creation/retention/cleanup behavior.
- Whether the suite can contact the application or consume a paid quota.
- Required stop monitors and evidence/reporting behavior.

No suite may self-declare that it is authorized. A suite is eligible only when the tenant authorization explicitly permits its activity and every applicable control is enforceable.

Current authorization interpretation:
- Functional UI, BDD, and regression are subject to one browser, sequential execution, at least two seconds between page navigations, approved time window, and stop controls.
- API functional activity is limited to 1 request/second and 500 requests/day.
- API performance checks are low-volume, off-peak only, and at most 30 minutes/session under the same API limits.
- Browser performance audits are limited to 20/day and at most 30 minutes/session.
- Manual security checks only are approved. Automated security testing is not.
- AI/LLM feature checks are limited to 30 calls/day, 300/month, and Rs.500/month; mocked/recorded responses should be preferred.
- Email workflows are limited to designated test addresses and 20 emails/day.
- Load, spike, stress, endurance/soak, vulnerability scanning, penetration testing, automated security tools, production tenant-isolation tests, AI-agent testing, parallel execution, and other tenants/environments are not authorized.

## 7. Scheduling and concurrency

- The scheduler must use the tenant's authorization timezone and permitted window; for the current tenant this is IST, Monday through Saturday, 22:00–07:00.
- No Sunday run and no run during a scheduled exam.
- A scheduled request is revalidated at actual start time; eligibility at scheduling time is not sufficient.
- The current authorization allows no more than one scheduled GitHub Actions run per day.
- A global lock prevents overlapping runs across all execution entry points. Current approved concurrency is one.
- If lock state is unknown, stale, or cannot be acquired atomically, block the run. Never assume that a process-local mutex is sufficient across GitHub-hosted runners and manual activity.

## 8. Owner access and GitHub integration

**Approved requirement (2026-12-17):** the application owner must be able to request, run, schedule, monitor, and cancel approved tests without receiving permission to modify QA repository contents, test code, workflow definitions, repository settings, or secrets. The owner also receives no direct GitHub Actions dispatch permission. A separate portal/control plane and constrained machine-identity dispatch broker are required. See [ADR-0008](../adr/ADR-0008-owner-access-without-repository-write.md) and [the detailed architecture](OWNER-EXECUTION-ARCHITECTURE.md).


The owner-facing web application is the intended request surface. The technical mechanism that authenticates the owner and dispatches a constrained run to GitHub Actions is **not yet selected**.

Do not grant broad QA repository write access solely to enable run requests. Do not expose a general-purpose workflow_dispatch endpoint or reusable workflow that accepts arbitrary commands, URLs, branches, scripts, or secrets. A separate ADR and security review must decide the identity provider, service boundary, GitHub App/dispatch permissions or alternative runner integration, and audit model.

Until that decision is made, the owner interface and dispatch integration are design-only. No owner-operated live execution is available.

## 9. Run record and report

Every request/run has a unique ID and records:

- Requester identity and request timestamp (UTC and displayed IST).
- Tenant registry ID/version and authorization reference/version.
- Suite ID/version, test-case IDs, and QA repository commit SHA.
- Requested run mode and actual trigger type.
- Preflight decision and safe block reasons.
- Actual start/end time and final status.
- Test outcomes: Passed, Failed, Skipped, Blocked, Aborted, Not run.
- API/email/AI/audit usage and quota reservation/settlement where applicable.
- Stop events and operator actions.
- Redacted evidence/report location.

Do not log passwords, tokens, cookies, private contact details, real student data, or private security findings in public artifacts.

## 10. Safety and failure behavior

Fail closed when authorization is absent/expired/revoked, tenant or suite is unknown, a required limit is missing, the exam schedule is unconfirmed, emergency contact availability is unconfirmed, quota usage cannot be measured, the shared ledger is unavailable, the global lock cannot be acquired, or the kill switch is active.

Stop immediately on owner request, page load exceeding five seconds, any HTTP 5xx response, site unreachability, unexpected impact, or exposure of real student data. Notify the owner using the private contact details held outside the public repository.

Cancellation and emergency stop must not be dependent on the browser page remaining responsive. The control plane must be able to stop dispatch and signal the runner independently.

## 11. Acceptance criteria for the future owner interface

- The tenant selector lists only active, currently authorized registry entries.
- An arbitrary URL cannot be submitted as a target.
- A new tenant request cannot make a tenant runnable.
- Only a QA administrator can activate a tenant after authorization verification.
- A suite is selectable only when its permission mapping matches the selected tenant.
- The server revalidates all conditions at dispatch and before execution.
- All run entry points share one durable quota ledger and one global concurrency control.
- A missing/unavailable control blocks execution before application traffic.
- Owner cancellation and emergency stop are recorded and effective.
- Reports provide traceability without leaking secrets, student data, or private security findings.
- Offline tests can validate the control plane without contacting Evalytics.

## 12. Explicitly unresolved decisions

The following are not decided by this document and must not be silently assumed during implementation:

- Owner authentication provider and account lifecycle.
- Web application hosting and data store.
- GitHub App versus another constrained dispatch mechanism.
- Durable ledger technology and atomic transaction implementation.
- Global lock implementation and recovery from abandoned runs.
- Exact owner/admin role provisioning and recovery procedures.
- Report storage and retention period.
- Whether the owner may view raw screenshots or only redacted summaries.

## Owner test selection and authorization lifecycle

The owner-facing interface supports three request granularities:
- **Individual test case:** request one reviewed automated case when it is mapped to an approved suite and eligible under the current tenant authorization.
- **Feature/suite:** request a reviewed suite containing only cases currently eligible for that tenant and authorization.
- **Full eligible regression:** request the complete set of currently eligible regression cases, not every candidate in the inventory regardless of automation or scope.

The owner may browse the full test inventory. Each case must clearly show whether it is automated and eligible, manual-only, not yet automated, blocked by authorization/scope, blocked by missing data/dependency, or retired. A visible test case is not necessarily executable. The interface must identify exclusions and safe block reasons rather than imply that all candidate cases are runnable. The owner may request runs but cannot edit test definitions, expected results, suite membership, or authorization eligibility.

Authorization expiry does not remove the test inventory, automation, framework, reports, or historical evidence. It blocks all live requests and dispatches for that tenant. Pending schedules are paused/blocked and are not automatically restarted. Offline checks may continue only if they do not contact the tenant or consume its quotas.

To resume live testing, the owner must provide new written authorization. A QA administrator verifies the evidence, tenant/environment, dates, scope, limits, blackout and stop arrangements, records a new authorization version while retaining the old record, reconciles suite mappings and controls, and activates the renewed version. The owner then reviews and resubmits or confirms any desired runs. No automatic grace period, credential-based renewal, or automatic schedule restart is permitted. A different tenant requires separate registration and authorization.

## Repository-independent execution and credentials

The framework uses the same canonical credential names in every execution repository and on local machines: `EVALYTICS_BASE_URL`, `EVALYTICS_USERNAME`, and `EVALYTICS_PASSWORD`.

For GitHub Actions, the executing repository supplies its own GitHub Actions environment secrets using these names. The official QA repository retains its own protected secrets; a user-owned clone/fork must configure its own values and does not inherit official QA secrets. A separate execution repository is not mandatory.

For local execution, credentials are retrieved through the same names from process environment variables, an OS credential store/keyring, or a hidden interactive prompt. Do not commit credentials, use plaintext repository `.env` files, pass passwords on the command line, or write credentials to reports.

The tenant ID is resolved through the authorization-backed tenant registry. A supplied ID, URL, username, or password does not grant permission to test a tenant. Only a QA administrator may activate a tenant after verifying its separate written authorization under ADR-0007. The current approval remains limited to Madhavi's Academy.

A clone/fork is controlled by its owner and may be modified. It cannot be represented as an official QA-reviewed release after modification. Officially governed execution must use a reviewed immutable release/ref and shared authorization, quota, concurrency, and emergency-stop controls.

The current owner email does not explicitly confirm user-owned-repository or local-machine live execution. Those contexts remain disabled for live Evalytics traffic until the owner confirms them in writing and the central controls are implemented and verified. See [ADR-0008](../adr/ADR-0008-owner-access-without-repository-write.md) and [execution credential storage and lifecycle](GITHUB-ACTIONS-SECRETS-LIFECYCLE.md).

## Authorization request and evidence intake

The owner request and response formats are maintained as reusable governance templates: [request email](../governance/templates/OWNER-AUTHORIZATION-REQUEST-EMAIL.md) and [response email](../governance/templates/OWNER-AUTHORIZATION-RESPONSE-EMAIL.md). The owner completes the response; the QA administrator separately records receipt, verifies identity/authority and scope, maps the decision to structured authorization metadata, and activates only after every required safeguard is verified. The [authorization ingestion design](../governance/AUTHORIZATION-INGESTION-DESIGN.md) defines the evidence boundary, versioning rules, lifecycle states and fail-closed activation gate. A portal request, email receipt, credential, or owner response alone never activates a live run.
