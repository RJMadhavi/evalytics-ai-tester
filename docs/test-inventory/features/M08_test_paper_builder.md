---
module: M08
feature: Test Paper Builder
scope: in
module_priority: P1 (proposed)
inventory_status: Draft for review
related_stories: Academy flow inventory AF-15 and AF-16; exact story mapping pending.
---

# M08 — Test Paper Builder

## 1. Purpose and scope

Identify the test coverage needed to verify **Test Paper Builder**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P1 (proposed). Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** Academy flow inventory AF-15 and AF-16; exact story mapping pending. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Manual question selection
2. Random selection and distribution
3. Paper settings and marking
4. Save, edit and reuse
5. Question/tenant integrity

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC0701 | Build paper by manually selecting questions | Teacher; saved questions in own academy | Select a set of questions and create draft paper. | Only selected questions are included, with no unintended omissions or duplicates. | Positive |
| EVA-TC0702 | Build paper using random selection | Question bank with known chapters and difficulty tags | Specify count and selection criteria; generate paper. | Selected set satisfies confirmed count and distribution constraints. | Positive / random |
| EVA-TC0703 | Handle insufficient eligible questions | Request more questions than eligible pool contains | Generate paper. | App gives clear feedback or follows documented partial-fill behavior; no silent violation of requested constraints. | Boundary |
| EVA-TC0704 | Validate paper title and required settings | Leave required fields blank or invalid | Attempt save. | Required fields are validated; no incomplete paper is published. | Negative |
| EVA-TC0705 | Set duration and marking scheme | Known positive/negative marks and duration | Configure values and save. | Configured values persist and are used by scheduling/exam/scoring; rules align with M11. | Data / integration |
| EVA-TC0706 | Check difficulty and chapter coverage | Known inventory by chapter/difficulty | Build paper with a mixed distribution. | Actual paper composition matches selected criteria; distribution is auditable. | Coverage |
| EVA-TC0707 | Prevent duplicate question selection | Paper selection includes repeated candidate | Attempt to add same question twice. | Duplicate handling follows product rule; unintended duplicates are prevented or explicitly allowed by design. | Negative |
| EVA-TC0708 | Save and reopen draft paper | Valid draft paper | Save, leave page and reopen. | Paper and all settings/questions persist accurately. | Persistence |
| EVA-TC0709 | Reuse/copy an existing paper | Existing paper and target context | Use reuse/duplicate feature if available. | Copied paper is independent or linked exactly as documented; editing one does not unexpectedly alter another. | Integration |
| EVA-TC0710 | Protect paper across roles and tenants | Teacher A/B and two test academies | Attempt access/edit using unauthorized role/tenant. | Only authorized users in owning tenant can access or change paper. | Security / M18 |

## 4. Open questions

1. Confirm supported question types and selection constraints.
2. Confirm chapter/difficulty distribution rules and randomization semantics.
3. Confirm default marks, negative marks, duration and rounding rules.
4. Confirm whether published papers can be edited.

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
