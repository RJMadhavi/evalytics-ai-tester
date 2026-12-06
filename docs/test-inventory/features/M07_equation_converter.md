---
module: M07
feature: Equation Converter
scope: in
module_priority: P2 (proposed)
inventory_status: Draft for review
related_stories: No confirmed feature-specific story found during initial inventory review; create/map story after requirements review.
---

# M07 — Equation Converter

## 1. Purpose and scope

Identify the test coverage needed to verify **Equation Converter**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P2 (proposed). Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** No confirmed feature-specific story found during initial inventory review; create/map story after requirements review. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Supported source formats
2. Mathematical syntax and symbol fidelity
3. Conversion output and preview
4. Complex expressions
5. Error handling and accessibility

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC0601 | Convert basic arithmetic expression | Supported source format and known expression | Enter a simple expression and run conversion. | Output represents the same mathematical expression in supported target syntax. | Positive / equivalence |
| EVA-TC0602 | Convert fractions and mixed numbers | Reference expressions with nested fractions | Convert and preview. | Numerator, denominator and grouping are preserved without ambiguity. | Math fidelity |
| EVA-TC0603 | Convert exponents, roots and subscripts | Expressions with powers, square roots and indices | Convert and inspect output/rendering. | Exponent/root/subscript relationships are preserved. | Math fidelity |
| EVA-TC0604 | Convert Greek letters and special symbols | Expressions with alpha, beta, pi, theta, infinity, inequalities | Convert each expression. | Symbols map to mathematically equivalent target notation; unsupported symbols are reported. | Boundary |
| EVA-TC0605 | Convert nested parentheses and precedence | Expression with nested grouping and operations | Convert and compare parse structure. | Operator precedence and parentheses remain equivalent. | Math correctness |
| EVA-TC0606 | Convert matrices, vectors or aligned expressions | Only if current feature claims support | Convert representative structures. | Rows, columns, separators and alignment are preserved; unsupported structures are explicitly rejected. | Complex format |
| EVA-TC0607 | Convert Unicode and image inputs | Use supported Unicode/image input only after support confirmed | Submit input and inspect conversion. | Recognized expression is preserved; image/OCR capability is not assumed until confirmed. | Format / clarification |
| EVA-TC0608 | Handle empty, malformed or unsupported input | Empty and malformed examples | Submit each input. | Clear validation or recoverable error; no incorrect output presented as successful conversion. | Negative |
| EVA-TC0609 | Preview, edit and reconvert output | Valid converted expression | Preview, edit source and reconvert. | Preview corresponds to latest input; stale output is not shown. | UI / state |
| EVA-TC0610 | Evaluate conversion accuracy over corpus | Hand-built reviewed expression corpus | Run supported conversions and compare semantic structure with reference. | Report exact/semantic accuracy, failures by expression class, and human-reviewed equivalence. | AI evaluation |

## 4. Open questions

1. What input formats are supported (Unicode, image, OMML, typed text)?
2. What output formats are supported (LaTeX or others)?
3. Are images/OCR supported in the current feature?
4. What is the supported mathematical grammar and known limitation list?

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
