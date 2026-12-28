# Evalytics Master Test Case Inventory

**Status:** Draft for review  
**Sprint:** S01 — Test design and manual functional baseline  
**Branch:** `docs/sprint-1-master-test-inventory`

This folder contains the feature-based test inventory proposed for the Evalytics application.

**Inventory count:** 19 in-scope feature modules, one deferred module (M05b), and 219 candidate test cases across the in-scope feature documents. These are design candidates, not executed tests.

## How to use this inventory

1. Start with [Master Inventory Approach](MASTER_TEST_INVENTORY_APPROACH.md).
2. Open the document for the feature being designed.
3. Review each subfeature and candidate test case against the source requirements and application behavior.
4. Resolve questions before turning proposed expected results into approved acceptance criteria.
5. Select a subset for sprint execution separately. A designed test case is not evidence of execution.

## Feature documents

| Module | Feature document | Scope | Priority |
|---|---|---|---|
| M01 | [Academy Creation and Onboarding](features/M01_academy_creation_onboarding.md) | In | P2 proposed |
| M02 | [Authentication and Session](features/M02_authentication_session.md) | In | P0 |
| M03 | [Roles and Approvals](features/M03_roles_approvals.md) | In | P1 |
| M04 | [Enrollment and Batches](features/M04_enrollment_batches.md) | In | P1 |
| M05a | [Question Bank — Manual Entry and Editing](features/M05a_manual_question_management.md) | In | P1 proposed |
| M05b | [AI Question Extraction](deferred/M05b_ai_question_extraction.md) | Deferred | P1 |
| M06 | [AI Explanations and Reasoning](features/M06_ai_explanations_reasoning.md) | In | P1 proposed |
| M07 | [Equation Converter](features/M07_equation_converter.md) | In | P2 proposed |
| M08 | [Test Paper Builder](features/M08_test_paper_builder.md) | In | P1 proposed |
| M09 | [Exam Scheduling](features/M09_exam_scheduling.md) | In | P0 auto-submit; other parts split |
| M10 | [Exam Taking](features/M10_exam_taking.md) | In | P0 |
| M11 | [Results and Analytics](features/M11_results_analytics.md) | In | P0 |
| M12 | [Re-attempt Requests](features/M12_reattempt_requests.md) | In | P2 proposed |
| M13 | [Genie AI Assistant](features/M13_genie_ai_assistant.md) | In | P1 |
| M14 | [Multilingual AI-Translated Exams](features/M14_multilingual_translation.md) | In | P2 |
| M15 | [Activity Logs and Error Tracking](features/M15_activity_logs.md) | In | P3 proposed |
| M16 | [Bug Reporting](features/M16_bug_reporting.md) | In | P3 proposed |
| M17 | [Pricing and Billing](features/M17_pricing_billing.md) | In | P3 |
| M18 | [Multi-tenancy and Data Isolation](features/M18_multitenancy_isolation.md) | In | P0 |
| M19 | [Subject Management](features/M19_subjects.md) | In | P1 proposed |

## Inventory status vocabulary

- **Design:** candidate test case drafted; review not complete.
- **Needs clarification:** a product rule, requirement or expected result is unknown.
- **Ready for review:** source basis and expected result are documented, pending reviewer approval.
- **Not Run:** approved test case not yet executed.
- **Pass / Fail / Blocked:** execution outcomes only; require dated run evidence.

No execution results are claimed in this package.

## Known source conflicts and decisions

- The prior `docs/modules.yaml`, Master Test Plan and ADR-0001/ADR-0004 marked M07, M13 and M14 deferred. The project owner has now corrected scope: M07, M13 and M14 are in scope; M05b alone remains deferred. ADR-0005 records the scope correction.
- The repository has different SUT version references (v1.1.0 in the master plan/public reconnaissance and v1.2.0 in the academy flow template). Record the actual footer version on each future test run; do not assume one version from these documents.
- M01 requirements include source-informed product rules that still need confirmation against approved requirements and current behavior. These are explicitly identified in its feature document.
- The application owner has reportedly given verbal authorization. The existing authorization document remains Draft; its detailed scope, dates, environment and test-type limits are not completed. This PR is design/documentation only.

## Out of scope / deferred

Only M05b — PDF/DOCX AI question extraction — is deferred from the feature inventory. It is retained in [the deferred register](deferred/M05b_ai_question_extraction.md) as an explicit coverage gap.

## Review checklist

- [ ] Feature list and scope are correct.
- [ ] Priorities are consistent with the current module register.
- [ ] Test cases accurately reflect product requirements.
- [ ] Expected results have evidence or are marked as questions.
- [ ] Cross-feature dependencies are represented.
- [ ] AI quota, privacy, security and live-test constraints are respected.
- [ ] M01 detail and the remaining feature inventories are reviewed.
