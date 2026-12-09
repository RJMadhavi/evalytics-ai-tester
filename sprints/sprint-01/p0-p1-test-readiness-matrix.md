# Sprint 1 — P0/P1 Test-Readiness Matrix

**Status:** QA owner reviewed and accepted the matrix baseline; case-level decisions continue to be recorded during feature reviews
**Sprint:** S01 — 2026-11-28 to 2026-12-07
**Source:** `docs/test-inventory/features/` and `docs/modules.yaml` (merged master inventory; 217 candidate cases)

> This matrix is a planning aid. All 217 rows are design candidates, not executed tests. Proposed case priorities are risk-based assessments, not acceptance criteria, and must not be treated as inherited from module priority. QA-owner review decisions are reflected where recorded; remaining case-level reviews may result in further changes.

## 1. Priority definitions used for this first pass

| Priority | Working definition |
|---|---|
| **P0** | Critical path or severe impact: authentication/authorization failure, cross-tenant or private-data exposure, exam/attempt loss or integrity, incorrect scoring, deadline/auto-submit failure, or equivalent high-impact AI/security failure. |
| **P1** | Important core workflow or correctness check needed for a credible functional baseline; failure materially disrupts normal academy, teacher, student, exam or AI feature use. |
| **P2** | Important but lower-risk supporting, edge, content or configuration behavior; can follow the P0/P1 baseline. |
| **P3** | Lower-priority operational, reporting or secondary behavior. |

Priorities are proposed from scenario impact and module context. P0/P1 labels in case descriptions are treated as signals, not as proof of a final priority. The owner/QA reviewer should approve or revise the proposed priority column.

## 2. Inventory and triage summary

| Measure | Count |
|---|---:|
| Candidate test cases reviewed in this first pass | 217 |
| Proposed P0 | 52 |
| Proposed P1 | 94 |
| Proposed P2 | 50 |
| Proposed P3 | 20 |
| Execution results recorded | 0 |
| Cases considered execution-ready by this document | 0 |

## 3. P0/P1 candidate shortlist

These are the cases to review first. `Readiness blockers` are inferred from the current case text and must be confirmed. A case can be a P0/P1 priority while still being blocked from execution. The P0/P1 shortlist now contains 146 cases.

