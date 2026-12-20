---
id: EVA-DOC-002
title: Testing Authorization and Scope
status: Approved with limits
related: EVA-S0003
---

# Testing Authorization and Scope

This document records the owner's written authorization for QA activity against Evalytics. The owner's email dated **2026-12-13** explicitly states that the email itself is the formal authorization record. This approval supersedes the earlier draft and any conflicting proposed scope in this repository.

**Privacy:** This repository is public. Do not publish the owner's original email, email address, phone number, WhatsApp details, credentials, private security findings, or the original message. Retain the original email privately as evidence and refer to it here by date and description only.

## 1. Parties and evidence

| Role | Name / reference |
|---|---|
| Application owner / authorizing party | Balkrishna Joshi, Owner, Evalytics |
| Tester | Madhavi Joshi |
| Approval date and authorization start | 2026-12-13 (email date confirmed by tester) |
| Authorization end | 2027-03-31 |
| Evidence | Owner's written email dated 2026-12-13; owner expressly designated the email as the formal authorization record |
| Emergency contact | Owner-provided phone/WhatsApp contact; retain privately and confirm availability before each live execution window |

The original email is retained in the tester's private mailbox and is not committed to this public repository. No signed attachment is required by the owner's email for this record.

Machine-readable authorization fields (kept explicit for the fail-closed checker):
- Tenant(s) the tester may use: `madhavis-academy.evalytics.in`
- Start date: 2026-12-13
- End date: 2027-03-31
- Evidence is stored privately at: Tester's private mailbox (original owner email retained)
- Reference: Owner email dated 2026-12-13; subject intentionally not published
- The owner confirmed this scope on: 2026-12-13

## 2. System and environment authorized

- Application: Evalytics.
- **Only approved environment:** production tenant `https://madhavis-academy.evalytics.in`.
- No other tenant, academy, staging environment, server, client project, or production environment is covered.
- The owner advised that Evalytics shares a VPS with other production projects and is in live use by an academy with approximately 200 active students. Testing must therefore remain low-impact and within every limit below.
- No testing before 2026-12-13 or after 2027-03-31 is authorized by this email.

## 3. Permitted testing scope

| Activity | Owner's decision | Authorized boundary |
|---|---|---|
| Functional testing | Approved with limits | Madhavi's Academy only |
| Automated UI and regression | Approved with limits | One browser, sequential execution, at least 2 seconds between page navigations |
| BDD-based test automation | Approved with limits | Same limits as UI automation |
| API functional testing | Approved with limits | Maximum 1 request/second and 500 requests/day |
| API performance testing | Approved with limits | Low volume only, off-peak window only, same API limits; maximum 30 minutes per session |
| Browser performance / Lighthouse / Core Web Vitals | Approved with limits | Maximum 20 audits/day; maximum 30 minutes per session |
| Security testing | Approved with limits | Manual checks only, limited to login, session, roles, password reset and input validation within Madhavi's Academy; no automated security tools |
| Synthetic data creation / modification / deletion | Approved with limits | Synthetic records only, within Madhavi's Academy; clearly tag test data, e.g. `QA_` |
| Email / verification / password-reset workflows | Approved with limits | Designated test email addresses only; maximum 20 emails/day |
| AI / LLM feature testing | Approved with limits | Maximum 30 AI calls/day and 300/month; maximum Rs. 500/month, paid by owner; use mocked or recorded responses wherever possible |
| GitHub Actions access | Approved with limits | Same tenant, time-window, rate, volume and concurrency limits as manual runs; no scheduled runs more than once per day |

## 4. Explicitly declined or out of scope

The following are **not authorized** by this approval:

- Load testing.
- Spike testing.
- Stress testing.
- Endurance / soak testing.
- Vulnerability scanning.
- Penetration testing.
- Automated security testing, including scanners, fuzzers, brute-force attempts and automated attack tools.
- Multi-tenancy / data-isolation testing on production.
- AI-agent testing.
- Parallel execution (concurrency must remain 1).
- Any additional tenant or environment.

Load, spike, stress and soak testing may be reconsidered only if a separate staging server is established and the owner provides separate written authorization and limits. Multi-tenancy testing may be reconsidered later with dedicated test academies provided by the owner. Any other declined activity requires separate written approval.

## 5. Operating limits

| Control | Owner-approved limit |
|---|---|
| Testing days | Monday through Saturday |
| Testing window | 22:00–07:00 IST (overnight window); no testing outside this window |
| Sundays | No testing |
| Scheduled exams | No testing during any scheduled exam |
| UI browser concurrency | 1 |
| UI navigation pacing | At least 2 seconds between page navigations |
| API request rate | Maximum 1 request/second |
| API request volume | Maximum 500 requests/day |
| Browser performance audits | Maximum 20/day |
| API/browser performance session | Maximum 30 minutes |
| Emails | Maximum 20/day |
| AI calls | Maximum 30/day and 300/month |
| AI spending | Maximum Rs. 500/month; owner bears the cost; stop when the limit is reached |
| Scheduled GitHub Actions | No more than once per day |

