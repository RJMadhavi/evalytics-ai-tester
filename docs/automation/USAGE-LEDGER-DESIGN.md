# Shared usage ledger — requirements and design

- **Status:** Design approved; storage/implementation not selected
- **Date:** 2026-12-16
- **Related:** ADR-0007, ADR-0008, [owner-operated execution architecture](OWNER-EXECUTION-ARCHITECTURE.md); `docs/governance/AUTHORIZATION.md`; `docs/governance/CAPACITY-RULES.md`

## 1. Problem

The owner's limits apply cumulatively across manual and GitHub-hosted activity. A process-local counter, a single workflow artifact, or an individual runner's memory cannot prove that the total daily/monthly allowance remains available. The owner-operable architecture must use one shared, durable ledger across every permitted entry point.

## 2. Required properties

- Durable across workflow runs, runner replacement, service restart, and manual/operator activity.
- Shared across all execution entry points for the same tenant and authorization.
- Atomic reservation so two concurrent requests cannot both consume the same remaining quota.
- Idempotent request handling to prevent retries from double-reserving or double-settling.
- Separate reserved, consumed, released, and reconciled usage.
- Explicit IST calendar-day and calendar-month boundaries for the current authorization.
- Audit history; corrections are append-only adjustments, not silent edits.
- Fail closed when unavailable, inconsistent, or unable to determine remaining usage.
- Never store credentials, real student data, or private security findings.

## 3. Quota dimensions

The ledger must support tenant- and authorization-specific dimensions, not just one generic request counter:

| Dimension | Current owner limit | Accounting requirement |
|---|---:|---|
| API requests | 1 request/second; 500/day | Count each outbound API request; enforce rate and daily total |
| Email sends | 20/day | Count actual send attempts and conservatively account for uncertain outcomes |
| AI calls | 30/day; 300/month | Count each billable/triggered call, including retries where applicable |
| AI spend | Rs.500/month | Record estimated reservation and actual cost reconciliation; stop at cap |
| Browser performance audits | 20/day | Count each audit started; do not allow retries to bypass the cap |
| Scheduled GitHub Actions | At most once/day | Count scheduled starts per applicable tenant/authorization |
| UI navigation pacing | At least 2 seconds between page navigations | Enforce as a live rate gate; record violations/stop events rather than treating it as a consumable daily quota |
| Run duration | 30 minutes/session for approved API/browser performance | Enforce a per-run deadline, not as a shared daily quota |

The table is an accounting contract, not permission to execute. The source of truth for current limits remains `AUTHORIZATION.md`.

## 4. Reservation and settlement

For any action with a quota:

1. The execution service creates a unique request/run ID.
2. It validates tenant and authorization, suite eligibility, current window, blackout calendar, emergency contact confirmation, global concurrency, and kill state.
3. It atomically reserves the maximum expected consumption for the run (or a conservative bounded amount if exact usage is unknown).
4. If the reservation would exceed any applicable limit, the request is blocked before traffic is sent.
5. The runner reports actual usage with idempotency keys.
6. The service settles actual usage and releases unused reservation.
7. If the runner disappears or usage is uncertain, retain the reservation or conservatively charge it until reconciliation. Never release uncertain usage merely to make quota available.
8. All corrections are append-only, attributable, and auditable.

The reservation operation must be transactional across all applicable quota dimensions. A partial reservation is not sufficient.

## 5. Rate and concurrency controls

- API rate limiting must be shared across all runs for the tenant; a per-process sleep is not sufficient if another entry point can send requests.
- A single global concurrency lock enforces the owner's concurrency-one requirement.
- Lock acquisition must be atomic and lease/recovery behavior must not permit overlapping runs after a timeout.
- A stale or uncertain lock blocks new live work until reconciled.
- UI navigation pacing is enforced in the runner and independently verified by offline tests.
- A kill switch must be checked by the control plane and runner throughout execution.

## 6. Time accounting

- Store event timestamps in UTC and render them in the authorization timezone.
- For the current tenant, evaluate daily limits using Asia/Kolkata (IST) calendar days and monthly limits using IST calendar months.
- Handle the overnight 22:00–07:00 window correctly across midnight. A run must be within the allowed window for its full duration; it cannot start before the window opens or continue past the authorized end.
- Sunday and exam blackout restrictions are evaluated at actual run time.
- Scheduled runs are revalidated immediately before start.
- The exact interpretation of a run that spans midnight must be confirmed in the implementation tests; conservative behavior is to block a run that would cross a daily quota boundary or permitted-window boundary unless a separately reviewed rule explicitly allows it.

