---
module: M01
feature: Academy Creation and Onboarding
scope: in
module_priority: P2 (proposed in docs/modules.yaml)
inventory_status: Draft for review
related_stories: EVA-S0006, EVA-S0022
related_docs:
  - docs/recon/public-pages.md
  - docs/recon/academy-flows.md
  - docs/test-design/source-informed-test-design.md
sut_version: To record during each run; source documents differ
---

# M01 — Academy Creation and Onboarding

## 1. Purpose and scope

Verify the public academy registration journey and the transition from a submitted academy request to a usable academy/owner experience. This feature includes the registration form, academy identity and subdomain, owner details, plan/trial handoff where applicable, submission feedback, approval/activation, and first-time owner onboarding.

**Known entry point:** `/create-academy`. The pricing page may also pass a selected plan to academy creation. The actual end-to-end post-submission workflow needs owner/application confirmation.

**Actors:** prospective academy owner; application/approval administrator (identity and workflow need confirmation); newly approved academy owner.

**Dependencies:** pricing and billing (M17), authentication/session (M02), roles/approvals (M03), email/notifications if sent, tenant provisioning/isolation (M18).

## 2. Source basis and confidence

| Source | What it supports | Confidence / limitation |
|---|---|---|
| `docs/recon/public-pages.md` | Public form fields, displayed subject options, page wording, plan-page handoff ideas | Desk reconnaissance only; no form submission; UI behavior not fully verified |
| `automation/ui/pages/create_academy_page.py` | Existing QA page-object labels and `/create-academy` route | QA automation artifact; locators must be revalidated against current SUT |
| `automation/ui/tests/test_create_academy_form.py` | Read-only form checks and guarded negative-submit candidates | Tests are not evidence that current live behavior passed |
| `docs/test-design/source-informed-test-design.md` | Candidate validation rules: subdomain length/characters, password rule, email uniqueness, inactive-until-approved, reserved subdomains | Source-informed design notes; confirm against approved product requirements and current application |
| `EVA-S0006` | QA academy creation with trial plan; owner dashboard screens documented | Story acceptance criteria are unchecked; does not specify complete onboarding behavior |
| `EVA-S0022` | Empty fields, bad subdomain characters, mismatched passwords, invalid email; guarded negative submissions | Story is Ready; form submissions require written approval per its acceptance criteria |

**Version caution:** reconnaissance files refer to v1.1.0 and the academy flow template says v1.2.0. Record the actual application footer version when a run is authorized.

## 3. Subfeature breakdown

| Subfeature | Description | Main dependencies |
|---|---|---|
| M01.01 Entry and navigation | Reach registration from direct URL and pricing CTA | M17 |
| M01.02 Academy identity | Academy/institute name and uniqueness/format rules | Tenant provisioning |
| M01.03 Subdomain selection | Syntax, preview, availability, reserved names, uniqueness | M18, routing |
| M01.04 Owner profile | Full name, email and identity validation | M02 |
| M01.05 Subject selection | Optional subject dropdown and accepted values | Product configuration |
| M01.06 Credentials | Password policy and confirmation | M02 |
| M01.07 Legal acknowledgement | Terms and privacy links/consent behavior | Legal content |
| M01.08 Plan and trial selection | Selected plan, seat limits, billing period, trial terms | M17 |
| M01.09 Registration submission | Safe submission, duplicate handling, acknowledgement | Email, approval |
| M01.10 Approval and activation | Pending/approved/rejected states and tenant provisioning | M03, M18 |
| M01.11 First owner access | Owner login, dashboard and first-time setup | M02, M03 |
| M01.12 Recovery and resilience | Retry, duplicate submission, network failure, stale availability | Cross-cutting |

## 4. Detailed candidate test cases

All cases below are **design candidates**, not execution results. Case-level priorities are tracked in the Sprint 1 P0/P1 Test-Readiness Matrix; the module's P2 priority is proposed and does not automatically determine every case's risk. Use synthetic academy names, subdomains and test mailboxes only.

### M01.01 — Entry and navigation

| ID | Test case | Preconditions / data | Steps | Expected result / basis | Type |
|---|---|---|---|---|---|
| EVA-TC0001 | Open academy registration directly | Public route available | Navigate to `/create-academy` | Registration page loads and exposes the academy registration form; route is documented in reconnaissance | Positive / UI |
| EVA-TC0002 | Open registration from pricing CTA | Pricing page available; choose a displayed plan | Select a plan and click its registration/proceed CTA | Registration opens; selected plan is carried forward if that handoff is supported. Exact parameter/state mechanism needs confirmation | Integration |
| EVA-TC0003 | Navigate back from registration | Registration page open | Use browser Back, then Forward | Navigation is stable; no accidental registration or duplicate submission occurs | Navigation |
| EVA-TC0004 | Refresh registration form | Form opened, no submission | Refresh the page | Form remains usable; no academy is created merely by refreshing. Whether entered values persist is a product decision to confirm | Resilience |

