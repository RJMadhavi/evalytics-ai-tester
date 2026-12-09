# Sprint 1 notes

Use this file as the work log for S01. Add one entry at the end of each work session. Keep entries factual and link evidence where possible.

Do not record credentials, real student information, private owner correspondence or sensitive security findings here.

## Work-session template

Copy this block for each session:

```text
## YYYY-MM-DD
Done:
Blocked:
Next:
Hours spent this session:
Estimated work remaining (hours):
Evidence:
```

## Sprint 1 documentation update — 2026-12-06

Done: Sprint 0 closeout documentation was merged to main. The sprint owner confirmed that Sprint 1 is already underway and that its schedule is 2026-11-28 through 2026-12-07. The owner also agreed to use approximately 23 h available capacity and approximately 20 h committed effort. Sprint 1 tracking-file setup is being documented in a separate pull request.

Blocked / planning questions:
- Schedule, capacity and commitment are resolved by the sprint owner: 2026-11-28 to 2026-12-07, approximately 23 h available and 20 h committed.
- Work-item IDs remain placeholders (EVA-S____, EVA-SP____, EVA-T____); no matching Sprint 1 work items are confirmed in this plan.
- The intended sprint theme remains to be confirmed.
- Sprint 0 carryovers need to be considered during Sprint 1 selection.

Next: reconcile the theme, selected work-item IDs and Sprint 0 carryovers. Add historical work-session details only where reliable records exist.

Hours spent this session: Not recorded.
Estimated work remaining (hours): Not established.
Evidence: sprints/sprint-01/plan.md; Sprint 0 closeout PR #27.

## Work Log — Sprint 1 - 2026-12-06

### 1. Master Test Inventory

**Status: Completed**

- Consolidated 217 candidate test cases into a feature-based Excel workbook.
- Organized the cases by feature, with a separate tab for each in-scope feature.
- Added a summary tab and an explanation of the master inventory approach.
- Reviewed and merged PR #29.
- The inventory represents proposed test coverage; it does not indicate that the cases have been executed.

### 2. P0/P1 Test-Readiness Matrix

**Status: Reviewed and merged; baseline accepted**

- Created the Sprint 1 P0/P1 Test-Readiness Matrix covering all 217 candidate test cases.
- Added proposed P0, P1, P2 and P3 classifications.
- Documented readiness gates, execution constraints and known blockers.
- Identified an initial shortlist of 140 proposed P0/P1 cases.
- Created PR #30; the QA owner reviewed and merged it. The matrix is accepted as the Sprint 1 baseline.

### 3. M01 — Academy Creation and Onboarding Review

**Status: In progress**

- Began reviewing the 48 candidate test cases under M01.
- Reviewed the proposed priority classifications and discussed their risk implications.
- User review decisions recorded during discussion:
  - EVA-TC0042 — P0; pending-state and owner approval-email coverage consolidated from TC0041.
  - EVA-TC0048 — P0; academy data isolation.
  - EVA-TC0046 — P1; public landing page and sign-in page remain available, but authentication for the pending academy is denied with the invalid login/password message and protected academy resources remain inaccessible.
  - Additional approved M01 priorities and expected-result clarifications are recorded in the consolidated M01 review-decision entry below.
- TC0046's test description and expected results were refined based on the QA owner's workflow clarification.
- M01 case-by-case review decisions are complete for the cases listed in the M01 review-decision entry below. The consolidated documentation update is being added to PR #31.
- No M01 test cases have been executed.

### 4. Outstanding Work

- Publish the completed M01 review decisions through PR #31 and obtain the QA owner's final review.
- Review the remaining feature modules.
- Incorporate approved decisions into the P0/P1 matrix.
- Reconcile Sprint 1 capacity, commitment, theme and work-item references.
- Select the first execution subset.
- Resolve authorization and environment readiness requirements.

### 5. Execution and Authorization Status

- Test execution results recorded: 0.
- Execution-ready cases: 0, according to the current matrix.
- Live testing remains subject to written authorization and the applicable environment and safety requirements.
- No application repository modifications have been made or authorized.

### 6. Next Planned Activity

Review the consolidated M01 documentation in PR #31; after it is accepted, proceed to M02, M03 and M18.


## M01 review decisions — consolidated for PR #31 — 2026-12-07

The QA owner reviewed the M01 cases in discussion. The following decisions are reflected in the feature inventory and readiness matrix; all remain design-only and unexecuted.

