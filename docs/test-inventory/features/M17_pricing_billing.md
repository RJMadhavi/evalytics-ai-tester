---
module: M17
feature: Pricing and Billing
scope: in
module_priority: P3
inventory_status: Draft for review
related_stories: Public pricing reconnaissance and pricing-page page object; payment gateway internals are outside initial scope.
---

# M17 — Pricing and Billing

## 1. Purpose and scope

Identify the test coverage needed to verify **Pricing and Billing**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P3. Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** Public pricing reconnaissance and pricing-page page object; payment gateway internals are outside initial scope. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Plan display
2. Monthly/academic-year pricing
3. Seat calculator and limits
4. Plan selection handoff
5. Trial and upgrade/downgrade display
6. Billing calculation and content consistency

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC1601 | Display all configured plans | Pricing page | Open pricing page and inspect Solo, Academy, Pro and Enterprise cards. | All configured plans and descriptions display without omissions; exact plan matrix is verified against approved pricing. | UI / content |
| EVA-TC1602 | Switch monthly and academic-year billing | Pricing toggle | Switch billing period and compare displayed prices. | Prices and labels change according to approved pricing formula; academic year currently described as 10 months in reconnaissance. | Calculation |
| EVA-TC1603 | Seat calculator minimum and maximum | Known calculator bounds | Move sliders to min/max and use keyboard controls. | Displayed counts and totals match bounds and approved formula; slider labels are readable. | Boundary / accessibility |
| EVA-TC1604 | Seat calculator intermediate values | Several values across range | Change teacher/student counts and recalculate. | Totals update accurately and consistently. | Calculation |
| EVA-TC1605 | Verify plan comparison matrix | All plan cards | Compare included features and “Soon” labels. | Feature availability is consistent across cards and with approved plan definitions; known copy discrepancies are hypotheses to verify. | Content |
| EVA-TC1606 | Verify trial details | Trial plan | Review trial duration, limits and transition terms. | Displayed trial rules match owner-approved commercial policy; 15-day claim requires confirmation. | Business rule |
| EVA-TC1607 | Verify plan handoff to academy registration | Choose plan and proceed | Continue to M01 registration. | Selected plan and billing period are retained accurately if handoff exists. | Integration |
| EVA-TC1608 | Verify over-limit and upgrade messaging | Synthetic plan/seat state at limit | Attempt action beyond allowed seats or plan entitlement in a controlled environment. | App applies documented limit and displays correct upgrade/limit guidance; no charge is triggered unexpectedly. | Boundary / integration |

## 4. Open questions

1. Confirm authoritative prices, taxes, currency and academic-year multiplier.
2. Confirm seat definitions, min/max and over-limit behavior.
3. Confirm trial length and conversion/cancellation terms.
4. Is payment processing live, and is it explicitly in scope? Initial inventory excludes payment gateway internals.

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