### M01.02 — Academy identity

| ID | Test case | Preconditions / data | Steps | Expected result / basis | Type |
|---|---|---|---|---|---|
| EVA-TC0005 | Submit with academy name empty | All other fields valid synthetic values; submission permission required | Leave academy name empty; attempt the guarded negative submission | Submission is blocked and a clear validation message identifies the missing field. Required-field rule is documented in source-informed design and EVA-S0022 | Negative |
| EVA-TC0006 | Enter a valid academy name | Synthetic name within any confirmed length limit | Enter the name and move focus away | Name is accepted and retained; allowed characters/length still need authoritative confirmation | Positive |
| EVA-TC0007 | Enter leading/trailing whitespace in academy name | Synthetic value with whitespace | Enter value and inspect normalization and submitted representation | App either trims or rejects whitespace consistently; exact expected normalization needs owner confirmation | Boundary / clarification |
| EVA-TC0008 | Enter very short and very long academy names | Values around documented UI/API limits (limits TBD) | Enter boundary values | Behavior matches a confirmed length rule; do not invent a length threshold | Boundary / clarification |
| EVA-TC0009 | Attempt duplicate academy name | Existing synthetic academy name; duplicate-name rule unknown | Submit a duplicate name in a controlled environment | App follows documented uniqueness policy. Whether display names must be unique is an owner question | Negative / clarification |

### M01.03 — Subdomain selection

| ID | Test case | Preconditions / data | Steps | Expected result / basis | Type |
|---|---|---|---|---|---|
| EVA-TC0010 | Enter valid subdomain | Candidate such as `qa-lab-27` | Enter value and inspect preview | Preview shows the corresponding `.evalytics.in` host; preview behavior exists in current QA page-object/test design | Positive |
| EVA-TC0011 | Reject subdomain shorter than minimum | Candidate below 3 characters | Enter and attempt guarded validation | Rejected according to source-informed 3-character minimum; confirm with product owner/current validation | Boundary |
| EVA-TC0012 | Accept subdomain at minimum length | 3-character alphanumeric candidate | Enter and validate | Accepted if 3-character minimum is confirmed | Boundary |
| EVA-TC0013 | Accept subdomain at maximum length | 60-character valid candidate | Enter and validate | Accepted if 60-character maximum is confirmed | Boundary |
| EVA-TC0014 | Reject subdomain longer than maximum | 61-character candidate | Enter and validate | Rejected according to source-informed 60-character maximum; confirm current product rule | Boundary |
| EVA-TC0015 | Reject uppercase subdomain input | Candidate containing uppercase letters | Enter value and inspect field/preview/error | Input is normalized or rejected consistently; source-informed rule says lowercase only, but exact UI behavior needs confirmation | Negative |
| EVA-TC0016 | Reject spaces and unsupported punctuation | Include space, underscore, dot, or punctuation | Enter each value separately | Invalid characters are rejected or clearly validated; source-informed rule permits lowercase letters, digits and hyphens only | Negative |
| EVA-TC0017 | Reject leading or trailing hyphen | `-qa-lab`, `qa-lab-` | Enter each candidate | Rejected according to source-informed rule that first/last character is alphanumeric | Negative |
| EVA-TC0018 | Check reserved subdomains | Candidate names such as `www`, `admin`, `api`, `mail` | Enter each reserved candidate | Reserved names are refused if the source-informed reserved-name rule is confirmed; obtain authoritative reserved list | Negative / clarification |
| EVA-TC0019 | Check already-used subdomain | Known synthetic subdomain already assigned | Enter the existing value and attempt validation | App prevents duplicate host allocation and explains availability; uniqueness is essential to routing, but exact response is TBD | Negative |
| EVA-TC0020 | Handle concurrent registration for the same subdomain | Two controlled sessions enter the same subdomain while it appears available in both | (1) In Session A, enter the candidate subdomain and confirm it is shown as available. (2) In Session B, enter the same value and confirm it is also shown as available. (3) Submit Session A's Create Academy request first. (4) After A succeeds, submit Session B's Create Academy request. | The availability check does not need to reserve the subdomain. Session A succeeds; Session B is rejected at submission with a clear message that the subdomain is no longer available and another value must be chosen. No more than one academy is allocated the host. Requires a controlled environment and explicit write authorization. | Concurrency / integrity |
| EVA-TC0021 | Verify preview updates and does not mislead | Type, edit, clear and replace a candidate | Observe preview after each change | Preview corresponds to current accepted value and does not display stale or unsafe host text | UI / data |

