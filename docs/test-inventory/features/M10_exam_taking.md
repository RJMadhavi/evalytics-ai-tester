---
module: M10
feature: Exam Taking
scope: in
module_priority: P0
inventory_status: Draft for review
related_stories: Academy flow AF-18; exam integrity rules in docs/test-design/source-informed-test-design.md.
---

# M10 — Exam Taking

## 1. Purpose and scope

Identify the test coverage needed to verify **Exam Taking**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P0. Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** Academy flow AF-18; exam integrity rules in docs/test-design/source-informed-test-design.md. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Eligibility and exam start
2. Instructions and question display
3. Answer entry and navigation
4. Autosave and recovery
5. Timer and submission
6. Language and device behavior

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC0901 | Start eligible scheduled exam | Approved student; active schedule; eligible batch | Open exam and start. | Correct exam begins once and attempt is associated with correct student. | Positive / P0 |
| EVA-TC0902 | Deny ineligible student | Unapproved or non-enrolled student | Attempt to open exam URL. | Access is denied by server; no attempt is created. | Negative / P0 |
| EVA-TC0903 | Display instructions before start | Exam with configured instructions | Open exam entry page. | Instructions and exam rules are displayed before attempt begins. | UI |
| EVA-TC0904 | Display all questions and options accurately | Paper with varied question content | Start exam and inspect question list/options. | Question text, options, numbering and any supported images/math render accurately. | Functional |
| EVA-TC0905 | Select and change an answer | Question with known options | Choose an option, then choose another before submit. | Latest permitted selection is recorded and displayed. | Positive |
| EVA-TC0906 | Navigate questions without losing answers | Multi-question paper | Answer questions and navigate forward/back. | Previously selected answers remain associated with correct questions. | Data integrity |
| EVA-TC0907 | Submit with unanswered questions | Leave some items blank | Submit before deadline. | Unanswered items are handled according to marking rules; no answer is fabricated. | Boundary |
| EVA-TC0908 | Verify autosave persistence | Autosave enabled; synthetic attempt | Answer question, wait for save, refresh or navigate away and back. | Saved answer persists; save status/error is visible if supported. | P0 / persistence |
| EVA-TC0909 | Recover after temporary network interruption | Controlled safe test setup | Disconnect briefly after answer, reconnect and inspect attempt. | No acknowledged saved answer is silently lost; recovery behavior matches product rule. | Resilience |
| EVA-TC0910 | Resume after disconnect or browser close | Active attempt; recovery policy confirmed | Close/reopen browser or reconnect using same account. | Attempt resumes or closes according to confirmed policy; timer remains server-controlled. | P0 / recovery |
| EVA-TC0911 | Verify timer and server-side deadline | Active attempt | Compare countdown with server schedule; change client clock in controlled test. | Client clock manipulation does not extend server deadline; timer behavior matches duration. | P0 / timing |
| EVA-TC0912 | Manual submission and confirmation | Active attempt with mixed answers | Click submit and confirm if confirmation step exists. | One submission is recorded and confirmation is displayed. | Positive |
| EVA-TC0913 | Automatic submission at expiry | Active attempt left open until deadline | Allow deadline to pass. | Attempt closes and submits once; result generation is triggered according to policy. | P0 / timing |
| EVA-TC0914 | Prevent duplicate or post-submit changes | Already submitted attempt | Submit again or attempt to alter answers/reopen. | No duplicate result or post-submit answer mutation occurs. | Security / integrity |

## 4. Open questions

1. Confirm supported question types and whether answer changes are allowed until submit.
2. Confirm autosave interval/trigger and offline queue behavior.
3. Confirm resume policy after disconnect/browser close.
4. Confirm whether language switch changes only text or also translated content.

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
