---
module: M11
feature: Results and Analytics
scope: in
module_priority: P0
inventory_status: Draft for review
related_stories: Master test plan; source-informed design and exam-flow AF-19; story mapping pending.
---

# M11 — Results and Analytics

## 1. Purpose and scope

Identify the test coverage needed to verify **Results and Analytics**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P0. Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** Master test plan; source-informed design and exam-flow AF-19; story mapping pending. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Scoring and marking
2. Result visibility and review
3. Teacher analytics
4. Leaderboard and history
5. Data integrity and recalculation

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC1001 | Score all-correct attempt | Reference paper and independently calculated key | Compare app result for all correct answers with reference scorer. | Score, correct count and percentage match reference rules. | P0 / oracle |
| EVA-TC1002 | Score all-incorrect attempt | Reference paper and marking scheme | Submit all incorrect answers. | Wrong count and penalty/score match configured scheme. | P0 / oracle |
| EVA-TC1003 | Score unanswered attempt | Reference paper | Submit with all or some unanswered. | Unanswered count and score treatment match confirmed rules; source-informed scorer treats unanswered as zero. | P0 / oracle |
| EVA-TC1004 | Score mixed and boundary answers | Known answer patterns and unusual marks | Run mixed answer patterns and compare with independent scorer. | Score, counts, percentage and rounding match reference calculation. | P0 / oracle |
| EVA-TC1005 | Apply partial or negative marking if supported | Paper configured with relevant marking rules | Submit representative responses. | Scoring follows selected paper settings; unsupported schemes are not assumed. | Boundary |
| EVA-TC1006 | Verify correct-answer review | Submitted exam with answer key visibility policy | Open review as student/teacher. | Correct answers and explanations are displayed only when permitted and match key. | Functional / permission |
| EVA-TC1007 | Verify student/result association | Multiple synthetic students and attempts | Open each result from student and teacher views. | Each result belongs to correct student, academy and exam. | P0 / data |
| EVA-TC1008 | Verify teacher analytics aggregates | Known set of synthetic results | Compare totals, averages and pass rate with independent calculation. | Displayed aggregates match underlying result set and documented filters. | P0 / analytics |
| EVA-TC1009 | Verify ranking, ties and history | Synthetic results with tied scores and multiple exams | Inspect leaderboard and student history. | Ordering, ties, filters and historical records follow confirmed ranking policy. | Boundary |
| EVA-TC1010 | Prevent premature or unauthorized result visibility | Unsubmitted attempt and unauthorized role | Attempt to view result before submit or as another user. | Results remain hidden until allowed and are accessible only to authorized users. | Security / P0 |

## 4. Open questions

1. Confirm partial/negative marking and rounding rules per paper/subject.
2. Confirm when results become visible to student and teacher.
3. Confirm tie ranking and leaderboard filtering rules.
4. Confirm whether regrading changes historical analytics and notifications.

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