All limits apply cumulatively across manual and automated activity where relevant. GitHub-hosted runners are not exempt from the approved time window or operating limits. Concurrency remains 1; do not run overlapping suites or workflows against the tenant.

## 6. Data, credentials and cleanup

- Use synthetic data only, clearly prefixed/tagged with `QA_`.
- Do not use, copy, export, or publish real student data.
- Synthetic records may remain in the tenant for regression use.
- Agree any bulk deletion with the owner first. Do not perform bulk cleanup without that agreement.
- Use designated test email addresses only and observe the 20-email daily maximum.
- Store credentials in GitHub encrypted secrets or an approved secret store. Never print credentials, tokens, cookies or other secrets in logs or reports.
- Do not change application code, production configuration, infrastructure, or settings.

## 7. Stop conditions and emergency procedure

Stop all testing immediately, without waiting for owner confirmation, if any of the following occurs:

- A page takes more than 5 seconds to load.
- Any HTTP 5xx error appears.
- The site becomes unreachable.
- The owner asks for testing to stop.
- Any unexpected impact or exposure of real student data is observed.

After stopping, notify the owner immediately with the time (IST) and the test that was running. The owner's phone/WhatsApp contact is held privately and must be available to the tester before live execution. Do not publish the contact details in this repository.

No repeated failed-login or password-reset attempts beyond what an individual test case requires. Avoid triggering rate limits or account lockouts.

## 8. Reporting and security disclosure

- Share a short scope/approach summary with the owner before starting each new feature area.
- Provide the owner with a weekly summary of tests run and findings.
- Report any suspected security issue privately to the owner only. Do not put its details in this public repository, public issues, pull requests, or public reports.
- Keep credentials, session tokens, personal data and sensitive evidence out of all shared artifacts.
- Record test execution honestly; authorization is not evidence that a test was executed or passed.

## 9. Requesting, receiving and recording authorization

Use the [owner authorization request email template](templates/OWNER-AUTHORIZATION-REQUEST-EMAIL.md) when requesting permission. Ask the owner to return the [owner authorization response email template](templates/OWNER-AUTHORIZATION-RESPONSE-EMAIL.md), or an equivalent written response containing every required decision and limit. The templates are reusable process aids; they do not grant permission by themselves.

Follow the [authorization evidence ingestion and versioning design](AUTHORIZATION-INGESTION-DESIGN.md) when an email or signed letter is received. Keep the original evidence and private contact details outside this public repository. Record only sanitized metadata and a private evidence reference here or in the controlled authorization registry.

The 2026-12-13 owner email remains the current authorization evidence reported in this record. These templates and this process update do not renew, amend, expand, replace, verify, or activate that authorization. Any future renewal or change requires a new written response, a new immutable authorization version, QA-admin verification, and a separate activation decision.

## 10. Authorization and execution gates

This email is the formal owner authorization record, but it does not remove the need for QA execution safeguards. Before live execution:

1. Confirm the test case and feature are within the approved activity and tenant.
2. Confirm the current date/time is within the authorized window and there is no scheduled exam.
3. Confirm all applicable daily/monthly limits and prior usage.
4. Confirm the one-browser / concurrency-one restriction and navigation pacing.
5. Confirm credentials are available through secrets and are not exposed in logs.
6. Confirm the emergency stop contact is available.
7. Review automation code and ensure the technical guardrails enforce the approved limits.

Security-specific checks must remain manual. A scenario that has both functional and security objectives must be reviewed and classified before deciding whether automation is permitted. In particular, account-enumeration, brute-force/lockout, cross-tenant, scanner, and attack-style checks are not authorized for automated execution by this email.

The current automation framework and CI configuration must be reviewed against these restrictions before any live browser/API workflow is enabled. The offline authorization parser accepts only the exact front-matter values `status: Approved` or `status: Approved with limits` and validates required metadata, dates/expiry, exact tenant/origin, explicit activity rows, and manual-only restrictions. Its parser tests use fictional records; a passing test does not authenticate the private owner email or activate this authorization. The checker does not yet provide the durable shared quota ledger, global concurrency-one lock, per-run exam/contact confirmation, or complete out-of-band stop controls. This record deliberately remains `Approved with limits`; do not change the status to bypass a gate. Keep live execution disabled until all runtime controls and execution-context approvals are reconciled and separately reviewed. An offline CI success does not constitute an application test run.

## 11. Change log

| Date | Change | Evidence / confirmation |
|---|---|---|
| 2026-11-27 | Earlier draft and requested performance/load/stress addendum recorded | Historical draft; not owner approval |
| 2026-12-13 | Replaced draft status with the owner's formal email authorization; recorded approved scope, declined activities, limits, stop conditions and reporting requirements | Owner's email dated 2026-12-13; owner identified the email as the formal authorization record |