- EVA-TC0020 — P1: both sessions may see a subdomain as available; the conflict is detected when the second Create Academy submission occurs. The first submission succeeds; the second receives a clear no-longer-available message. At most one academy receives the host.
- EVA-TC0042 — P0: consolidated EVA-TC0041 pending-state coverage and EVA-TC0042 notification coverage. The academy remains internally Pending Approval and inactive; the owner does not see that internal state and cannot access the authenticated dashboard before approval. When approved, the owner receives an email confirming approval and providing the correct academy access information. TC0041 is merged into TC0042, not deleted as coverage.
- EVA-TC0043 — P1: an authorized approval activates the academy, and its assigned subdomain continues to resolve to the correct tenant; the owner can then sign in.
- EVA-TC0044 — Out of Scope, Pending Product Requirements: rejection workflow behavior is undefined. No rejection behavior is assumed or executed; retain the candidate for future reconsideration.
- EVA-TC0045 — P1: successful first owner login after approval establishes the owner session in the correct academy.
- EVA-TC0046 — P1: public landing page and sign-in page remain accessible for a pending academy, but authentication and protected-resource access are denied.
- EVA-TC0047 — P1: after successful first login, the owner lands on the Dashboard of their own approved academy. No unconfirmed setup checklist is assumed.
- EVA-TC0048 — P0: academy data isolation after provisioning.
- EVA-TC0049 — new candidate, P1: invalid credentials are rejected; normal password recovery restores an approved owner's access without another registration or approval and preserves the academy association.

The M01 candidate count remains 48: TC0041's coverage is consolidated into TC0042, and the new TC0049 is added as a replacement candidate. The overall master inventory remains 217 candidates. Four existing M01 cases (TC0020, TC0043, TC0045 and TC0047) move from proposed P2 to owner-reviewed P1; TC0049 is added as P1, while TC0041 is no longer a separate row. TC0044 remains in the inventory but is excluded from current scope pending product requirements. The matrix therefore records 216 prioritized candidates plus one out-of-scope candidate; the P0/P1 shortlist contains 146 cases.

No test execution occurred. Registration, approval and password-recovery tests remain subject to written authorization, approved environment, controlled test data and mailbox, and the applicable safety gates. No application repository changes were made.


## Work session — 2026-12-07 (yesterday)

**Done**
- Completed the M01 case-by-case review decisions and consolidated the approved changes for M01.
- PR #31, covering M01 inventory, Sprint 1 readiness-matrix and review-note updates, was approved and merged.
- Confirmed the feature-by-feature PR approach: M02 is to be documented in its own review PR to preserve traceability.
- Continued M02 authentication/session review, including owner login, teacher/student login context, login validation, remember-me, session expiry and logout observations.

**Blocked / not completed**
- M02 documentation had not yet been updated in GitHub.
- No formal test execution was performed; authorization and execution gates remain applicable.
- M02 priorities and remaining expected-result decisions were still under review.

**Next**
- Continue M02 review, document evidence-backed observations, and prepare a dedicated M02 review PR after authorization.

Hours spent this session: Not recorded.
Estimated work remaining (hours): Not established.
Evidence: PR #31; `docs/test-inventory/features/M02_authentication_session.md` review discussion.

## Post-sprint follow-up — 2026-12-08

**Done**
- Continued Sprint 1 M02 review after the planned 2026-12-07 sprint end; refined TC0101–TC0109 using owner-provided product observations.
- Recorded dynamic owner-dashboard expectations and clarified that an academy owner may also act as a teacher while retaining owner capabilities.
- Clarified that teacher-only accounts can register using the Teacher role and subsequently log in with their own credentials; exact teacher permissions/approval requirements remain open.
- Recorded student login context and distinguished student account-creation/joining routes from the login test itself.
- Captured exact login validation and authentication messages for TC0104–TC0106.
- Recorded the advertised `Keep me logged in for 30 days` option while leaving actual browser-restart persistence unverified.
- Documented reported idle-session expiry behavior and the repeated credential-submission observation; configured timeout remains unknown.
- Documented logout/browser-Back behavior and linked the observation to QA Issue #32. The defect is assessed P2 because protected navigation redirects to sign-in even though previously rendered dashboard counts remain visible.
- Reviewed TC0110 password-reset request behavior: reset page, confirmation copy, advertised one-hour expiry, registered-email receipt, and reported invalidation of older links after a newer request.
- Recovered the Set New Password form observations for TC0111, including field labels, minimum-length and mismatch messages, and the reported acceptance of the existing password.
- Approved and merged PR #33, establishing the QA defect-reporting and verification workflow; Issue #32 is the first tracked M02 defect.

**Blocked / not completed**
- The exact user-facing message/page for an invalidated or expired reset link is not confirmed in the available review record. Do not use an assumed message as an expected result.
- Backend enforcement of the advertised one-hour reset-link expiry is not verified.
- The password-history/reuse policy is not established; existing-password acceptance is recorded as an observation requiring product-owner clarification, not yet as a confirmed defect.
- Original password-reset email sender, subject and full body remain unconfirmed.
- M02 case-priority decisions for TC0102, TC0103, TC0109, TC0110 and TC0111 require final review/approval as applicable.
- No formal test execution was performed. `AUTHORIZATION.md` remains Draft; no live test authorization is implied by these review notes.

**Next**
- Complete M02 expected-result and priority review, resolve remaining questions where possible, then prepare a separate M02 PR for owner review.
- Update the readiness matrix and this work log together with the M02 feature inventory.
- Keep all application-repository activity read-only.

Hours spent this session: Not recorded.
Estimated work remaining (hours): Not established.
Evidence: QA Issue #32; PR #33; M02 review discussion; current M02 inventory and Sprint 1 readiness matrix.