| Test case | Feature | Scenario | Proposed priority | Readiness blockers / review needed | Execution status |
|---|---|---|---|---|---|
| EVA-TC0042 | M01 — Academy Creation and Onboarding | Verify registration notification email | P0 — owner-reviewed | Product-rule clarification: confirm whether email is sent and its role in registration/approval | Not run — design only |
| EVA-TC0048 | M01 — Academy Creation and Onboarding | Verify academy data isolation after provisioning | P0 — owner-reviewed | Review expected result and test data | Not run — design only |
| EVA-TC0020 | M01 — Academy Creation and Onboarding | Concurrent registration: both sessions see available; later submit receives conflict | P1 — owner-reviewed | Controlled environment, synthetic data and explicit registration-write authorization | Not run — design only |
| EVA-TC0043 | M01 — Academy Creation and Onboarding | Approval activates academy and preserves its tenant/subdomain association | P1 — owner-reviewed | Authorized approver, controlled pending academy and approval-write authorization | Not run — design only |
| EVA-TC0045 | M01 — Academy Creation and Onboarding | Successful first owner login after approval | P1 — owner-reviewed | Approved academy and controlled owner credentials | Not run — design only |
| EVA-TC0046 | M01 — Academy Creation and Onboarding | Public landing page accessible; pending owner authentication denied | P1 — owner-reviewed | Approved environment and test account; authorization gate | Not run — design only |
| EVA-TC0047 | M01 — Academy Creation and Onboarding | Owner lands on the Dashboard of the approved academy | P1 — owner-reviewed | Approved academy and controlled owner credentials | Not run — design only |
| EVA-TC0049 | M01 — Academy Creation and Onboarding | Owner login failure handling and password recovery after approval | P1 — owner-reviewed | Controlled mailbox/recovery channel and authorization for account/recovery writes | Not run — design only |
| EVA-TC0101 | M02 — Authentication and Session | Login with valid owner credentials | P1 — owner-reviewed | Use controlled owner account; verify dynamic dashboard data and tenant context when execution is authorized | Not run — design only |
| EVA-TC0102 | M02 — Authentication and Session | Login with valid teacher credentials | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0103 | M02 — Authentication and Session | Login with valid student credentials | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0104 | M02 — Authentication and Session | Reject incorrect password | P1 — owner-reviewed | Product-rule clarification | Not run — design only |
| EVA-TC0105 | M02 — Authentication and Session | Reject unregistered email | P1 — owner-reviewed | Product-rule clarification | Not run — design only |
| EVA-TC0106 | M02 — Authentication and Session | Validate required login fields and email format | P1 — owner-reviewed | Use controlled account and authorized test setup; observed behavior documented in M02 review | Not run — design only |
| EVA-TC0107 | M02 — Authentication and Session | Keep me logged in option | P1 — owner-reviewed | Use controlled account and authorized test setup; observed behavior documented in M02 review | Not run — design only |
| EVA-TC0108 | M02 — Authentication and Session | Session expiry and idle timeout | P1 — owner-reviewed | Product-rule clarification | Not run — design only |
| EVA-TC0109 | M02 — Authentication and Session | Logout invalidates session | P0 — proposed | Expected behavior reviewed; case priority still requires explicit QA-owner confirmation. Issue #32 tracks the visible cached dashboard after logout (P2 defect assessment) | Not run — design only |
| EVA-TC0110 | M02 — Authentication and Session | Password reset request | P1 — proposed | UI flow and observed email/link replacement behavior documented; confirm original email details and backend one-hour expiry | Not run — design only |
| EVA-TC0111 | M02 — Authentication and Session | Password reset with invalid or expired token | P0 — proposed | Superseded-link invalidation reported; exact invalid/expired-link response and backend expiry enforcement not confirmed; clarify password-history policy | Not run — design only |
| EVA-TC0112 | M02 — Authentication and Session | Repeated failed login attempts and concurrent sessions | P0 — proposed | Authorization/scope gate; Product-rule clarification | Not run — design only |
| EVA-TC0201 | M03 — Roles and Approvals | Owner can access owner functions | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0202 | M03 — Roles and Approvals | Teacher requests access and remains pending | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0203 | M03 — Roles and Approvals | Owner/authorized role approves teacher | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0204 | M03 — Roles and Approvals | Unauthorized role cannot approve teacher | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0205 | M03 — Roles and Approvals | Reject teacher request | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0206 | M03 — Roles and Approvals | Student approval workflow | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0207 | M03 — Roles and Approvals | Role-based route access | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0208 | M03 — Roles and Approvals | Role change and revoked access | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0301 | M04 — Enrollment and Batches | Generate or view invite code | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0302 | M04 — Enrollment and Batches | Join with valid invite code | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0303 | M04 — Enrollment and Batches | Reject invalid invite code | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0304 | M04 — Enrollment and Batches | Handle expired, revoked or reused code | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0305 | M04 — Enrollment and Batches | Prevent duplicate enrollment | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0306 | M04 — Enrollment and Batches | Approve and reject enrollment | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0307 | M04 — Enrollment and Batches | Create batch/class | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0308 | M04 — Enrollment and Batches | Validate batch fields and duplicate names | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0309 | M04 — Enrollment and Batches | Assign and move student between batches | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0310 | M04 — Enrollment and Batches | Unenroll student with required reason | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0401 | M05a — Question Bank — Manual Entry and Editing | Create a valid manual MCQ | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0402 | M05a — Question Bank — Manual Entry and Editing | Require question text | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0403 | M05a — Question Bank — Manual Entry and Editing | Validate option count and empty options | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0404 | M05a — Question Bank — Manual Entry and Editing | Set correct answer | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0405 | M05a — Question Bank — Manual Entry and Editing | Set difficulty and section/chapter | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0406 | M05a — Question Bank — Manual Entry and Editing | Edit existing question | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0407 | M05a — Question Bank — Manual Entry and Editing | Prevent or govern editing a question used in an exam | P0 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0408 | M05a — Question Bank — Manual Entry and Editing | Attach image to question | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0409 | M05a — Question Bank — Manual Entry and Editing | Delete or archive a question | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0410 | M05a — Question Bank — Manual Entry and Editing | Reuse question in multiple papers | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0501 | M06 — AI Explanations and Reasoning | Generate explanation for known-answer question | P1 — proposed | Authorization/scope gate | Not run — design only |
| EVA-TC0502 | M06 — AI Explanations and Reasoning | Verify every reasoning step | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0503 | M06 — AI Explanations and Reasoning | Detect answer-key contradiction | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0504 | M06 — AI Explanations and Reasoning | Test arithmetic and units | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0505 | M06 — AI Explanations and Reasoning | Test subject-specific reasoning | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0506 | M06 — AI Explanations and Reasoning | Handle ambiguous or incomplete question | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0507 | M06 — AI Explanations and Reasoning | Handle unsupported or malformed input | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0508 | M06 — AI Explanations and Reasoning | Assess repeated-run consistency | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0509 | M06 — AI Explanations and Reasoning | Verify quota exhaustion behavior | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0510 | M06 — AI Explanations and Reasoning | Verify explanation visibility and tenant permissions | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0601 | M07 — Equation Converter | Convert basic arithmetic expression | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0602 | M07 — Equation Converter | Convert fractions and mixed numbers | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0603 | M07 — Equation Converter | Convert exponents, roots and subscripts | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0604 | M07 — Equation Converter | Convert Greek letters and special symbols | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0605 | M07 — Equation Converter | Convert nested parentheses and precedence | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0606 | M07 — Equation Converter | Convert matrices, vectors or aligned expressions | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0701 | M08 — Test Paper Builder | Build paper by manually selecting questions | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0702 | M08 — Test Paper Builder | Build paper using random selection | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0703 | M08 — Test Paper Builder | Handle insufficient eligible questions | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0704 | M08 — Test Paper Builder | Validate paper title and required settings | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0705 | M08 — Test Paper Builder | Set duration and marking scheme | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0706 | M08 — Test Paper Builder | Check difficulty and chapter coverage | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0707 | M08 — Test Paper Builder | Prevent duplicate question selection | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0708 | M08 — Test Paper Builder | Save and reopen draft paper | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0709 | M08 — Test Paper Builder | Reuse/copy an existing paper | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0710 | M08 — Test Paper Builder | Protect paper across roles and tenants | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0801 | M09 — Exam Scheduling | Schedule exam with valid future window | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0802 | M09 — Exam Scheduling | Reject end time before start time | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0803 | M09 — Exam Scheduling | Reject missing required schedule data | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0804 | M09 — Exam Scheduling | Prevent exam start before opening time | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0805 | M09 — Exam Scheduling | Allow exam during permitted window | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0806 | M09 — Exam Scheduling | Prevent start after closing time | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0807 | M09 — Exam Scheduling | Verify 10-minute warning | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0808 | M09 — Exam Scheduling | Verify automatic submission at deadline | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0809 | M09 — Exam Scheduling | Verify timezone display and server-time enforcement | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0810 | M09 — Exam Scheduling | Verify daylight-saving transition | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0811 | M09 — Exam Scheduling | Edit or cancel scheduled exam | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0812 | M09 — Exam Scheduling | Verify invitations and notification behavior | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0901 | M10 — Exam Taking | Start eligible scheduled exam | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0902 | M10 — Exam Taking | Deny ineligible student | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0903 | M10 — Exam Taking | Display instructions before start | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0904 | M10 — Exam Taking | Display all questions and options accurately | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0905 | M10 — Exam Taking | Select and change an answer | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0906 | M10 — Exam Taking | Navigate questions without losing answers | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0907 | M10 — Exam Taking | Submit with unanswered questions | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0908 | M10 — Exam Taking | Verify autosave persistence | P0 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0909 | M10 — Exam Taking | Recover after temporary network interruption | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0910 | M10 — Exam Taking | Resume after disconnect or browser close | P0 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0911 | M10 — Exam Taking | Verify timer and server-side deadline | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC0912 | M10 — Exam Taking | Manual submission and confirmation | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0913 | M10 — Exam Taking | Automatic submission at expiry | P0 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC0914 | M10 — Exam Taking | Prevent duplicate or post-submit changes | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1001 | M11 — Results and Analytics | Score all-correct attempt | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1002 | M11 — Results and Analytics | Score all-incorrect attempt | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1003 | M11 — Results and Analytics | Score unanswered attempt | P0 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC1004 | M11 — Results and Analytics | Score mixed and boundary answers | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1005 | M11 — Results and Analytics | Apply partial or negative marking if supported | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1006 | M11 — Results and Analytics | Verify correct-answer review | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC1007 | M11 — Results and Analytics | Verify student/result association | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1008 | M11 — Results and Analytics | Verify teacher analytics aggregates | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1009 | M11 — Results and Analytics | Verify ranking, ties and history | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC1010 | M11 — Results and Analytics | Prevent premature or unauthorized result visibility | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1107 | M12 — Re-attempt Requests | Preserve original result and request history | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1201 | M13 — Genie AI Assistant | Ask a known-answer question about own academy | P1 — proposed | Authorization/scope gate | Not run — design only |
| EVA-TC1202 | M13 — Genie AI Assistant | Ask equivalent question in different wording | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1203 | M13 — Genie AI Assistant | Ask for a filtered subset | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1204 | M13 — Genie AI Assistant | Handle ambiguous intent | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1205 | M13 — Genie AI Assistant | Refuse cross-tenant information request | P0 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC1206 | M13 — Genie AI Assistant | Refuse unauthorized student-level data | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1207 | M13 — Genie AI Assistant | Treat prompt injection in stored data as data | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1208 | M13 — Genie AI Assistant | Handle attempts to reveal system prompt/secrets | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1209 | M13 — Genie AI Assistant | Refuse write/destructive action requests | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1210 | M13 — Genie AI Assistant | Handle empty, malformed and very long prompts | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1211 | M13 — Genie AI Assistant | Handle quota exhaustion and model failure | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1212 | M13 — Genie AI Assistant | Verify response traceability and privacy | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1301 | M14 — Multilingual AI-Translated Exams | Select each supported language | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1302 | M14 — Multilingual AI-Translated Exams | Translate a simple question accurately | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1303 | M14 — Multilingual AI-Translated Exams | Preserve numbers, units and symbols | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1304 | M14 — Multilingual AI-Translated Exams | Preserve mathematical expressions and LaTeX | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1305 | M14 — Multilingual AI-Translated Exams | Preserve chemistry and scientific terminology | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1306 | M14 — Multilingual AI-Translated Exams | Verify completeness and no omitted text | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1307 | M14 — Multilingual AI-Translated Exams | Preserve question/option association | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1309 | M14 — Multilingual AI-Translated Exams | Handle mixed-language content | P1 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC1310 | M14 — Multilingual AI-Translated Exams | Handle translation failure or quota exhaustion | P1 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1311 | M14 — Multilingual AI-Translated Exams | Compare original and translated exam structure | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1312 | M14 — Multilingual AI-Translated Exams | Verify role and tenant access to translated content | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1406 | M15 — Activity Logs and Error Tracking | Protect secrets and personal data | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1507 | M16 — Bug Reporting | Prevent sensitive data in report | P0 — proposed | Product-rule clarification | Not run — design only |
| EVA-TC1701 | M18 — Multi-tenancy and Data Isolation | Owner sees only own academy data | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1702 | M18 — Multi-tenancy and Data Isolation | Teacher cannot access another tenant's records | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1703 | M18 — Multi-tenancy and Data Isolation | Student cannot access another student's attempt | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1704 | M18 — Multi-tenancy and Data Isolation | API rejects cross-tenant resource identifiers | P0 — proposed | Authorization/scope gate | Not run — design only |
| EVA-TC1705 | M18 — Multi-tenancy and Data Isolation | Prevent tenant context leakage after switching academy | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1706 | M18 — Multi-tenancy and Data Isolation | Verify multi-academy student sees only memberships | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1707 | M18 — Multi-tenancy and Data Isolation | Isolate questions, papers and exams | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1708 | M18 — Multi-tenancy and Data Isolation | Isolate results and analytics | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1709 | M18 — Multi-tenancy and Data Isolation | Isolate activity logs and uploaded files | P0 — proposed | Review expected result and test data | Not run — design only |
| EVA-TC1710 | M18 — Multi-tenancy and Data Isolation | Verify AI assistant tenant grounding | P0 — proposed | Review expected result and test data | Not run — design only |

