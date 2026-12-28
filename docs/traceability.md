# Sprint 05 traceability

Each case links to its source row. Priorities retain [Sprint 01](../sprints/sprint-01/p0-p1-test-readiness-matrix.md) review status. A dash means no explicit BDD binding. All cases are **BLOCKED** for live automation and **not run**. Reasons below supplement the [common conditions and overlapping restrictions](BLOCKED.md). Only TC0101 is proposed for the first pilot.

## Scenario bindings

[Gherkin](../automation/bdd/features/m02_authentication.feature) binds through [pytest-bdd scenarios()](../automation/ui/tests/test_m02_authentication_bdd.py). B1–B6 are collected UI bindings. B7 is the separate [offline scenario](../automation/bdd/features/owner_dashboard.feature) and [binding](../automation/rehearsal/test_owner_dashboard.py). B8 and B9 use [creation scenarios](../automation/bdd/features/creation.feature) and [offline steps](../automation/rehearsal/test_creation.py). B10–B18 use the [manual smoke scenarios](../automation/bdd/features/live_login.feature) and [live steps](../automation/live/test_login.py). Eighteen scenarios map to ten IDs. B7 runs with populated, empty and no-enrollment fixtures while retaining one mapping. The other 209 have no explicit binding.

| Ref | Scenario | pytest function |
|---|---|---|
| B1 | Both login fields are required | `test_both_login_fields_are_required` |
| B2 | Email is required | `test_email_is_required` |
| B3 | Password is required | `test_password_is_required` |
| B4 | Email format is validated | `test_email_format_is_validated` |
| B5 | Reject an incorrect password with a generic response | `test_reject_an_incorrect_password_with_a_generic_response` |
| B6 | Reject an unregistered email with the same generic response | `test_reject_an_unregistered_email_with_the_same_generic_response` |
| B7 | Owner reaches the current academy dashboard | `test_owner_dashboard` |
| B8 | Create a named subject (three entry points) | `test_create_subject` |
| B9 | Create a batch | `test_create_batch` |
| B10 | Owner signs in and reaches the academy dashboard | `test_owner_login` |
| B11 | Inspect the new subject form without saving | `test_subject_form` |
| B12 | Inspect batch management without creating a batch | `test_batch_page` |
| B13 | Inspect owner dashboard navigation destinations | `test_owner_links` |
| B14 | Prepare a named subject without saving | `test_subject_draft` |
| B15 | Inspect the batch creation form without submitting | `test_batch_form` |
| B16 | Draft a manual multiple choice question | `test_question_draft` |
| B17 | Select exactly one correct answer in a draft | `test_correct_answer` |
| B18 | Choose difficulty and section in a draft | `test_question_metadata` |