### M01.04 — Owner profile and subject

| ID | Test case | Preconditions / data | Steps | Expected result / basis | Type |
|---|---|---|---|---|---|
| EVA-TC0022 | Require owner full name | Other fields valid; leave full name blank | Attempt guarded negative submission | Submission is blocked; full name is required per source-informed design | Negative |
| EVA-TC0023 | Validate owner email format | Invalid email strings, then a valid synthetic mailbox | Enter each value and validate | Invalid format is rejected; valid format is accepted. Exact error wording is not prescribed | Negative / positive |
| EVA-TC0024 | Reject email already registered | Existing test mailbox | Attempt registration with same email | Duplicate account/email follows confirmed uniqueness rule; source-informed design says one account per email, needs confirmation | Negative |
| EVA-TC0025 | Select each available subject | Read current dropdown options | Open dropdown and inspect all options; select each one | Available values match approved product configuration. Reconnaissance recorded Chemistry, Physics, Mathematics, Biology, English, History, Geography, Economics, Computer Science and Other; revalidate current list | Functional |
| EVA-TC0026 | Leave optional subject unselected | Subject field left at placeholder | Complete other fields | Form accepts omission if subject remains optional as recorded in reconnaissance; confirm current requirement | Boundary |

### M01.05 — Password and legal acknowledgement

| ID | Test case | Preconditions / data | Steps | Expected result / basis | Type |
|---|---|---|---|---|---|
| EVA-TC0027 | Enforce password minimum length | Password shorter than 8 characters | Enter password and validate | Rejected if source-informed minimum of 8 is confirmed | Negative / boundary |
| EVA-TC0028 | Enforce password complexity | Try no uppercase and no digit separately | Enter candidate password | Rejected if source-informed rule (at least one uppercase and one digit) is confirmed; special-character requirement is not documented | Negative |
| EVA-TC0029 | Require matching confirmation | Password and confirmation differ | Enter values and validate | Submission blocked with a clear mismatch message; explicitly included in EVA-S0022 | Negative |
| EVA-TC0030 | Mask password fields | Form displayed | Inspect password and confirmation fields | Both fields mask typed characters; existing QA test asserts type=password | UI / privacy |
| EVA-TC0031 | Verify legal links | Registration form displayed | Open Terms of Service and Privacy Policy links | Links lead to valid, appropriate legal documents; current automation artifact records placeholders as a known suspected issue, recheck before filing a defect | Functional / accessibility |
| EVA-TC0032 | Verify required legal consent | Consent control behavior unknown | Inspect whether explicit checkbox/consent exists; test submit without it only if present | Required consent behavior matches legal/product requirement; do not assume a checkbox exists | Clarification |

### M01.06 — Plan, trial and registration submission

| ID | Test case | Preconditions / data | Steps | Expected result / basis | Type |
|---|---|---|---|---|---|
| EVA-TC0033 | Verify selected plan carries from pricing | Choose Solo/Academy/Pro on pricing page | Follow CTA to registration and inspect selected plan | Selected plan is retained accurately if this handoff is supported; test idea REC-17 needs browser confirmation | Integration |
| EVA-TC0034 | Verify trial terms and duration | Approved plan/trial rules required | Review plan summary and registration confirmation | Displayed trial duration, included seats and billing terms match approved pricing rules; current master plan mentions a 15-day trial but requires confirmation | Business rule |
| EVA-TC0035 | Verify plan/seat summary consistency | Plan calculator and registration summary available | Change teacher/student counts and compare summary | Counts and totals remain consistent with pricing rules; exact limits and formula must be sourced from M17 | Integration / calculation |
| EVA-TC0036 | Block submission with required fields missing | One required field omitted per run | Attempt guarded negative submission | No academy is created; field-level feedback is shown. Required fields are listed in source-informed design | Negative |
| EVA-TC0037 | Accept a valid registration request | All values valid; dedicated test mailbox; explicit write approval and cleanup plan | Submit once | User receives a clear registration acknowledgement; current QA test expects a “Registration Received” state, but current UI wording must be revalidated | Positive / write |
| EVA-TC0038 | Handle duplicate submit / double click | Valid request staged; write approval | Submit once and rapidly repeat only if safe and approved | No duplicate academy, duplicate owner, or inconsistent state is created; exact idempotency behavior to verify | Resilience / write |
| EVA-TC0039 | Handle network interruption during submission | Controlled test environment | Interrupt connection during request, then restore and inspect status | User is told whether submission succeeded; retry does not create duplicate records. Requires safe environment | Resilience / write |
| EVA-TC0040 | Handle duplicate owner email | Existing controlled account | Submit registration with the same email | App rejects or routes to an existing-account recovery path according to confirmed rule; source-informed design says one account per email | Negative / write |

