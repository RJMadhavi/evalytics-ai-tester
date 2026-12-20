---
title: Owner Authorization Response Email Template
status: Template
---

# Owner Authorization Response Email Template

The application owner or a person formally authorized to grant permission should complete and send this response. It is intended to be the written authorization record.

Replace every bracketed field. Do not leave an approval decision or an applicable limit ambiguous. Use **DECLINED** or **NOT IN SCOPE** where appropriate. Do not use a blanket approval to cover unlisted environments, activities or execution locations.

A returned response is evidence for review; it does not itself activate testing. The QA administrator must verify the response and confirm that the required safeguards are implemented before live execution is enabled.

## Owner response email

**To:** [Tester / QA coordinator]  
**Subject:** Written QA testing authorization — [Application] — [Tenant / environment] — [Authorization ID]

I, [Full name], acting as [Owner / authorized role] for [Organization / application], confirm that I am authorized to grant or deny permission for the testing described below.

### 1. Authorization decision

- Authorization ID: [Unique identifier assigned by the owner or QA administrator]
- Authorization type: [NEW / RENEWAL / AMENDMENT / SCOPE_EXPANSION / REPLACEMENT]
- Previous authorization ID: [Required for RENEWAL / AMENDMENT / SCOPE_EXPANSION / REPLACEMENT; otherwise NONE]
- Previous authorization version: [Required when a previous authorization exists; otherwise NONE]
- Overall decision: [APPROVED WITH LIMITS / DECLINED]
- Application / service: [Exact name]
- Tenant / academy / customer: [Exact name and unique identifier]
- Exact authorized base URL(s): [Full URL(s)]
- Environment type: [Production / staging / test / other]
- Explicitly excluded URLs, tenants, systems and services: [List]
- Authorized tester / testing team: [Names or organization]
- Approval effective date and time: [YYYY-MM-DD HH:MM]
- Expiry date and time: [YYYY-MM-DD HH:MM]
- Time zone: [IANA time zone, e.g. Asia/Kolkata]

**Authorization type guidance:** Use NEW when no prior authorization exists. Use RENEWAL for a new validity period, AMENDMENT for a change to an existing authorization, SCOPE_EXPANSION for additional activities or execution contexts, and REPLACEMENT when a new record replaces an earlier one. For every type except NEW, identify the exact previous authorization ID and version. Do not edit or overwrite the prior authorization record.

This authorization applies only to the tester, activities, tenant(s), URL(s), execution locations, dates and limits explicitly approved in this response. It does not authorize testing of any other tenant, environment, customer, system or service.

### 2. Activity-by-activity decisions

Complete every row. For each approved activity, specify the exact permitted scope and measurable limits. An activity marked APPROVED without boundaries is incomplete and must not be treated as unlimited permission.

| Activity | Decision (APPROVED / DECLINED / NOT IN SCOPE) | Authorized scope, accounts and limits |
|---|---|---|
| Manual functional testing | [Decision] | [Details] |
| Automated UI testing | [Decision] | [Details] |
| Regression testing / BDD | [Decision] | [Details] |
| API functional testing | [Decision] | [Endpoints, methods, rate and daily volume] |
| API response-time / performance checks | [Decision] | [Endpoints, rate, duration and thresholds] |
| Browser performance / Lighthouse / Core Web Vitals | [Decision] | [Pages, audits/day and duration] |
| Manual, non-intrusive security checks | [Decision] | [Accounts, features and allowed techniques] |
| Automated security testing / scanning | [Decision] | [Tools and precise boundaries, or explicitly declined] |
| Load / spike / stress / endurance testing | [Decision] | [Separate environment and written limits, or explicitly declined] |
| Multi-tenant / data-isolation testing | [Decision] | [Exact owner-provided test tenants, or explicitly declined] |
| Email / verification / password-reset workflows | [Decision] | [Designated addresses and emails/day] |
| AI / LLM feature testing | [Decision] | [Mocked/recorded or live; calls/day, month and spend cap] |
| AI-agent testing | [Decision] | [Exact scope and limits, or explicitly declined] |
| Other: [Specify] | [Decision] | [Details] |

### 3. Approved execution locations

Approve or decline each execution context separately:

| Execution location | Decision | Exact repository / runner / device and restrictions |
|---|---|---|
| Official QA repository GitHub Actions | [Decision] | [Repository, approved workflow/ref, restrictions] |
| Tester-owned GitHub repository or fork | [Decision] | [Repository identity, required controls and restrictions] |
| Tester local machine | [Decision] | [Device / network / time restrictions] |
| Owner-operated or other runner | [Decision] | [Runner identity and restrictions] |

No execution location is approved merely because credentials have been supplied. An unlisted or declined execution location is not authorized.

### 4. Operating window and quantitative limits

- Permitted days: [Days]
- Permitted hours: [Start–end]
- Time zone: [IANA time zone]
- Blackout dates / exam periods / change freezes: [Details]
- Maximum concurrent browsers / workflows: [Number]
- Minimum delay between UI navigations: [Seconds]
- API maximum request rate: [Requests per second]
- API maximum daily volume: [Requests/day]
- Maximum duration per test session: [Minutes]
- Browser performance maximum: [Audits/day]
- Email maximum: [Emails/day]
- AI maximum: [Calls/day and calls/month]
- AI spend cap: [Amount and currency per month]
- Scheduled workflow maximum: [Runs/day]
- Other quotas or restrictions: [Details]