## 7. AI cost reconciliation

- Prefer mocked or recorded responses.
- Reserve a conservative estimated cost before a live AI call when provider pricing/usage is available.
- Record provider usage/cost metadata without recording prompts or personal data unless explicitly approved and safely redacted.
- Reconcile estimated and actual spend.
- If spend cannot be measured or provider usage is unavailable, block additional live AI calls before reaching the cap.
- Stop when Rs.500/month is reached or remaining budget is uncertain.

## 8. Failure behavior

Block execution if the ledger is unavailable, stale, inconsistent, cannot atomically reserve all required dimensions, cannot determine the correct IST period, or cannot reconcile prior uncertain usage. Do not fall back to a local counter or manual estimate.

## 9. Technology decision deferred

This document specifies behavior, not a vendor. A separate implementation decision must compare storage options for durable transactions, access control, backups, availability, audit retention, and secure connectivity from GitHub-hosted runners and any owner portal. No provider, database, or service has been selected.

## 10. Offline acceptance tests

- Concurrent reservation attempts cannot oversubscribe any quota.
- Duplicate request IDs do not double-reserve or double-charge.
- Partial failures roll back or remain conservatively reserved.
- Restart/retry does not reset usage.
- Daily/monthly boundaries are correct in IST, including month-end and overnight runs.
- Uncertain AI/email/API outcomes are handled conservatively.
- Usage corrections are append-only and attributable.
- Ledger outage blocks execution before any application request.
- Shared rate limiter and concurrency lock prevent overlap across simulated entry points.


## 11. Control-plane integration

The ledger is the shared authority for portal-triggered, scheduled, and QA-initiated requests. The owner does not interact with the ledger directly and cannot edit quota values. All callers submit a run request to the central policy gate; the gate validates the authorization-backed tenant and suite registries, then atomically reserves every applicable quota dimension and the global concurrency-one lock.

The reservation transaction also writes a dispatch-outbox record. A separate broker dispatches the fixed reviewed workflow using a dedicated machine identity. This avoids holding a database transaction open during a GitHub API call and prevents a lost reservation if the dispatch response is delayed. A dispatch timeout with an unknown result must be reconciled against the workflow run before retrying; the reservation must not be released merely because the API response was not received.

The runner reports usage events with idempotency keys. Settlement is idempotent. If the runner disappears or reports incomplete usage, keep the usage reserved or conservatively consumed until reconciled. The owner portal displays quota remaining only when the ledger can provide a reliable answer. See [ADR-0008](../adr/ADR-0008-owner-access-without-repository-write.md) and [the owner-operated execution architecture](OWNER-EXECUTION-ARCHITECTURE.md).

### Logical transaction boundary

The atomic transaction must include: (1) validation against the latest authorization and quota version, (2) reservation of all required quota dimensions, (3) acquisition of the global run lock, (4) creation of the run request state, and (5) creation of a dispatch-outbox event. If any of these operations fails, none may be treated as successfully reserved. The external GitHub dispatch occurs only after commit.

### Owner scheduling

Schedules are persisted as control-plane records, not GitHub workflow YAML edits. At due time, the scheduler revalidates the current authorization, exam blackout, time window, quota, and lock before dispatch. A scheduled run uses the same reservation and settlement process as an immediate run. Missed schedules must not create an automatic catch-up burst.

## Credential-source audit linkage

Secret values are not stored in the usage ledger. A run record may retain a non-secret credential-source type/reference for correlation, such as the executing GitHub repository/environment or local provider type (OS keyring, process environment, or secure prompt). It must never retain the secret value, password hash, token, or a reversible representation.

Credential rotation/replacement, revocation, and deletion events belong in the security audit stream with actor, timestamp, tenant, credential purpose, source type, repository/environment or local provider reference, reason, and related change reference. Do not assume that the central service can inspect user-owned repository secrets or local keyrings. See [execution credential storage and lifecycle](GITHUB-ACTIONS-SECRETS-LIFECYCLE.md).