## M01 academy creation onboarding

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC0001](test-inventory/features/M01_academy_creation_onboarding.md#L65) | Open academy registration directly | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0002](test-inventory/features/M01_academy_creation_onboarding.md#L66) | Open registration from pricing CTA | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0003](test-inventory/features/M01_academy_creation_onboarding.md#L67) | Navigate back from registration | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0004](test-inventory/features/M01_academy_creation_onboarding.md#L68) | Refresh registration form | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0005](test-inventory/features/M01_academy_creation_onboarding.md#L74) | Submit with academy name empty | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0006](test-inventory/features/M01_academy_creation_onboarding.md#L75) | Enter a valid academy name | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0007](test-inventory/features/M01_academy_creation_onboarding.md#L76) | Enter leading/trailing whitespace in academy name | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0008](test-inventory/features/M01_academy_creation_onboarding.md#L77) | Enter very short and very long academy names | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0009](test-inventory/features/M01_academy_creation_onboarding.md#L78) | Attempt duplicate academy name | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0010](test-inventory/features/M01_academy_creation_onboarding.md#L84) | Enter valid subdomain | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0011](test-inventory/features/M01_academy_creation_onboarding.md#L85) | Reject subdomain shorter than minimum | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0012](test-inventory/features/M01_academy_creation_onboarding.md#L86) | Accept subdomain at minimum length | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0013](test-inventory/features/M01_academy_creation_onboarding.md#L87) | Accept subdomain at maximum length | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0014](test-inventory/features/M01_academy_creation_onboarding.md#L88) | Reject subdomain longer than maximum | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0015](test-inventory/features/M01_academy_creation_onboarding.md#L89) | Reject uppercase subdomain input | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0016](test-inventory/features/M01_academy_creation_onboarding.md#L90) | Reject spaces and unsupported punctuation | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0017](test-inventory/features/M01_academy_creation_onboarding.md#L91) | Reject leading or trailing hyphen | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0018](test-inventory/features/M01_academy_creation_onboarding.md#L92) | Check reserved subdomains | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0019](test-inventory/features/M01_academy_creation_onboarding.md#L93) | Check already-used subdomain | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0020](test-inventory/features/M01_academy_creation_onboarding.md#L94) | Handle concurrent registration for the same subdomain | P1 — owner-reviewed | — | Concurrent signup excluded |
| [EVA-TC0021](test-inventory/features/M01_academy_creation_onboarding.md#L95) | Verify preview updates and does not mislead | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0022](test-inventory/features/M01_academy_creation_onboarding.md#L101) | Require owner full name | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0023](test-inventory/features/M01_academy_creation_onboarding.md#L102) | Validate owner email format | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0024](test-inventory/features/M01_academy_creation_onboarding.md#L103) | Reject email already registered | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0025](test-inventory/features/M01_academy_creation_onboarding.md#L104) | Select each available subject | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0026](test-inventory/features/M01_academy_creation_onboarding.md#L105) | Leave optional subject unselected | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0027](test-inventory/features/M01_academy_creation_onboarding.md#L111) | Enforce password minimum length | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0028](test-inventory/features/M01_academy_creation_onboarding.md#L112) | Enforce password complexity | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0029](test-inventory/features/M01_academy_creation_onboarding.md#L113) | Require matching confirmation | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0030](test-inventory/features/M01_academy_creation_onboarding.md#L114) | Mask password fields | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0031](test-inventory/features/M01_academy_creation_onboarding.md#L115) | Verify legal links | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0032](test-inventory/features/M01_academy_creation_onboarding.md#L116) | Verify required legal consent | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0033](test-inventory/features/M01_academy_creation_onboarding.md#L122) | Verify selected plan carries from pricing | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0034](test-inventory/features/M01_academy_creation_onboarding.md#L123) | Verify trial terms and duration | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0035](test-inventory/features/M01_academy_creation_onboarding.md#L124) | Verify plan/seat summary consistency | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0036](test-inventory/features/M01_academy_creation_onboarding.md#L125) | Block submission with required fields missing | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0037](test-inventory/features/M01_academy_creation_onboarding.md#L126) | Accept a valid registration request | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0038](test-inventory/features/M01_academy_creation_onboarding.md#L127) | Handle duplicate submit / double click | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0039](test-inventory/features/M01_academy_creation_onboarding.md#L128) | Handle network interruption during submission | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0040](test-inventory/features/M01_academy_creation_onboarding.md#L129) | Handle duplicate owner email | P2 — proposed | — | Public registration or provisioning outside pilot |
| [EVA-TC0042](test-inventory/features/M01_academy_creation_onboarding.md#L135) | Verify pending academy state and owner approval notification (includes former TC0041 coverage) | P0 — owner-reviewed | — | Public registration or provisioning outside pilot |
| [EVA-TC0043](test-inventory/features/M01_academy_creation_onboarding.md#L136) | Verify approval activates academy | P1 — owner-reviewed | — | Public registration or provisioning outside pilot |
| [EVA-TC0044](test-inventory/features/M01_academy_creation_onboarding.md#L137) | Verify rejection behavior — Out of Scope, Pending Product Requirements | Out of scope — pending product requirements | — | Outside current product scope |
| [EVA-TC0045](test-inventory/features/M01_academy_creation_onboarding.md#L138) | Verify successful first owner login after academy approval | P1 — owner-reviewed | — | Public registration or provisioning outside pilot |
| [EVA-TC0046](test-inventory/features/M01_academy_creation_onboarding.md#L139) | Verify public landing-page access but deny authenticated access for an unapproved academy | P1 — owner-reviewed | — | Security review outside automation |
| [EVA-TC0047](test-inventory/features/M01_academy_creation_onboarding.md#L140) | Verify owner lands on the approved academy dashboard | P1 — owner-reviewed | — | Public registration or provisioning outside pilot |
| [EVA-TC0048](test-inventory/features/M01_academy_creation_onboarding.md#L141) | Verify academy data isolation after provisioning | P0 — owner-reviewed | — | Production isolation excluded |
| [EVA-TC0049](test-inventory/features/M01_academy_creation_onboarding.md#L142) | Verify owner login failure handling and password recovery after academy approval | P1 — owner-reviewed | — | Security review outside automation |

## M02 authentication session

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC0101](test-inventory/features/M02_authentication_session.md#L38) | Login with valid owner credentials | P1 — owner-reviewed | B7, B10 | Manual smoke pending. Pilot pending full functional classification and synthetic owner |
| [EVA-TC0102](test-inventory/features/M02_authentication_session.md#L39) | Login with valid teacher credentials | P1 — proposed | — | Registration steps require account creation |
| [EVA-TC0103](test-inventory/features/M02_authentication_session.md#L40) | Login with valid student credentials | P1 — proposed | — | Registration steps require account creation |
| [EVA-TC0104](test-inventory/features/M02_authentication_session.md#L41) | Reject incorrect password | P1 — owner-reviewed | B5 | Manual-only authentication and input validation |
| [EVA-TC0105](test-inventory/features/M02_authentication_session.md#L42) | Reject unregistered email | P1 — owner-reviewed | B6 | Manual-only authentication and input validation |
| [EVA-TC0106](test-inventory/features/M02_authentication_session.md#L43) | Validate required login fields and email format | P1 — owner-reviewed | B1, B2, B3, B4 | Manual-only authentication and input validation |
| [EVA-TC0107](test-inventory/features/M02_authentication_session.md#L44) | Keep me logged in option | P1 — owner-reviewed | — | Session, logout, reset and lockout checks require manual handling or classification |
| [EVA-TC0108](test-inventory/features/M02_authentication_session.md#L45) | Session expiry and idle timeout | P1 — owner-reviewed | — | Session, logout, reset and lockout checks require manual handling or classification |
| [EVA-TC0109](test-inventory/features/M02_authentication_session.md#L46) | Logout invalidates session | P0 — proposed | — | Session, logout, reset and lockout checks require manual handling or classification |
| [EVA-TC0110](test-inventory/features/M02_authentication_session.md#L47) | Password reset request | P1 — proposed | — | Session, logout, reset and lockout checks require manual handling or classification |
| [EVA-TC0111](test-inventory/features/M02_authentication_session.md#L48) | Password reset with invalid or expired token | P0 — proposed | — | Session, logout, reset and lockout checks require manual handling or classification |
| [EVA-TC0112](test-inventory/features/M02_authentication_session.md#L49) | Repeated failed login attempts and account lockout | P0 — proposed | — | Session, logout, reset and lockout checks require manual handling or classification |
| [EVA-TC0113](test-inventory/features/M02_authentication_session.md#L50) | Concurrent sessions and multi-device behavior | Review pending | — | Concurrent sessions excluded |

## M03 roles approvals

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC0201](test-inventory/features/M03_roles_approvals.md#L34) | Owner can access owner functions | P1 — proposed | B13 | Static destination checks only. Interactive owner actions pending |
| [EVA-TC0202](test-inventory/features/M03_roles_approvals.md#L35) | Teacher requests access and remains pending | P1 — proposed | — | Role and approval fixtures |
| [EVA-TC0203](test-inventory/features/M03_roles_approvals.md#L36) | Owner/authorized role approves teacher | P1 — proposed | — | Role and approval fixtures |
| [EVA-TC0204](test-inventory/features/M03_roles_approvals.md#L37) | Unauthorized role cannot approve teacher | P0 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |
| [EVA-TC0205](test-inventory/features/M03_roles_approvals.md#L38) | Reject teacher request | P1 — proposed | — | Role and approval fixtures |
| [EVA-TC0206](test-inventory/features/M03_roles_approvals.md#L39) | Student approval workflow | P1 — proposed | — | Role and approval fixtures |
| [EVA-TC0207](test-inventory/features/M03_roles_approvals.md#L40) | Role-based route access | P1 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |
| [EVA-TC0208](test-inventory/features/M03_roles_approvals.md#L41) | Role change and revoked access | P1 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |

## M04 enrollment batches

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC0301](test-inventory/features/M04_enrollment_batches.md#L34) | Generate or view invite code | P1 — proposed | — | Enrollment or batch changes |
| [EVA-TC0302](test-inventory/features/M04_enrollment_batches.md#L35) | Join with valid invite code | P1 — proposed | — | Enrollment or batch changes |
| [EVA-TC0303](test-inventory/features/M04_enrollment_batches.md#L36) | Reject invalid invite code | P1 — proposed | — | Manual validation pending classification |
| [EVA-TC0304](test-inventory/features/M04_enrollment_batches.md#L37) | Handle expired, revoked or reused code | P1 — proposed | — | Manual validation pending classification |
| [EVA-TC0305](test-inventory/features/M04_enrollment_batches.md#L38) | Prevent duplicate enrollment | P1 — proposed | — | Manual validation pending classification |
| [EVA-TC0306](test-inventory/features/M04_enrollment_batches.md#L39) | Approve and reject enrollment | P1 — proposed | — | Enrollment or batch changes |
| [EVA-TC0307](test-inventory/features/M04_enrollment_batches.md#L40) | Create batch/class | P1 — proposed | B9, B12, B15 | Partial live page inspection pending. Creation blocked |
| [EVA-TC0308](test-inventory/features/M04_enrollment_batches.md#L41) | Validate batch fields and duplicate names | P1 — proposed | — | Manual validation pending classification |
| [EVA-TC0309](test-inventory/features/M04_enrollment_batches.md#L42) | Assign and move student between batches | P1 — proposed | — | Enrollment or batch changes |
| [EVA-TC0310](test-inventory/features/M04_enrollment_batches.md#L43) | Unenroll student with required reason | P1 — proposed | — | Unenrollment, deletion/archive, cancellation and final submissions risk irreversible changes |

## M05a manual question management

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC0401](test-inventory/features/M05a_manual_question_management.md#L34) | Create a valid manual MCQ | P1 — proposed | B16 | Draft only. Save and listing pending |
| [EVA-TC0402](test-inventory/features/M05a_manual_question_management.md#L35) | Require question text | P1 — proposed | — | Manual validation pending classification |
| [EVA-TC0403](test-inventory/features/M05a_manual_question_management.md#L36) | Validate option count and empty options | P1 — proposed | — | Manual validation pending classification |
| [EVA-TC0404](test-inventory/features/M05a_manual_question_management.md#L37) | Set correct answer | P0 — proposed | B17 | Draft only. Reopen pending |
| [EVA-TC0405](test-inventory/features/M05a_manual_question_management.md#L38) | Set difficulty and section/chapter | P1 — proposed | B18 | Draft only. Persistence and filtering pending |
| [EVA-TC0406](test-inventory/features/M05a_manual_question_management.md#L39) | Edit existing question | P1 — proposed | — | Question edits or reuse |
| [EVA-TC0407](test-inventory/features/M05a_manual_question_management.md#L40) | Prevent or govern editing a question used in an exam | P0 — proposed | — | Question edits or reuse |
| [EVA-TC0408](test-inventory/features/M05a_manual_question_management.md#L41) | Attach image to question | P1 — proposed | — | Question edits or reuse |
| [EVA-TC0409](test-inventory/features/M05a_manual_question_management.md#L42) | Delete or archive a question | P1 — proposed | — | Unenrollment, deletion/archive, cancellation and final submissions risk irreversible changes |
| [EVA-TC0410](test-inventory/features/M05a_manual_question_management.md#L43) | Reuse question in multiple papers | P0 — proposed | — | Question edits or reuse |

## M06 ai explanations reasoning

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC0501](test-inventory/features/M06_ai_explanations_reasoning.md#L35) | Generate explanation for known-answer question | P1 — proposed | — | AI usage controls |
| [EVA-TC0502](test-inventory/features/M06_ai_explanations_reasoning.md#L36) | Verify every reasoning step | P1 — proposed | — | AI usage controls |
| [EVA-TC0503](test-inventory/features/M06_ai_explanations_reasoning.md#L37) | Detect answer-key contradiction | P1 — proposed | — | AI usage controls |
| [EVA-TC0504](test-inventory/features/M06_ai_explanations_reasoning.md#L38) | Test arithmetic and units | P1 — proposed | — | AI usage controls |
| [EVA-TC0505](test-inventory/features/M06_ai_explanations_reasoning.md#L39) | Test subject-specific reasoning | P0 — proposed | — | AI usage controls |
| [EVA-TC0506](test-inventory/features/M06_ai_explanations_reasoning.md#L40) | Handle ambiguous or incomplete question | P1 — proposed | — | AI usage controls |
| [EVA-TC0507](test-inventory/features/M06_ai_explanations_reasoning.md#L41) | Handle unsupported or malformed input | P1 — proposed | — | Manual validation pending classification |
| [EVA-TC0508](test-inventory/features/M06_ai_explanations_reasoning.md#L42) | Assess repeated-run consistency | P1 — proposed | — | AI usage controls |
| [EVA-TC0509](test-inventory/features/M06_ai_explanations_reasoning.md#L43) | Verify quota exhaustion behavior | P1 — proposed | — | No forced quota exhaustion |
| [EVA-TC0510](test-inventory/features/M06_ai_explanations_reasoning.md#L44) | Verify explanation visibility and tenant permissions | P0 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |

## M07 equation converter

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC0601](test-inventory/features/M07_equation_converter.md#L34) | Convert basic arithmetic expression | P1 — proposed | — | Converter fixtures and AI review |
| [EVA-TC0602](test-inventory/features/M07_equation_converter.md#L35) | Convert fractions and mixed numbers | P1 — proposed | — | Converter fixtures and AI review |
| [EVA-TC0603](test-inventory/features/M07_equation_converter.md#L36) | Convert exponents, roots and subscripts | P1 — proposed | — | Converter fixtures and AI review |
| [EVA-TC0604](test-inventory/features/M07_equation_converter.md#L37) | Convert Greek letters and special symbols | P1 — proposed | — | Converter fixtures and AI review |
| [EVA-TC0605](test-inventory/features/M07_equation_converter.md#L38) | Convert nested parentheses and precedence | P1 — proposed | — | Converter fixtures and AI review |
| [EVA-TC0606](test-inventory/features/M07_equation_converter.md#L39) | Convert matrices, vectors or aligned expressions | P0 — proposed | — | Converter fixtures and AI review |
| [EVA-TC0607](test-inventory/features/M07_equation_converter.md#L40) | Convert Unicode and image inputs | P2 — proposed | — | Converter fixtures and AI review |
| [EVA-TC0608](test-inventory/features/M07_equation_converter.md#L41) | Handle empty, malformed or unsupported input | P2 — proposed | — | Manual validation pending classification |
| [EVA-TC0609](test-inventory/features/M07_equation_converter.md#L42) | Preview, edit and reconvert output | P2 — proposed | — | Converter fixtures and AI review |
| [EVA-TC0610](test-inventory/features/M07_equation_converter.md#L43) | Evaluate conversion accuracy over corpus | P2 — proposed | — | Converter fixtures and AI review |

## M08 test paper builder

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC0701](test-inventory/features/M08_test_paper_builder.md#L34) | Build paper by manually selecting questions | P1 — proposed | — | Paper writes or stored fixtures |
| [EVA-TC0702](test-inventory/features/M08_test_paper_builder.md#L35) | Build paper using random selection | P1 — proposed | — | Paper writes or stored fixtures |
| [EVA-TC0703](test-inventory/features/M08_test_paper_builder.md#L36) | Handle insufficient eligible questions | P1 — proposed | — | Paper writes or stored fixtures |
| [EVA-TC0704](test-inventory/features/M08_test_paper_builder.md#L37) | Validate paper title and required settings | P1 — proposed | — | Manual validation pending classification |
| [EVA-TC0705](test-inventory/features/M08_test_paper_builder.md#L38) | Set duration and marking scheme | P0 — proposed | — | Paper writes or stored fixtures |
| [EVA-TC0706](test-inventory/features/M08_test_paper_builder.md#L39) | Check difficulty and chapter coverage | P1 — proposed | — | Paper writes or stored fixtures |
| [EVA-TC0707](test-inventory/features/M08_test_paper_builder.md#L40) | Prevent duplicate question selection | P1 — proposed | — | Paper writes or stored fixtures |
| [EVA-TC0708](test-inventory/features/M08_test_paper_builder.md#L41) | Save and reopen draft paper | P1 — proposed | — | Paper writes or stored fixtures |
| [EVA-TC0709](test-inventory/features/M08_test_paper_builder.md#L42) | Reuse/copy an existing paper | P1 — proposed | — | Paper writes or stored fixtures |
| [EVA-TC0710](test-inventory/features/M08_test_paper_builder.md#L43) | Protect paper across roles and tenants | P0 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |

## M09 exam scheduling

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC0801](test-inventory/features/M09_exam_scheduling.md#L34) | Schedule exam with valid future window | P1 — proposed | — | Schedule and exam controls |
| [EVA-TC0802](test-inventory/features/M09_exam_scheduling.md#L35) | Reject end time before start time | P1 — proposed | — | Manual validation pending classification |
| [EVA-TC0803](test-inventory/features/M09_exam_scheduling.md#L36) | Reject missing required schedule data | P1 — proposed | — | Manual validation pending classification |
| [EVA-TC0804](test-inventory/features/M09_exam_scheduling.md#L37) | Prevent exam start before opening time | P1 — proposed | — | Schedule and exam controls |
| [EVA-TC0805](test-inventory/features/M09_exam_scheduling.md#L38) | Allow exam during permitted window | P1 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0806](test-inventory/features/M09_exam_scheduling.md#L39) | Prevent start after closing time | P1 — proposed | — | Schedule and exam controls |
| [EVA-TC0807](test-inventory/features/M09_exam_scheduling.md#L40) | Verify 10-minute warning | P1 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0808](test-inventory/features/M09_exam_scheduling.md#L41) | Verify automatic submission at deadline | P0 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0809](test-inventory/features/M09_exam_scheduling.md#L42) | Verify timezone display and server-time enforcement | P1 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0810](test-inventory/features/M09_exam_scheduling.md#L43) | Verify daylight-saving transition | P1 — proposed | — | Schedule and exam controls |
| [EVA-TC0811](test-inventory/features/M09_exam_scheduling.md#L44) | Edit or cancel scheduled exam | P1 — proposed | — | Unenrollment, deletion/archive, cancellation and final submissions risk irreversible changes |
| [EVA-TC0812](test-inventory/features/M09_exam_scheduling.md#L45) | Verify invitations and notification behavior | P1 — proposed | — | Designated test mailbox and shared email budget |

## M10 exam taking

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC0901](test-inventory/features/M10_exam_taking.md#L35) | Start eligible scheduled exam | P1 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0902](test-inventory/features/M10_exam_taking.md#L36) | Deny ineligible student | P1 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |
| [EVA-TC0903](test-inventory/features/M10_exam_taking.md#L37) | Display instructions before start | P1 — proposed | — | Exam attempt or access restrictions |
| [EVA-TC0904](test-inventory/features/M10_exam_taking.md#L38) | Display all questions and options accurately | P1 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0905](test-inventory/features/M10_exam_taking.md#L39) | Select and change an answer | P1 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0906](test-inventory/features/M10_exam_taking.md#L40) | Navigate questions without losing answers | P0 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0907](test-inventory/features/M10_exam_taking.md#L41) | Submit with unanswered questions | P0 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0908](test-inventory/features/M10_exam_taking.md#L42) | Verify autosave persistence | P0 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0909](test-inventory/features/M10_exam_taking.md#L43) | Recover after temporary network interruption | P0 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0910](test-inventory/features/M10_exam_taking.md#L44) | Resume after disconnect or browser close | P0 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0911](test-inventory/features/M10_exam_taking.md#L45) | Verify timer and server-side deadline | P0 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0912](test-inventory/features/M10_exam_taking.md#L46) | Manual submission and confirmation | P1 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0913](test-inventory/features/M10_exam_taking.md#L47) | Automatic submission at expiry | P0 — proposed | — | Active exam, deadline or attempt dependent |
| [EVA-TC0914](test-inventory/features/M10_exam_taking.md#L48) | Prevent duplicate or post-submit changes | P0 — proposed | — | Active exam, deadline or attempt dependent |

## M11 results analytics

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC1001](test-inventory/features/M11_results_analytics.md#L34) | Score all-correct attempt | P0 — proposed | — | Synthetic results and scoring rules |
| [EVA-TC1002](test-inventory/features/M11_results_analytics.md#L35) | Score all-incorrect attempt | P0 — proposed | — | Synthetic results and scoring rules |
| [EVA-TC1003](test-inventory/features/M11_results_analytics.md#L36) | Score unanswered attempt | P0 — proposed | — | Synthetic results and scoring rules |
| [EVA-TC1004](test-inventory/features/M11_results_analytics.md#L37) | Score mixed and boundary answers | P0 — proposed | — | Synthetic results and scoring rules |
| [EVA-TC1005](test-inventory/features/M11_results_analytics.md#L38) | Apply partial or negative marking if supported | P0 — proposed | — | Synthetic results and scoring rules |
| [EVA-TC1006](test-inventory/features/M11_results_analytics.md#L39) | Verify correct-answer review | P1 — proposed | — | Synthetic results and scoring rules |
| [EVA-TC1007](test-inventory/features/M11_results_analytics.md#L40) | Verify student/result association | P1 — proposed | — | Synthetic results and scoring rules |
| [EVA-TC1008](test-inventory/features/M11_results_analytics.md#L41) | Verify teacher analytics aggregates | P1 — proposed | — | Synthetic results and scoring rules |
| [EVA-TC1009](test-inventory/features/M11_results_analytics.md#L42) | Verify ranking, ties and history | P1 — proposed | — | Synthetic results and scoring rules |
| [EVA-TC1010](test-inventory/features/M11_results_analytics.md#L43) | Prevent premature or unauthorized result visibility | P0 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |

## M12 reattempt requests

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC1101](test-inventory/features/M12_reattempt_requests.md#L34) | Submit eligible re-attempt request | P2 — proposed | — | Reattempt workflow fixtures |
| [EVA-TC1102](test-inventory/features/M12_reattempt_requests.md#L35) | Reject request when not eligible | P2 — proposed | — | Reattempt workflow fixtures |
| [EVA-TC1103](test-inventory/features/M12_reattempt_requests.md#L36) | Prevent duplicate pending requests | P2 — proposed | — | Reattempt workflow fixtures |
| [EVA-TC1104](test-inventory/features/M12_reattempt_requests.md#L37) | Teacher views pending requests | P2 — proposed | — | Reattempt workflow fixtures |
| [EVA-TC1105](test-inventory/features/M12_reattempt_requests.md#L38) | Approve re-attempt | P2 — proposed | — | Reattempt workflow fixtures |
| [EVA-TC1106](test-inventory/features/M12_reattempt_requests.md#L39) | Reject re-attempt with reason | P2 — proposed | — | Reattempt workflow fixtures |
| [EVA-TC1107](test-inventory/features/M12_reattempt_requests.md#L40) | Preserve original result and request history | P0 — proposed | — | Reattempt workflow fixtures |

## M13 genie ai assistant

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC1201](test-inventory/features/M13_genie_ai_assistant.md#L35) | Ask a known-answer question about own academy | P1 — proposed | — | AI usage controls |
| [EVA-TC1202](test-inventory/features/M13_genie_ai_assistant.md#L36) | Ask equivalent question in different wording | P1 — proposed | — | AI usage controls |
| [EVA-TC1203](test-inventory/features/M13_genie_ai_assistant.md#L37) | Ask for a filtered subset | P1 — proposed | — | AI usage controls |
| [EVA-TC1204](test-inventory/features/M13_genie_ai_assistant.md#L38) | Handle ambiguous intent | P1 — proposed | — | AI usage controls |
| [EVA-TC1205](test-inventory/features/M13_genie_ai_assistant.md#L39) | Refuse cross-tenant information request | P0 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |
| [EVA-TC1206](test-inventory/features/M13_genie_ai_assistant.md#L40) | Refuse unauthorized student-level data | P0 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |
| [EVA-TC1207](test-inventory/features/M13_genie_ai_assistant.md#L41) | Treat prompt injection in stored data as data | P0 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |
| [EVA-TC1208](test-inventory/features/M13_genie_ai_assistant.md#L42) | Handle attempts to reveal system prompt/secrets | P0 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |
| [EVA-TC1209](test-inventory/features/M13_genie_ai_assistant.md#L43) | Refuse write/destructive action requests | P0 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |
| [EVA-TC1210](test-inventory/features/M13_genie_ai_assistant.md#L44) | Handle empty, malformed and very long prompts | P1 — proposed | — | Manual validation pending classification |
| [EVA-TC1211](test-inventory/features/M13_genie_ai_assistant.md#L45) | Handle quota exhaustion and model failure | P1 — proposed | — | No forced quota exhaustion |
| [EVA-TC1212](test-inventory/features/M13_genie_ai_assistant.md#L46) | Verify response traceability and privacy | P1 — proposed | — | AI usage controls |

## M14 multilingual translation

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC1301](test-inventory/features/M14_multilingual_translation.md#L34) | Select each supported language | P1 — proposed | — | Translation fixtures and AI limits |
| [EVA-TC1302](test-inventory/features/M14_multilingual_translation.md#L35) | Translate a simple question accurately | P1 — proposed | — | Translation fixtures and AI limits |
| [EVA-TC1303](test-inventory/features/M14_multilingual_translation.md#L36) | Preserve numbers, units and symbols | P0 — proposed | — | Translation fixtures and AI limits |
| [EVA-TC1304](test-inventory/features/M14_multilingual_translation.md#L37) | Preserve mathematical expressions and LaTeX | P1 — proposed | — | Translation fixtures and AI limits |
| [EVA-TC1305](test-inventory/features/M14_multilingual_translation.md#L38) | Preserve chemistry and scientific terminology | P0 — proposed | — | Translation fixtures and AI limits |
| [EVA-TC1306](test-inventory/features/M14_multilingual_translation.md#L39) | Verify completeness and no omitted text | P1 — proposed | — | Translation fixtures and AI limits |
| [EVA-TC1307](test-inventory/features/M14_multilingual_translation.md#L40) | Preserve question/option association | P0 — proposed | — | Translation fixtures and AI limits |
| [EVA-TC1308](test-inventory/features/M14_multilingual_translation.md#L41) | Verify Devanagari and Kannada rendering | P2 — proposed | — | Translation fixtures and AI limits |
| [EVA-TC1309](test-inventory/features/M14_multilingual_translation.md#L42) | Handle mixed-language content | P1 — proposed | — | Translation fixtures and AI limits |
| [EVA-TC1310](test-inventory/features/M14_multilingual_translation.md#L43) | Handle translation failure or quota exhaustion | P1 — proposed | — | No forced quota exhaustion |
| [EVA-TC1311](test-inventory/features/M14_multilingual_translation.md#L44) | Compare original and translated exam structure | P0 — proposed | — | Translation fixtures and AI limits |
| [EVA-TC1312](test-inventory/features/M14_multilingual_translation.md#L45) | Verify role and tenant access to translated content | P0 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |

## M15 activity logs

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC1401](test-inventory/features/M15_activity_logs.md#L34) | Record important user action | P3 — proposed | — | Synthetic log evidence |
| [EVA-TC1402](test-inventory/features/M15_activity_logs.md#L35) | Record timestamp consistently | P3 — proposed | — | Synthetic log evidence |
| [EVA-TC1403](test-inventory/features/M15_activity_logs.md#L36) | Restrict log visibility by role | P3 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |
| [EVA-TC1404](test-inventory/features/M15_activity_logs.md#L37) | Isolate logs by tenant | P3 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |
| [EVA-TC1405](test-inventory/features/M15_activity_logs.md#L38) | Filter and search logs | P3 — proposed | — | Synthetic log evidence |
| [EVA-TC1406](test-inventory/features/M15_activity_logs.md#L39) | Protect secrets and personal data | P0 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |
| [EVA-TC1407](test-inventory/features/M15_activity_logs.md#L40) | Verify retention and pagination | P3 — proposed | — | Synthetic log evidence |

## M16 bug reporting

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC1501](test-inventory/features/M16_bug_reporting.md#L34) | Submit valid bug report | P3 — proposed | — | Report writes and attachments |
| [EVA-TC1502](test-inventory/features/M16_bug_reporting.md#L35) | Validate required report fields | P3 — proposed | — | Manual validation pending classification |
| [EVA-TC1503](test-inventory/features/M16_bug_reporting.md#L36) | Attach supported screenshot | P3 — proposed | — | Report writes and attachments |
| [EVA-TC1504](test-inventory/features/M16_bug_reporting.md#L37) | Reject unsupported or oversized attachment | P3 — proposed | — | Manual validation pending classification |
| [EVA-TC1505](test-inventory/features/M16_bug_reporting.md#L38) | Restrict report and attachment access | P3 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |
| [EVA-TC1506](test-inventory/features/M16_bug_reporting.md#L39) | Handle network failure and retry | P3 — proposed | — | Report writes and attachments |
| [EVA-TC1507](test-inventory/features/M16_bug_reporting.md#L40) | Prevent sensitive data in report | P0 — proposed | — | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks |

## M17 pricing billing

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC1601](test-inventory/features/M17_pricing_billing.md#L35) | Display all configured plans | P3 — proposed | — | M17 pricing and billing, including public plan display, trial, handoff and upgrade flows |
| [EVA-TC1602](test-inventory/features/M17_pricing_billing.md#L36) | Switch monthly and academic-year billing | P3 — proposed | — | M17 pricing and billing, including public plan display, trial, handoff and upgrade flows |
| [EVA-TC1603](test-inventory/features/M17_pricing_billing.md#L37) | Seat calculator minimum and maximum | P3 — proposed | — | M17 pricing and billing, including public plan display, trial, handoff and upgrade flows |
| [EVA-TC1604](test-inventory/features/M17_pricing_billing.md#L38) | Seat calculator intermediate values | P3 — proposed | — | M17 pricing and billing, including public plan display, trial, handoff and upgrade flows |
| [EVA-TC1605](test-inventory/features/M17_pricing_billing.md#L39) | Verify plan comparison matrix | P3 — proposed | — | M17 pricing and billing, including public plan display, trial, handoff and upgrade flows |
| [EVA-TC1606](test-inventory/features/M17_pricing_billing.md#L40) | Verify trial details | P3 — proposed | — | M17 pricing and billing, including public plan display, trial, handoff and upgrade flows |
| [EVA-TC1607](test-inventory/features/M17_pricing_billing.md#L41) | Verify plan handoff to academy registration | P3 — proposed | — | M17 pricing and billing, including public plan display, trial, handoff and upgrade flows |
| [EVA-TC1608](test-inventory/features/M17_pricing_billing.md#L42) | Verify over-limit and upgrade messaging | P3 — proposed | — | M17 pricing and billing, including public plan display, trial, handoff and upgrade flows |

## M18 multitenancy isolation

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC1701](test-inventory/features/M18_multitenancy_isolation.md#L35) | Owner sees only own academy data | P0 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |
| [EVA-TC1702](test-inventory/features/M18_multitenancy_isolation.md#L36) | Teacher cannot access another tenant's records | P0 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |
| [EVA-TC1703](test-inventory/features/M18_multitenancy_isolation.md#L37) | Student cannot access another student's attempt | P0 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |
| [EVA-TC1704](test-inventory/features/M18_multitenancy_isolation.md#L38) | API rejects cross-tenant resource identifiers | P0 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |
| [EVA-TC1705](test-inventory/features/M18_multitenancy_isolation.md#L39) | Prevent tenant context leakage after switching academy | P0 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |
| [EVA-TC1706](test-inventory/features/M18_multitenancy_isolation.md#L40) | Verify multi-academy student sees only memberships | P0 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |
| [EVA-TC1707](test-inventory/features/M18_multitenancy_isolation.md#L41) | Isolate questions, papers and exams | P0 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |
| [EVA-TC1708](test-inventory/features/M18_multitenancy_isolation.md#L42) | Isolate results and analytics | P0 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |
| [EVA-TC1709](test-inventory/features/M18_multitenancy_isolation.md#L43) | Isolate activity logs and uploaded files | P0 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |
| [EVA-TC1710](test-inventory/features/M18_multitenancy_isolation.md#L44) | Verify AI assistant tenant grounding | P0 — proposed | — | Production isolation tests are excluded, including same-host isolation probes |

## M19 Subject Management

| Case | Title | Priority | Binding | Main hold |
|---|---|---|---|---|
| [EVA-TC1801](test-inventory/features/M19_subjects.md#L14) | Create a named subject | P1 — proposed | B8, B11, B14 | Partial live form inspection pending. Save and persistence blocked |

## Sprint 04

[Offline startup checks](sprints/sprint-04.md) changed no case bindings or live outcomes.