### M01.07 — Approval, activation and first-time owner onboarding

| ID | Test case | Preconditions / data | Steps | Expected result / basis | Type |
|---|---|---|---|---|---|
| EVA-TC0042 | Verify pending academy state and owner approval notification (includes former TC0041 coverage) | Synthetic academy registration completed; approved owner/admin view; dedicated owner test mailbox; authorized approver | (1) Verify through the approved owner/admin view that the academy remains Pending Approval and inactive before approval. (2) Confirm the owner-facing application does not display the internal Pending Approval state. (3) Confirm the owner cannot access the authenticated academy dashboard before approval. (4) Have an authorized approver approve the academy. (5) Inspect the owner's mailbox for the approval email and follow its academy access information. | Before approval, the academy remains internally Pending Approval/inactive; the owner does not see that internal state in the application and cannot access the authenticated dashboard. On approval, the owner receives an email confirming approval and providing the correct academy access information. No initial registration-submitted email is expected based on the QA owner's clarification. Verify recipient, sender, subject, content and that no password or secret is disclosed. Requires an approved environment, dedicated mailbox and explicit authorization for registration/approval writes. | Workflow / email integration |
| EVA-TC0043 | Verify approval activates academy | Pending synthetic academy; authorized approver | Authorized approver approves the pending academy | Academy becomes active; its assigned subdomain resolves to the correct tenant; the owner can subsequently sign in to that academy. Approval must not change the academy's tenant association or assigned subdomain. | Workflow / integration |
| EVA-TC0044 | Verify rejection behavior — Out of Scope, Pending Product Requirements | Rejection workflow requirements are not defined | No execution in the current testing scope | **Out of Scope — Pending Product Requirements.** Do not infer expected behavior for the rejected academy's subdomain, owner sign-in/account state, status display or notifications. Retain the candidate for reconsideration after the product owner defines the rejection workflow. | Out of scope / clarification |
| EVA-TC0045 | Verify successful first owner login after academy approval | Approved academy; correct owner registration credentials | Open the approved academy host and sign in with the owner's valid registration credentials | Login succeeds and establishes the owner session in the correct approved academy. The owner must not be associated with another academy. Dashboard landing is verified separately in EVA-TC0047. | End-to-end / authentication |
| EVA-TC0046 | Verify public landing-page access but deny authenticated access for an unapproved academy | Pending synthetic academy with registered owner credentials; controlled test account | (1) Open the pending academy's host. (2) Confirm the public landing page loads. (3) Select Sign In and confirm the sign-in page loads. (4) Enter the registered username/password. (5) Attempt direct navigation to the academy dashboard and other protected routes without a valid authenticated session. | Public landing page and sign-in page remain accessible. Login is rejected with the application's invalid login/password message. The user is not authenticated and cannot reach the dashboard or protected academy resources; direct protected-route navigation does not bypass the restriction. Do not expose credentials or sensitive account details in the error. | Security / workflow |
| EVA-TC0047 | Verify owner lands on the approved academy dashboard | Approved academy; owner has successfully signed in | Complete the owner's first successful login after approval | The owner lands on the Dashboard of the academy they registered and that was approved. The dashboard must belong to the correct academy. Do not assume an additional setup checklist or onboarding wizard. | End-to-end / UI |
| EVA-TC0048 | Verify academy data isolation after provisioning | Two tester-controlled synthetic academies, separate approval | Create/use both controlled tenants and compare host/data context | Each host and owner session maps to its own tenant; detailed cross-tenant probes are governed under M18 and require explicit scope | Integration / security |
| EVA-TC0049 | Verify owner login failure handling and password recovery after academy approval | Approved academy; owner account; controlled test mailbox and recovery channel | (1) Verify invalid credentials are rejected. (2) For a controlled owner account unable to authenticate with its correct registration credentials, use the normal password-reset/recovery flow. (3) Complete recovery using the controlled mailbox and sign in with the recovered credentials. | Invalid credentials are rejected without exposing sensitive account information. An approved owner who cannot sign in using the correct registration credentials can recover access through the normal password-reset/recovery process; no new academy registration or repeat approval is required. Recovery preserves the owner's association with the already-approved academy, and successful sign-in reaches that academy. If correct credentials fail before recovery, record that as a defect. Requires an approved environment, controlled mailbox and authorization for account/recovery writes. | Negative / recovery / end-to-end |