If a limit is not specified, the corresponding activity remains blocked until the limit is clarified in writing. Limits apply cumulatively across all approved manual and automated execution contexts unless this response explicitly states otherwise.

### 5. Accounts, data and credentials

- Approved test accounts and roles: [Identify accounts/roles; do not include passwords]
- Synthetic data required: [Yes / No; required prefix or tagging convention]
- Use of real customer/student data: [DECLINED / exact exceptional approval and controls]
- Permitted create / read / update / delete operations: [Details]
- Cleanup and retention rules: [Details]
- Approved test email addresses / mailboxes: [List or secure reference]
- Approved credential delivery mechanism: [Secret manager / encrypted repository secrets / other]
- Credential revocation / rotation contact: [Role or secure contact reference]

No credentials, API keys, tokens, cookies or other secrets should be included in this email.

### 6. Stop conditions and incident response

Testing must stop immediately when any of the following occurs:

- The owner or designated contact requests a stop.
- The application becomes unavailable or an agreed performance/error threshold is exceeded.
- Unexpected impact to users, service availability or data is observed.
- Real customer/student data is unexpectedly exposed or modified.
- An applicable quota, time window or safety limit is reached.
- Any other stop condition specified here occurs: [Details].

Additional measurable thresholds:

- Page-load stop threshold: [Seconds]
- HTTP error stop threshold: [e.g. any 5xx]
- Other performance / resource threshold: [Details]

- Emergency contact name / role: [Name or role]
- Emergency contact method: [Private contact reference]
- Contact availability: [Days / hours / time zone]
- Incident notification method: [Method]
- Expected notification urgency: [Details]

Contact details should be exchanged and retained privately, not copied into public QA artifacts.

### 7. Reporting, confidentiality and evidence

- Reporting frequency: [Details]
- Authorized report recipients: [Roles / secure addresses]
- Security findings disclosure channel: [Private channel]
- Screenshot / video / trace / log restrictions: [Details]
- Evidence retention period and deletion method: [Details]
- Confidentiality or other handling requirements: [Details]

Suspected security findings and sensitive evidence must be disclosed only through the agreed private channel.

### 8. Explicit exclusions

The following are not authorized unless specifically marked APPROVED with exact scope and limits in Section 2:

- Any tenant, URL, environment, system or service not listed above.
- Any test activity marked DECLINED or NOT IN SCOPE.
- Any activity whose required limits are blank or ambiguous.
- Any execution location not explicitly approved in Section 3.
- Any activity outside the approved dates, days or hours.
- Any activity exceeding the stated quotas or stop thresholds.
- Any use of real customer data not explicitly approved above.

Credentials, account access, a previous authorization, or an approval for another tenant do not extend this authorization.

### 9. Owner confirmation

I confirm that:

1. I am authorized to grant this permission for the application and environment identified above.
2. The decisions and limits in this response are intentional and complete to the best of my knowledge.
3. The authorization is limited to the exact scope, dates, execution locations and constraints recorded here.
4. I may revoke or narrow this authorization at any time by written notice; the tester must stop when notified.
5. Any scope expansion requires a new or amended written authorization and review before that activity begins.

- Owner / authorized approver full name: [Name]
- Title / role: [Role]
- Organization: [Organization]
- Work email / verified sender identity: [Address]
- Signature (if applicable): [Electronic signature / signed letter reference]
- Date sent: [YYYY-MM-DD]
- Preferred contact for authorization questions: [Private contact reference]

Regards,  
[Owner / authorized approver name]

---

## QA administrator review record (not part of the owner's approval)

Complete this section separately. Do not ask the owner to fill it.

- Evidence received on: [YYYY-MM-DD HH:MM and time zone]
- Evidence source and private reference: [Restricted evidence-store reference]
- Approver identity / authority verified: [Pending / Verified / Rejected + reviewer]
- Tenant and exact URLs verified: [Pending / Verified / Rejected]
- Dates and time zone verified: [Pending / Verified / Rejected]
- Activity scope and limits complete: [Pending / Verified / Rejected]
- Execution locations explicitly approved: [Pending / Verified / Rejected]
- Required technical safeguards verified: [Pending / Verified / Rejected]
- Conflicts with existing authorization resolved: [Pending / Verified / Rejected]
- Authorization type and predecessor linkage checked: [Pending / Verified / Rejected]
- Authorization version recorded: [Version / ID]
- Supersedes authorization ID / version: [ID / version, or NONE]
- QA administrator decision: [PENDING REVIEW / REJECTED / VERIFIED — CONTROLS PENDING / ACTIVE]
- Activation date and reviewer: [Only after all gates pass]

**Important:** RECEIVED is not VERIFIED. VERIFIED is not ACTIVE. Do not activate if identity, authority, scope, dates, limits, or safeguards are incomplete. Do not change authorization metadata to bypass a failing execution gate.
