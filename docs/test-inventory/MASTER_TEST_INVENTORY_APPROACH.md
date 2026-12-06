# Evalytics — Master Test Case Inventory: Structure and Approach

**Status:** Draft for review  
**Sprint:** S01 — Test design and manual functional baseline  
**Scope:** Entire Evalytics application  
**Companion index:** [README](README.md)

## 1. Objective

Build a comprehensive, feature-based Master Test Case Inventory for Evalytics. It will be the central reference for test coverage, requirement traceability, risk review, sprint selection, automation planning, and future AI-assisted testing.

The master inventory is a long-term test-design asset. It is not an execution report and does not imply that any test has run or passed.

## 2. Inventory hierarchy

The inventory has three levels:

1. **Feature/module** — a distinct application capability.
2. **Subfeature** — a function or workflow within that capability.
3. **Test case** — reproducible preconditions, data, actions, and expected outcomes for one behavior.

Example: M02 Authentication → Login → valid credentials, invalid password, empty required fields. Example cases are design candidates until reconciled with requirements and the application.

## 3. Application feature sections

| Module | Feature | Scope | Module priority |
|---|---|---|---|
| M01 | Academy Creation and Onboarding | In scope | P2 (proposed) |
| M02 | Authentication and Session | In scope | P0 |
| M03 | Roles and Approvals | In scope | P1 |
| M04 | Enrollment and Batches | In scope | P1 |
| M05a | Question Bank — Manual Entry and Editing | In scope | P1 (proposed) |
| M05b | Question Upload and AI Extraction (PDF/DOCX) | Deferred | P1 |
| M06 | AI Explanations and Reasoning Quality | In scope | P1 (proposed) |
| M07 | Equation Converter | In scope | P2 (proposed) |
| M08 | Test Paper Builder | In scope | P1 (proposed) |
| M09 | Exam Scheduling | In scope | P0 (auto-submit); notifications/invites separately prioritized |
| M10 | Exam Taking | In scope | P0 |
| M11 | Results and Analytics | In scope | P0 |
| M12 | Re-attempt Requests | In scope | P2 (proposed) |
| M13 | Genie AI Assistant | In scope | P1 |
| M14 | Multilingual AI-Translated Exams | In scope | P2 |
| M15 | Activity Log and Error Tracking | In scope | P3 (proposed) |
| M16 | Bug Report Form | In scope | P3 (proposed) |
| M17 | Pricing and Billing | In scope | P3 |
| M18 | Multi-tenancy Isolation | In scope | P0 |

**Scope clarification:** The project owner has corrected the earlier scope decision: M07 Equation Converter, M13 Genie, and M14 AI Translation are in scope. M06 AI explanations remain in scope. Only M05b AI question extraction from PDF/DOCX is deferred. This scope correction is documented separately in ADR-0005 and reflected in the module register. M05a remains in scope.

## 4. Standard feature review categories

For each feature, identify applicable cases under:

A. Feature overview, actors, scope and dependencies  
B. Main functional workflows  
C. Positive scenarios  
D. Negative scenarios and error handling  
E. Boundary and edge cases  
F. Data validation, persistence and integrity  
G. Roles, permissions and security  
H. Integration with other features  
I. UI, accessibility and usability  
J. API and contract behavior, where endpoints are identified  
K. Non-functional behavior: compatibility, accessibility and performance, where applicable

Not every feature needs every category. The actual feature behavior determines the coverage.

## 5. AI-specific evaluation

AI-enabled features need evaluation criteria beyond simple deterministic UI assertions.

- **M06 — AI explanations:** correctness of final answer and intermediate reasoning, consistency with independently checked answer keys, ambiguity handling, subject-specific correctness, unsupported claims and repeatability.
- **M07 — Equation converter:** mathematical equivalence, symbol preservation, supported input/output formats, fractions, powers, subscripts, roots, matrices and rendering.
- **M13 — Genie:** intent understanding, grounding in authorized tenant data, numerical correctness, context, refusal behavior, prompt injection through user-controlled data, and cross-tenant leakage.
- **M14 — Translation:** semantic accuracy, numbers/units/formulas, subject terminology, formatting, completeness, language selection, and preservation of exam structure.

For AI tests record the input, feature/model/settings when available, reference answer or evaluation rubric, observed output, reviewer decision, and quota/cost impact. Avoid exact-string matching when valid outputs can vary.

## 6. Standard test case fields

Each detailed case should include:

| Field | Purpose |
|---|---|
| Test Case ID | Unique repository-wide ID, following the EVA-TC convention |
| Feature / Subfeature | Module and functional subdivision |
| Title | Behavior under test |
| Requirement / Story | Traceability to source requirement |
| Module priority | Existing module risk priority |
| Case priority | Set after case-level risk review; do not infer from module priority alone |
| Test type | Positive, negative, boundary, integration, security, AI evaluation, etc. |
| Preconditions | Required application state and account roles |
| Test data | Synthetic values and test accounts |
| Steps | Exact reproducible actions |
| Expected result | Observable result and its source/basis |
| Actual result | Filled only during execution |
| Status | Design / Needs clarification / Ready / Not Run / Pass / Fail / Blocked |
| Evidence | Safe screenshots, sanitized logs, API evidence |
| Automation candidate | Manual, Playwright UI, API, Python AI evaluation |
| Defect reference | Linked issue if a defect is confirmed |

Expected results must be supported by documented requirements, approved product rules, or verified behavior. Mark uncertainty explicitly; do not turn a guess into an assertion.

## 7. Traceability model

**Requirement → Module → User Story → Subfeature → Scenario → Test Case → Expected Result → Execution Evidence → Defect**

A case without a known requirement should be labeled exploratory or a proposed risk-based check, not falsely linked to a story.

## 8. Master inventory versus sprint execution

- **Master inventory:** all identified test cases for the full product, maintained over time.
- **Sprint execution plan:** the subset selected for a particular sprint based on risk, readiness, dependencies, available capacity and authorization.

The existence of a case in the master inventory does not mean it is committed to Sprint 1 or authorized for live execution.

## 9. Feature-by-feature workflow

For every module:

1. Review module register, master test plan, relevant stories, acceptance criteria, reconnaissance, and safe QA-repository artifacts.
2. Identify actors, subfeatures, entry points, state changes and dependencies.
3. Identify functional, negative, boundary, data, role, integration and non-functional scenarios.
4. Write detailed test cases with explicit source basis and uncertainty labels.
5. Review traceability and coverage; identify gaps and owner questions.
6. Identify automation candidates without promising automation before feasibility is checked.
7. Keep execution status and evidence separate from design.

## 10. Governance and execution boundary

The user has reported that the application owner gave verbal authorization to test. The repository's current `docs/governance/AUTHORIZATION.md` remains a draft with unfilled scope, dates, environments and permitted test types. Existing project guidance requires written scope confirmation for live write actions and specific approval/limits for security, load and stress testing.

This inventory PR is documentation only. It does not execute tests, submit forms, create accounts, use AI quota, perform security probes, or authorize any specific live test category. Record the verbal approval accurately; do not fabricate its date, duration, environment, limits or scope. Resolve the written record before activities that repository governance says require it.

Only synthetic data should be used. Do not commit credentials, private owner correspondence, real student information, session tokens, HAR files or sensitive security findings.

## 11. Feature sequence

The first detailed feature is **M01 — Academy Creation and Onboarding**. Subsequent feature documents follow module order. The deferred M05b document is retained to make the exclusion and future coverage gap visible.

---

**Working principle:** Build a complete, feature-based, traceable test inventory. Validate requirements before finalizing expected results, and keep the master inventory separate from sprint execution and test results.