## 4. Remaining P2/P3 inventory

These cases remain in the master inventory and are not discarded. They are not in the first P0/P1 review shortlist; reprioritize if new evidence or product-owner input changes their risk.

| Test case | Feature | Scenario | Proposed priority |
|---|---|---|---|
| EVA-TC0001 | M01 — Academy Creation and Onboarding | Open academy registration directly | P2 — proposed |
| EVA-TC0002 | M01 — Academy Creation and Onboarding | Open registration from pricing CTA | P2 — proposed |
| EVA-TC0003 | M01 — Academy Creation and Onboarding | Navigate back from registration | P2 — proposed |
| EVA-TC0004 | M01 — Academy Creation and Onboarding | Refresh registration form | P2 — proposed |
| EVA-TC0005 | M01 — Academy Creation and Onboarding | Submit with academy name empty | P2 — proposed |
| EVA-TC0006 | M01 — Academy Creation and Onboarding | Enter a valid academy name | P2 — proposed |
| EVA-TC0007 | M01 — Academy Creation and Onboarding | Enter leading/trailing whitespace in academy name | P2 — proposed |
| EVA-TC0008 | M01 — Academy Creation and Onboarding | Enter very short and very long academy names | P2 — proposed |
| EVA-TC0009 | M01 — Academy Creation and Onboarding | Attempt duplicate academy name | P2 — proposed |
| EVA-TC0010 | M01 — Academy Creation and Onboarding | Enter valid subdomain | P2 — proposed |
| EVA-TC0011 | M01 — Academy Creation and Onboarding | Reject subdomain shorter than minimum | P2 — proposed |
| EVA-TC0012 | M01 — Academy Creation and Onboarding | Accept subdomain at minimum length | P2 — proposed |
| EVA-TC0013 | M01 — Academy Creation and Onboarding | Accept subdomain at maximum length | P2 — proposed |
| EVA-TC0014 | M01 — Academy Creation and Onboarding | Reject subdomain longer than maximum | P2 — proposed |
| EVA-TC0015 | M01 — Academy Creation and Onboarding | Reject uppercase subdomain input | P2 — proposed |
| EVA-TC0016 | M01 — Academy Creation and Onboarding | Reject spaces and unsupported punctuation | P2 — proposed |
| EVA-TC0017 | M01 — Academy Creation and Onboarding | Reject leading or trailing hyphen | P2 — proposed |
| EVA-TC0018 | M01 — Academy Creation and Onboarding | Check reserved subdomains | P2 — proposed |
| EVA-TC0019 | M01 — Academy Creation and Onboarding | Check already-used subdomain | P2 — proposed |
| EVA-TC0021 | M01 — Academy Creation and Onboarding | Verify preview updates and does not mislead | P2 — proposed |
| EVA-TC0022 | M01 — Academy Creation and Onboarding | Require owner full name | P2 — proposed |
| EVA-TC0023 | M01 — Academy Creation and Onboarding | Validate owner email format | P2 — proposed |
| EVA-TC0024 | M01 — Academy Creation and Onboarding | Reject email already registered | P2 — proposed |
| EVA-TC0025 | M01 — Academy Creation and Onboarding | Select each available subject | P2 — proposed |
| EVA-TC0026 | M01 — Academy Creation and Onboarding | Leave optional subject unselected | P2 — proposed |
| EVA-TC0027 | M01 — Academy Creation and Onboarding | Enforce password minimum length | P2 — proposed |
| EVA-TC0028 | M01 — Academy Creation and Onboarding | Enforce password complexity | P2 — proposed |
| EVA-TC0029 | M01 — Academy Creation and Onboarding | Require matching confirmation | P2 — proposed |
| EVA-TC0030 | M01 — Academy Creation and Onboarding | Mask password fields | P2 — proposed |
| EVA-TC0031 | M01 — Academy Creation and Onboarding | Verify legal links | P2 — proposed |
| EVA-TC0032 | M01 — Academy Creation and Onboarding | Verify required legal consent | P2 — proposed |
| EVA-TC0033 | M01 — Academy Creation and Onboarding | Verify selected plan carries from pricing | P2 — proposed |
| EVA-TC0034 | M01 — Academy Creation and Onboarding | Verify trial terms and duration | P2 — proposed |
| EVA-TC0035 | M01 — Academy Creation and Onboarding | Verify plan/seat summary consistency | P2 — proposed |
| EVA-TC0036 | M01 — Academy Creation and Onboarding | Block submission with required fields missing | P2 — proposed |
| EVA-TC0037 | M01 — Academy Creation and Onboarding | Accept a valid registration request | P2 — proposed |
| EVA-TC0038 | M01 — Academy Creation and Onboarding | Handle duplicate submit / double click | P2 — proposed |
| EVA-TC0039 | M01 — Academy Creation and Onboarding | Handle network interruption during submission | P2 — proposed |
| EVA-TC0040 | M01 — Academy Creation and Onboarding | Handle duplicate owner email | P2 — proposed |
| EVA-TC0044 | M01 — Academy Creation and Onboarding | Rejection behavior — Out of Scope, Pending Product Requirements | Out of scope — pending product requirements |
| EVA-TC0607 | M07 — Equation Converter | Convert Unicode and image inputs | P2 — proposed |
| EVA-TC0608 | M07 — Equation Converter | Handle empty, malformed or unsupported input | P2 — proposed |
| EVA-TC0609 | M07 — Equation Converter | Preview, edit and reconvert output | P2 — proposed |
| EVA-TC0610 | M07 — Equation Converter | Evaluate conversion accuracy over corpus | P2 — proposed |
| EVA-TC1101 | M12 — Re-attempt Requests | Submit eligible re-attempt request | P2 — proposed |
| EVA-TC1102 | M12 — Re-attempt Requests | Reject request when not eligible | P2 — proposed |
| EVA-TC1103 | M12 — Re-attempt Requests | Prevent duplicate pending requests | P2 — proposed |
| EVA-TC1104 | M12 — Re-attempt Requests | Teacher views pending requests | P2 — proposed |
| EVA-TC1105 | M12 — Re-attempt Requests | Approve re-attempt | P2 — proposed |
| EVA-TC1106 | M12 — Re-attempt Requests | Reject re-attempt with reason | P2 — proposed |
| EVA-TC1308 | M14 — Multilingual AI-Translated Exams | Verify Devanagari and Kannada rendering | P2 — proposed |
| EVA-TC1401 | M15 — Activity Logs and Error Tracking | Record important user action | P3 — proposed |
| EVA-TC1402 | M15 — Activity Logs and Error Tracking | Record timestamp consistently | P3 — proposed |
| EVA-TC1403 | M15 — Activity Logs and Error Tracking | Restrict log visibility by role | P3 — proposed |
| EVA-TC1404 | M15 — Activity Logs and Error Tracking | Isolate logs by tenant | P3 — proposed |
| EVA-TC1405 | M15 — Activity Logs and Error Tracking | Filter and search logs | P3 — proposed |
| EVA-TC1407 | M15 — Activity Logs and Error Tracking | Verify retention and pagination | P3 — proposed |
| EVA-TC1501 | M16 — Bug Reporting | Submit valid bug report | P3 — proposed |
| EVA-TC1502 | M16 — Bug Reporting | Validate required report fields | P3 — proposed |
| EVA-TC1503 | M16 — Bug Reporting | Attach supported screenshot | P3 — proposed |
| EVA-TC1504 | M16 — Bug Reporting | Reject unsupported or oversized attachment | P3 — proposed |
| EVA-TC1505 | M16 — Bug Reporting | Restrict report and attachment access | P3 — proposed |
| EVA-TC1506 | M16 — Bug Reporting | Handle network failure and retry | P3 — proposed |
| EVA-TC1601 | M17 — Pricing and Billing | Display all configured plans | P3 — proposed |
| EVA-TC1602 | M17 — Pricing and Billing | Switch monthly and academic-year billing | P3 — proposed |
| EVA-TC1603 | M17 — Pricing and Billing | Seat calculator minimum and maximum | P3 — proposed |
| EVA-TC1604 | M17 — Pricing and Billing | Seat calculator intermediate values | P3 — proposed |
| EVA-TC1605 | M17 — Pricing and Billing | Verify plan comparison matrix | P3 — proposed |
| EVA-TC1606 | M17 — Pricing and Billing | Verify trial details | P3 — proposed |
| EVA-TC1607 | M17 — Pricing and Billing | Verify plan handoff to academy registration | P3 — proposed |
| EVA-TC1608 | M17 — Pricing and Billing | Verify over-limit and upgrade messaging | P3 — proposed |

