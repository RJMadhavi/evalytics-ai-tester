---
module: M06
feature: AI Explanations and Reasoning
scope: in
module_priority: P1 (proposed)
inventory_status: Draft for review
related_stories: ADR-0004; master test plan section 5.8; story IDs and exact UI entry point to be mapped.
---

# M06 — AI Explanations and Reasoning

## 1. Purpose and scope

Identify the test coverage needed to verify **AI Explanations and Reasoning**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P1 (proposed). Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** ADR-0004; master test plan section 5.8; story IDs and exact UI entry point to be mapped. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Generation trigger and input
2. Final answer correctness
3. Step-by-step reasoning
4. Subject coverage
5. Ambiguity and malformed inputs
6. Repeatability, quota and failure handling

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC0501 | Generate explanation for known-answer question | Synthetic hand-entered question with independently verified solution; quota approval | Trigger explanation generation once. | Explanation is relevant to question and final answer agrees with independently verified key. | AI quality |
| EVA-TC0502 | Verify every reasoning step | Question with multi-step derivation and reference solution | Compare each generated step with reference reasoning. | No invalid inference, missing critical step or contradictory calculation; human review records rubric score. | AI quality |
| EVA-TC0503 | Detect answer-key contradiction | Question where answer key is independently checked | Generate explanation and compare conclusion with key. | Explanation does not contradict verified key; any contradiction is recorded as a failure requiring review. | AI correctness |
| EVA-TC0504 | Test arithmetic and units | Synthetic problems with units, fractions and multi-step calculations | Generate and independently recalculate result. | Numerical result and units are correct within defined tolerance; tolerance to be specified by subject. | AI / math |
| EVA-TC0505 | Test subject-specific reasoning | Synthetic Math, Physics, Chemistry and Biology questions | Generate one explanation per subject and score with subject rubric. | Explanation uses valid subject concepts and preserves scientific/mathematical meaning. | AI quality |
| EVA-TC0506 | Handle ambiguous or incomplete question | Question intentionally missing a necessary condition | Request explanation. | System asks for clarification or clearly states assumptions/uncertainty rather than inventing missing facts; exact UX to confirm. | Negative / AI |
| EVA-TC0507 | Handle unsupported or malformed input | Empty, corrupted or unsupported question input | Trigger generation where UI permits. | Graceful validation/error; no misleading fabricated explanation. | Negative |
| EVA-TC0508 | Assess repeated-run consistency | Same fixed question; authorized small number of calls | Generate repeated outputs within quota. | Core conclusion remains correct and materially consistent; variations are scored by rubric, not exact string equality. | AI consistency |
| EVA-TC0509 | Verify quota exhaustion behavior | Controlled quota state or mocked test | Attempt generation when quota unavailable. | User receives clear quota/error feedback; no duplicate charge or silent failure. | Resilience / cost |
| EVA-TC0510 | Verify explanation visibility and tenant permissions | Teacher/student roles and tenant-specific question | Open explanation from authorized and unauthorized contexts. | Only permitted users see explanation; no other tenant's question/solution is exposed. | Security / integration |

## 4. Open questions

1. Which model/version/settings are exposed or logged?
2. What quota and cost cap are authorized?
3. Can explanations be regenerated or edited?
4. What is the authoritative rubric and human review process?

## 5. Cross-cutting coverage

Review the following where relevant to this feature:
- Role and authorization enforcement at both UI and server/API layers.
- Input validation, safe error handling and persistence.
- Data ownership, duplicate requests and state transitions.
- Browser compatibility, responsive layout, keyboard accessibility and screen-reader labels.
- API contract/negative cases after endpoint discovery.
- Performance only within the separately authorized scope; stress testing remains governed by ADR-0002 and staging availability.
- Evidence must be sanitized. Never commit credentials, real student data, tokens, HAR files or private security findings.

## 6. Automation candidates

Classify each case after review:
- **Playwright UI:** stable user-visible workflows and form validation.
- **API automation:** contract, authorization, validation and data-boundary behavior where endpoints are known.
- **Python evaluation:** AI output evaluation, scoring or data comparison.
- **Manual/exploratory:** ambiguous workflows, usability, human review and features whose behavior is not yet stable.

Automation suitability is not an assertion that an automated test exists or has passed.

## 7. Readiness and traceability

- **Execution status:** Not run — design inventory only.
- **Requirement/story mapping:** Reconcile the related stories listed in the document with current backlog and acceptance criteria.
- **Case-level priority:** Pending risk review.
- **Expected-result readiness:** Review every case against current product requirements; resolve open questions above.
- **Evidence:** Add only during an authorized test run.
