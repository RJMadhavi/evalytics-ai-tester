---
module: M09
feature: Exam Scheduling
scope: in
module_priority: P0 for auto-submit; invite/notification subfeatures P2 per modules register
inventory_status: Draft for review
related_stories: Academy flow inventory AF-17; schedule rules in master test plan; exact story mapping pending.
---

# M09 — Exam Scheduling

## 1. Purpose and scope

Identify the test coverage needed to verify **Exam Scheduling**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P0 for auto-submit; invite/notification subfeatures P2 per modules register. Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** Academy flow inventory AF-17; schedule rules in master test plan; exact story mapping pending. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Schedule creation and validation
2. Availability window and eligibility
3. Warnings and notifications
4. Auto-submit and deadline integrity
5. Time zones and schedule changes

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC0801 | Schedule exam with valid future window | Published paper, batch, valid start/end | Create schedule with future start and end. | Schedule is saved with correct paper, batch and time window. | Positive |
| EVA-TC0802 | Reject end time before start time | Schedule with reversed dates/times | Attempt save. | Invalid window is rejected with clear feedback. | Negative |
| EVA-TC0803 | Reject missing required schedule data | Omit paper, batch, start or end as applicable | Attempt save. | Required schedule data is validated; no partial schedule is created. | Negative |
| EVA-TC0804 | Prevent exam start before opening time | Scheduled exam not yet open | Student attempts access before start. | Student cannot begin before the permitted window; server enforces rule. | Boundary / P0 |
| EVA-TC0805 | Allow exam during permitted window | Eligible student and active schedule | Open during the window. | Eligible student can start the correct exam. | Positive / integration |
| EVA-TC0806 | Prevent start after closing time | Schedule window closed | Student attempts start after close. | Late start is refused according to schedule rule. | Boundary / P0 |
| EVA-TC0807 | Verify 10-minute warning | Exam duration/window configured | Observe student experience at warning threshold. | Warning appears at the specified 10-minute point; channel and exact text to confirm. | Timing |
| EVA-TC0808 | Verify automatic submission at deadline | Active attempt with saved answers | Allow timer/window to expire without manual submit. | Attempt is submitted/closed automatically and results follow defined scoring path. | P0 / timing |
| EVA-TC0809 | Verify timezone display and server-time enforcement | Test timezone and server clock known | View schedule in configured timezone; compare start/end boundaries. | Displayed times and server enforcement agree with documented timezone policy. | Boundary |
| EVA-TC0810 | Verify daylight-saving transition | Schedule spanning DST change where relevant | Create and inspect schedule around DST boundary. | No unintended one-hour shift; exact timezone rule to confirm. | Boundary |
| EVA-TC0811 | Edit or cancel scheduled exam | Scheduled exam with no or some attempts | Edit/cancel using authorized teacher role. | Allowed changes follow state-dependent policy; started exam impact is explicit. | Workflow |
| EVA-TC0812 | Verify invitations and notification behavior | Dedicated test mailboxes; mail approval/configuration | Schedule exam and inspect generated notifications. | Only intended recipients receive correct schedule details; no real recipients or bulk email. | Integration / P2 |

## 4. Open questions

1. Confirm timezone source and daylight-saving handling.
2. Confirm whether 10-minute warning is in-app, email or both.
3. Confirm edit/cancel rules after students start.
4. Confirm invitation/notification recipients and email suppression for test tenants.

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
