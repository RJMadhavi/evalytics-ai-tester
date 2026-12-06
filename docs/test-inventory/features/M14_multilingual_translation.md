---
module: M14
feature: Multilingual AI-Translated Exams
scope: in
module_priority: P2
inventory_status: Draft for review
related_stories: AF-21 in academy flow inventory; source-informed design lists English, Hindi, Marathi and Kannada; exact story mapping pending.
---

# M14 — Multilingual AI-Translated Exams

## 1. Purpose and scope

Identify the test coverage needed to verify **Multilingual AI-Translated Exams**. This document is a design inventory, not a test execution report. All test data must be synthetic and all live write/security/AI-quota actions must comply with the approved test scope.

**Module priority:** P2. Individual case priorities remain to be assessed; module priority does not automatically set every case priority.

**Source basis:** AF-21 in academy flow inventory; source-informed design lists English, Hindi, Marathi and Kannada; exact story mapping pending. Validate the exact requirements and acceptance criteria before treating candidate expected results as final.

## 2. Subfeature breakdown

1. Language selection
2. Translation completeness and accuracy
3. Math/science preservation
4. Exam structure and formatting
5. Fallback and consistency

## 3. Candidate detailed test cases

The expected results below are candidate oracles. Where a product rule is not specified, the case explicitly requires confirmation rather than assuming behavior. Actual result, execution status and evidence are intentionally not populated.

| Test Case ID | Scenario | Preconditions / test data | Steps (summary) | Expected result / oracle | Test type |
|---|---|---|---|---|---|
| EVA-TC1301 | Select each supported language | Exam with language selector | Switch among English, Hindi, Marathi and Kannada if available. | Only supported languages are offered and selection is applied to correct exam. | Functional |
| EVA-TC1302 | Translate a simple question accurately | Human-reviewed source and translation reference | Translate a short question and compare meaning. | Meaning, instructions and answer intent are preserved; bilingual review records rating. | AI quality |
| EVA-TC1303 | Preserve numbers, units and symbols | Question with measurements, percentages and units | Translate and compare tokens/values. | Numbers, signs, units and relationships are unchanged unless locale formatting is explicitly specified. | AI / technical |
| EVA-TC1304 | Preserve mathematical expressions and LaTeX | Question with fractions, exponents, equations and variables | Translate and render translated exam. | Mathematical expression remains equivalent and renders correctly; symbols are not translated or corrupted. | AI / math |
| EVA-TC1305 | Preserve chemistry and scientific terminology | Synthetic science question with formulas and terms | Translate and compare with subject expert reference. | Chemical formulas, symbols and scientific meaning remain correct. | AI / subject |
| EVA-TC1306 | Verify completeness and no omitted text | Multi-paragraph question with options/instructions | Translate and compare all source components. | Question, options, directions and labels are all present; no untranslated segment except expected proper nouns/symbols. | Completeness |
| EVA-TC1307 | Preserve question/option association | Paper with multiple questions and options | Translate paper and compare ordering/mapping. | Every translated option remains attached to correct question and original option identity. | Data integrity |
| EVA-TC1308 | Verify Devanagari and Kannada rendering | Hindi, Marathi and Kannada sample content | View on supported browsers/devices and print/preview if supported. | Glyphs render without missing characters, clipping or broken line layout. | UI / compatibility |
| EVA-TC1309 | Handle mixed-language content | Question with English terms embedded in regional language | Translate and inspect technical terms/proper nouns. | Mixed-language handling follows glossary/product policy; meaning remains intact. | AI quality |
| EVA-TC1310 | Handle translation failure or quota exhaustion | Mocked failure or approved quota test | Request translation under failure condition. | Clear recoverable message; original exam remains intact and no partial translation is presented as complete. | Resilience |
| EVA-TC1311 | Compare original and translated exam structure | Same paper in source and target languages | Compare question count, marks, timing, options and sections. | Structure and scoring metadata remain identical unless explicitly configured otherwise. | Integration / data |
| EVA-TC1312 | Verify role and tenant access to translated content | Two synthetic tenants and role accounts | Attempt to view translated content from unauthorized account/tenant. | Only permitted users in owning tenant can access translation and source text. | Security / M18 |

## 4. Open questions

1. Confirm supported languages and direction of translation.
2. Is translation performed at paper creation, per exam, or on demand?
3. Are teacher edits to translated text supported?
4. What quota/cost and human review expectations apply?
5. How are unsupported fonts and mixed-language content handled?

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