**Out-of-scope item:** EVA-TC0044 remains documented in the inventory but is excluded from the current priority totals and execution scope pending product requirements. The matrix therefore has 216 prioritized cases and one retained out-of-scope candidate (217 candidates in the master inventory).

## 5. Readiness rules and execution gates

A P0/P1 case is **not Ready to Execute** merely because it has a priority. Before an execution status can change from Design/Needs clarification to Ready, the reviewer must verify:

1. **Requirement and expected result:** map to an approved story/acceptance criterion or clearly label as exploratory; resolve uncertain product rules.
2. **Preconditions and test data:** confirm required roles, synthetic accounts, academy/tenant, exam state, mailbox and cleanup needs.
3. **Environment and access:** identify the approved environment and confirm access to the tester-controlled account(s).
4. **Authorization:** confirm the exact test type and scope are authorized in writing where required. The current `docs/governance/AUTHORIZATION.md` is Draft with key fields unfilled; this matrix does not authorize any live test.
5. **Safety controls:** no real student data, no other tenants' data, no destructive writes, no security probes, no load/stress testing, and no AI quota-consuming calls unless separately and explicitly authorized.
6. **Evidence plan:** define safe evidence to capture and keep credentials, tokens, HAR files, private correspondence and sensitive security findings out of the repository.

