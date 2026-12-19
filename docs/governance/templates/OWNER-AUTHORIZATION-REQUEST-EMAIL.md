---
title: Owner Authorization Request Email Template
status: Template
---

# Owner Authorization Request Email Template

Use this template when requesting written authorization for QA testing of an application or service. Replace every bracketed field. Remove activities that are not proposed, but do not omit the approval/decline decision table.

This is a request only. It does not authorize testing. Do not begin testing until the owner has returned an explicit written response, the evidence has been reviewed, and the required QA execution controls are active.

## Email template

**To:** [Application owner / authorized approver]  
**Subject:** Request for written QA testing authorization — [Application] — [Tenant / environment]

Hello [Owner name],

I am requesting your written authorization to perform the QA activities listed below against the specified application and environment.

### 1. Application and environment

- Application / service: [Name]
- Tenant / academy / customer: [Exact name and unique identifier]
- Exact base URL(s): [Full URL(s), including environment]
- Environment type: [Production / staging / test / other]
- Systems and services included: [List]
- Systems, tenants, domains, APIs or services expressly excluded: [List]
- Data owner / business owner: [Name or role]

Please approve only the exact environments and URLs listed. Authorization for one tenant or environment does not extend to another.

### 2. Proposed authorization period

- Requested start date: [YYYY-MM-DD]
- Requested end date and expiry time: [YYYY-MM-DD HH:MM]
- Time zone: [IANA time zone, e.g. Asia/Kolkata]
- Permitted testing days: [Days]
- Permitted testing window: [Start–end, including time zone]
- Blackout dates / business events / exam periods: [List or state how these will be communicated]

No activity is requested outside this period or window.

### 3. Activities requiring an explicit decision

For each row, please reply with **APPROVED**, **DECLINED**, or **NOT IN SCOPE**, and complete the limits for every approved activity. An empty field is not an approval.

| Proposed activity | Owner decision | Exact scope and limits |
|---|---|---|
| Manual functional testing | [ ] | [Features, accounts, limits] |
| Automated UI testing | [ ] | [Browser, concurrency, navigation pacing, limits] |
| Regression testing / BDD | [ ] | [Suites, concurrency, limits] |
| API functional testing | [ ] | [Endpoints, methods, request rate and daily volume] |
| API response-time / performance checks | [ ] | [Endpoints, rate, duration, thresholds] |
| Browser performance / Lighthouse / Core Web Vitals | [ ] | [Pages, audits/day, session duration] |
| Manual, non-intrusive security checks | [ ] | [Accounts, features, allowed techniques] |
| Automated security testing / scanning | [ ] | [Explicitly approve or decline; do not assume] |
| Load / spike / stress / endurance testing | [ ] | [Separate environment and written limits required] |
| Multi-tenant / data-isolation testing | [ ] | [Exact owner-provided test tenants only] |
| Email / verification / password-reset workflows | [ ] | [Designated addresses and emails/day] |
| AI / LLM feature testing | [ ] | [Mock/recorded or live; calls/day, month and spend cap] |
| AI-agent testing | [ ] | [Explicitly approve or decline] |
| Other: [Specify] | [ ] | [Exact scope and limits] |

### 4. Execution locations and access

Please make a separate decision for each execution location:

| Execution location | Owner decision | Restrictions / conditions |
|---|---|---|
| Official QA repository GitHub Actions | [ ] | [Repository/workflow/branch restrictions] |
| Tester-owned GitHub repository or fork | [ ] | [Repository identity and required controls] |
| Tester local machine | [ ] | [Device / network / time restrictions] |
| Owner-operated or other runner | [ ] | [Runner identity and restrictions] |

Approval of credentials or account access alone does not authorize an execution location. Any execution context not explicitly approved will remain disabled.

### 5. Test accounts, data and credentials

- Approved test accounts / roles: [Identify without sending passwords]
- Synthetic-data rules and required prefixes: [e.g. QA_]
- Real customer/student data permitted? [Default: NO; state any exceptional approval precisely]
- Data creation / update / deletion permitted: [Exact boundaries]
- Cleanup and retention requirements: [Details]
- Approved test email addresses / mailboxes: [List or secure reference]
- Credential delivery method: [Approved secret manager / encrypted repository secrets / other]
- Credential owner and rotation / revocation contact: [Role or contact]

Do not send passwords, API keys, tokens, cookies or other secrets in this email.

### 6. Safety limits and stop conditions

Please specify measurable limits:

- Maximum concurrent browsers / workflows: [Number]
- Minimum delay between UI navigations: [Seconds]
- API rate limit: [Requests per second]
- API daily request limit: [Number]
- Maximum test-session duration: [Minutes]
- Email limit: [Number per day]
- AI call limits: [Per day / month]
- AI spend cap and currency: [Amount]
- Other resource or cost limits: [Details]

Testing will stop immediately if the owner requests a stop, the application becomes unavailable, an agreed response-time/error threshold is breached, unexpected impact occurs, or real customer data is exposed. Please confirm the precise thresholds and the person to notify.

- Emergency stop contact and availability window: [Secure contact reference]
- Incident notification method: [Method]
- Owner contact for scope questions: [Contact]

### 7. Reporting and disclosure

- Reporting frequency: [e.g. weekly and at completion]
- Report recipients: [Roles / secure addresses]
- Security findings disclosure channel: [Private channel]
- Evidence retention / deletion requirements: [Details]
- Any restrictions on screenshots, recordings, traces or logs: [Details]

### 8. Owner approval requested

Please use the separate **Owner Authorization Response** format (or reply with all equivalent fields) and explicitly state which activities, environments, execution locations and limits you approve or decline.

Please confirm that you are authorized to grant permission for the systems and environments listed.

Thank you,  
[Tester name]  
[Role / organization]  
[Date sent: YYYY-MM-DD]

---

## Sending checklist

- [ ] Exact tenant and full URL(s) are listed.
- [ ] Requested dates, expiry time and time zone are explicit.
- [ ] Every proposed activity has an owner decision field.
- [ ] Execution locations are separately identified.
- [ ] Quantitative limits are requested; no blank limit is treated as unlimited.
- [ ] Test accounts, data rules, credential handling and cleanup are addressed.
- [ ] Stop conditions and emergency contact are addressed.
- [ ] No passwords, tokens, private security details or unnecessary personal data are included.
- [ ] Owner is asked to return an explicit written authorization response.

## Handling the response

Retain the original request and owner response in a restricted private evidence store, not in a public repository. Record only sanitized authorization metadata and a private evidence reference in the QA repository. Receipt is not verification; verification is not activation. A QA administrator must verify the approver, scope, dates, limits and controls before activating any authorization.