**Case ID disposition:** EVA-TC0041 is merged into EVA-TC0042; its pending-state coverage is retained in the consolidated test case and it is no longer a separate test row.

## 5. Existing automation candidates

The repository already contains a page object and form tests under `automation/ui/pages/create_academy_page.py` and `automation/ui/tests/test_create_academy_form.py`.

Potential automation candidates after review:
- Read-only field/label presence, password masking and subject-list checks.
- Subdomain preview behavior.
- Invalid form submissions only after the required written approval and guarded test-data controls.
- Pricing-to-registration plan handoff after the business rules are confirmed.

Do not enable or run submission tests merely because code exists. The existing test suite deliberately gates writes behind `EVA_ALLOW_FORM_SUBMIT=1` and a test email.

## 6. Open questions / decisions required

| ID | Question | Why it matters | Suggested source / owner |
|---|---|---|---|
| M01-Q01 | Is academy display name unique? What are its min/max lengths and allowed characters? | Prevents invented validation expectations | Product owner |
| M01-Q02 | Confirm subdomain rule: 3–60 chars, lowercase alphanumeric and hyphen, alphanumeric at both ends? | Exact boundary test oracle | Product owner / current requirements |
| M01-Q03 | What is the authoritative reserved-subdomain list? | Prevents collisions with system routes | Application owner |
| M01-Q04 | Is subdomain availability checked live? Can a value be reserved before final submit? | Race and stale-availability behavior | Product owner |
| M01-Q05 | Confirm password rule and whether special characters are required | Credential test coverage | Product owner |
| M01-Q06 | Is subject optional? Is the list exactly the ten values in reconnaissance? | Form validation and data model | Product owner |
| M01-Q07 | Is email globally unique across all academies or unique per tenant? | Identity and multi-tenant behavior | Product owner |
| M01-Q08 | What exact states exist between registration, approval and activation? Who approves? | End-to-end onboarding | Application owner |
| M01-Q09 | Confirm the approval email template, sender, subject, content and academy access information; confirm whether any other owner notifications are sent. The owner receives an email when the academy is approved and does not see the internal pending state in the application. | Email assertions and mailbox setup | Application owner |
| M01-Q10 | Is the trial 15 days for every plan? What seats/features are included? | Pricing and trial assertions | Product owner |
| M01-Q11 | What happens if an academy is rejected, remains pending, or approval exceeds the advertised 24 hours? Rejection behavior is currently Out of Scope pending product requirements. | Recovery and support behavior | Product owner |
| M01-Q12 | What is the expected first-login experience and required setup checklist? | Define onboarding completion | Product owner |
| M01-Q13 | Which environment and test tenants may be used for form submissions and approval tests? | Avoid unintended live tenant creation | Application owner; authorization record |

## 7. Coverage and readiness

- **Identified subfeatures:** 12
- **Candidate test cases:** 48 (TC0041 coverage consolidated into TC0042; new TC0049 added)
- **Execution status:** Not run; this is a design inventory.
- **Case-level priorities:** Tracked in the Sprint 1 P0/P1 Test-Readiness Matrix; M01 review decisions are recorded there.
- **Ready for execution:** None declared by this document.
- **Main blocker to final expected results:** owner confirmation of registration, validation, approval, plan and activation rules.
- **Related work:** EVA-S0006 (owner flow), EVA-S0022 (form validation tests), M17 (pricing), M02 (authentication), M03 (roles/approvals), M18 (tenant isolation).

## 8. Review checklist

- [ ] Verify each source-derived rule against current approved requirements.
- [ ] Confirm field labels and subject options against current SUT version.
- [ ] Resolve M01-Q01 through M01-Q13 or mark them explicitly accepted as open.
- [ ] Review case-level risk priorities.
- [ ] Identify safe test data and test mailbox.
- [ ] Confirm the applicable authorization scope before any write or approval test.
- [ ] Review automation candidates and existing guardrails.
