# Capacity and execution rules for authorized test automation

**Status:** These rules implement the owner's written authorization dated 2026-12-13. They apply only to `https://madhavis-academy.evalytics.in` and do not authorize any activity declined in `AUTHORIZATION.md`.

The owner advised that Evalytics shares a production VPS with other projects and is used by an academy with approximately 200 active students. Protecting live users and other hosted projects takes priority over test coverage.

## Authorized execution window

- Monday–Saturday, 22:00–07:00 IST (overnight window).
- No Sunday testing.
- No testing during any scheduled exam.
- Stop if the owner asks, regardless of the current run state.
- Confirm the emergency contact is available before a live run; keep the contact details private.

## Limits

| Area | Enforced limit |
|---|---|
| Target | Exact approved tenant only: `madhavis-academy.evalytics.in` |
| UI browser | One browser; sequential execution; concurrency = 1 |
| UI navigation | At least 2 seconds between page navigations |
| API | Maximum 1 request/second and 500 requests/day |
| API/browser performance | Low-volume only; off-peak; maximum 30 minutes/session |
| Lighthouse / Core Web Vitals | Maximum 20 audits/day |
| Email workflows | Designated test addresses only; maximum 20 emails/day |
| AI/LLM | Maximum 30 calls/day and 300/month; Rs. 500/month maximum spend, owner-funded |
| GitHub Actions | Same limits and time window as manual activity; scheduled runs no more than once/day |
| Concurrency | 1; no overlapping test suites or workflows |

Track daily and monthly usage before and after runs. Treat limits as hard ceilings, not targets. If usage cannot be measured reliably, do not start the activity.

## Test data and credentials

- Synthetic records only, clearly tagged with `QA_`.
- Never use, copy, export or publish real student data.
- Synthetic records may remain for regression use.
- Obtain owner agreement before bulk deletion.
- Use only designated test email addresses.
- Keep credentials in encrypted secrets; never print secrets, tokens, cookies or session identifiers in logs.

## Performance scope

Only the owner's specifically approved low-volume API performance checks and browser performance audits are permitted, within the limits above. These are not load tests.

**Not authorized:** load, spike, stress, endurance/soak, vulnerability scanning, penetration testing, automated security tools, AI-agent testing, production multi-tenancy/data-isolation testing, or any parallel execution. Do not implement or run a load ladder, concurrent virtual-user scenario, stress ramp, scanner or attack tool under this authorization.

## Manual security scope

Manual checks only, within Madhavi's Academy, for login, session, roles, password reset and input validation. No scanners, fuzzers, brute-force attempts or automated attack tools. Keep suspected security findings private and report them directly to the owner.

## Stop immediately

Stop all testing without waiting for confirmation if:

- Any page takes more than 5 seconds to load.
- Any HTTP 5xx error appears.
- The site becomes unreachable.
- The owner asks to stop.
- Unexpected impact or real student data exposure is observed.

Notify the owner immediately with the time (IST) and the test running. Do not resume until the situation is reviewed and permission to resume is clear.

## Run records

For each authorized run, record the date and time (IST), tenant, feature, test identifiers, commit/workflow reference, test type, request/email/AI usage where applicable, result, stop events and evidence location. Do not include credentials, tokens, real student data or sensitive security details in public reports.


## Tenant selection and authorization boundary

The limits above describe the currently approved Madhavi's Academy tenant only. The owner-facing architecture may eventually allow the owner to select another tenant, but selection does not grant permission. Under [ADR-0007](../adr/ADR-0007-authorization-backed-tenant-registry.md), only a QA administrator may activate a tenant after verifying its own written authorization and mapping its exact limits to enforceable controls. Until that process is complete, no additional tenant may be selected or tested. A missing, expired, revoked, unclear, or unverifiable authorization blocks execution.

The owner-operated request interface, tenant registry, shared usage ledger, global concurrency lock, and constrained dispatch service are design requirements, not currently verified runtime capabilities. Do not enable live runs merely because a tenant or suite appears in a UI or configuration. See [owner-operated execution requirements](../automation/OWNER-OPERATED-EXECUTION.md), [tenant registry design](../automation/TENANT-REGISTRY-DESIGN.md), and [shared usage ledger design](../automation/USAGE-LEDGER-DESIGN.md).