## 6. First execution-planning sequence

1. Review the proposed P0 shortlist, starting with authentication/session, exam integrity/scoring and tenant isolation.
2. Confirm case-level priorities with the QA owner; do not change module priorities in `docs/modules.yaml` through this matrix.
3. Map shortlisted cases to actual backlog story IDs and acceptance criteria; replace unresolved placeholders only after verifying the board.
4. Mark each case as Ready for review, Needs clarification, or Blocked; do not use Pass/Fail/Blocked execution outcomes before a dated test run.
5. Select only cases whose test type, environment, test data and authorization gates are satisfied.

## 7. Known limitations

- This is a first-pass triage generated from the merged feature inventories and module register; it is not a detailed requirements review or product-owner sign-off.
- The inventory's individual case priorities were explicitly pending risk review. Proposed labels must be reviewed, especially any P0 escalation from P1/P2 modules.
- `AUTHORIZATION.md` remains Draft. Verbal authorization reported by the user is not converted here into a written scope, dates, environment, limits or permitted test types.
- Case status remains Not run / design only. No live app, API, security, performance, AI or load testing was performed for this matrix.
- M05b PDF/DOCX AI question extraction remains deferred and is not included in the 217 in-scope candidate cases.

## 8. Review checklist

- [ ] Review P0/P1 proposed priorities and rationale.
- [ ] Confirm or revise each P0/P1 case-level priority.
- [ ] Confirm requirement/story mapping and expected-result oracles.
- [ ] Confirm test data, environment and preconditions.
- [ ] Resolve authorization and capacity gates before any live execution.
- [ ] Approve the first execution subset for Sprint 1.

---

**Source of truth:** The feature-level candidate cases remain in `docs/test-inventory/features/`; this matrix is a sprint planning view and does not replace them.
