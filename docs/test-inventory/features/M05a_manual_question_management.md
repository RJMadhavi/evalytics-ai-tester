---
module: M05a
feature: Question Bank — Manual Entry and Editing
scope: in
module_priority: P1 (proposed)
inventory_status: Draft for review
related_stories: Academy flow inventory AF-13 and AF-14; exact story IDs to be mapped.
---

# M05a — Question Bank — Manual Entry and Editing

## 1. Purpose and scope

Identify the test coverage needed to verify **Question Bank — Manual Entry and Editing**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P1 (proposed). Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** Academy flow inventory AF-13 and AF-14; exact story IDs to be mapped. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Question creation
2. Question content and options
3. Correct answer and difficulty
4. Editing and deletion
5. Question reuse and exam linkage

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC0401 | Create a valid manual MCQ | Authorized teacher; synthetic question | Enter question text, options, correct answer and required metadata; save. | Question is saved and appears in the correct academy question bank. | Positive |
| EVA-TC0402 | Require question text | Leave question text blank | Attempt save. | Question is not saved; clear validation appears. | Negative |
| EVA-TC0403 | Validate option count and empty options | Try missing, duplicate or blank options | Save each invalid question. | Question follows confirmed option-count/content rules; exact supported formats require confirmation. | Negative / boundary |
| EVA-TC0404 | Set correct answer | Valid MCQ with one correct option | Select correct option and save; reopen question. | Selected answer persists and is displayed accurately to authorized teacher. | Data integrity |
| EVA-TC0405 | Set difficulty and section/chapter | Valid question and available metadata | Choose each difficulty and section value; save. | Metadata is retained and searchable/filterable; known tags E/M/H require current validation. | Positive |
| EVA-TC0406 | Edit existing question | Existing unused synthetic question | Change text/options/answer and save. | Changes persist; updated question is shown correctly. | Positive / update |
| EVA-TC0407 | Prevent or govern editing a question used in an exam | Question linked to draft and/or published paper | Attempt edit under each state. | Application protects exam integrity according to confirmed policy; behavior needs owner confirmation. | Boundary / integration |
| EVA-TC0408 | Attach image to question | Supported synthetic image | Upload/attach and preview image. | Image is associated with correct question and rendered safely; file types/limits TBD. | Integration |
| EVA-TC0409 | Delete or archive a question | Unused synthetic question; deletion approval | Delete/archive and inspect references. | Question lifecycle and dependent-paper behavior match product rules; destructive action is controlled. | Destructive |
| EVA-TC0410 | Reuse question in multiple papers | Saved synthetic question | Add same question to two draft papers. | Reuse works without unintended duplicate or cross-tenant reference; behavior matches product design. | Integration / data |

## 4. Open questions

1. Are exactly four MCQ options required, or are other question types supported?
2. Can a question have multiple correct answers?
3. What are the supported image/file formats and size limits?
4. What happens to questions already used by a published exam when edited/deleted?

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
