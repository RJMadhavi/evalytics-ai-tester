# ADR-0005: Restore equation converter, Genie and translation testing to scope

- **Status:** Accepted
- **Date:** 2026-12-06
- **Deciders:** Madhavi Joshi (project owner)
- **Supersedes:** Relevant scope statements in ADR-0001 and ADR-0004 for M07, M13 and M14 only
- **Does not supersede:** M05b extraction deferral; M06 reasoning scope in ADR-0004
- **Affects:** M05b, M06, M07, M13, M14; modules.yaml; Master Test Plan; README; AI evaluation and agent guardrails

## Context

ADR-0001 deferred AI-feature testing because of limited trial quota and the cost of building evaluation datasets. ADR-0004 subsequently restored M06 AI explanation reasoning while leaving M07 equation conversion, M13 Genie and M14 AI-translated exams deferred.

The project owner has now explicitly corrected the testing scope: Genie, AI translation and equation conversion must be tested as part of the application inventory. AI question extraction is the only deferred feature.

## Decision

1. **M05b — PDF/DOCX question upload and AI extraction remains deferred.**
2. **M06 — AI explanations and reasoning remains in scope**, following ADR-0004.
3. **M07 — Equation converter is in scope.**
4. **M13 — Genie AI assistant is in scope.**
5. **M14 — Multilingual AI-translated exams is in scope.**
6. Update `docs/modules.yaml`, the Master Test Plan and README to reflect this scope.
7. Create feature-level inventories for M06, M07, M13 and M14. Use feature-specific reference data, semantic checks, explicit rubrics and human review; do not rely only on exact string matching.
8. Do not allow agents to spend AI quota autonomously. Check `reports/quota-ledger.md`, confirm feature access, quota and cost limits, and follow the current owner-approval requirements before any AI-consuming run.
9. This decision changes test-design scope; it does not grant new permissions for live testing, cross-tenant probes, security testing, load testing, stress testing, or paid AI usage. Those remain subject to the applicable authorization and capacity rules.

## Consequences

- The master inventory covers M01–M18, with M05a in scope and M05b deferred.
- M07, M13 and M14 are no longer listed as deferred or untested-by-choice. They require test design, review, and later authorized execution.
- The prior estimates and sprint sequencing that assumed these features were deferred must be reviewed and re-estimated. This ADR does not invent replacement effort estimates or quota allocations.
- M13 creates an important data-grounding and tenant-isolation risk. Genie tests must use synthetic data and carefully controlled test tenants; cross-tenant probes require explicit authorization.
- M14 requires bilingual review and checks for mathematical/scientific meaning, formatting and exam structure.
- M07 requires semantic equivalence checks, not only checking that output text is produced.
- M05b remains excluded and must appear as deferred/untested in coverage reports.

## Alternatives considered

- **Keep M07, M13 and M14 deferred:** rejected by the project owner's updated scope decision.
- **Treat all AI features as deterministic exact-match tests:** rejected because outputs and valid representations may vary; use references, semantic checks and human review.
- **Allow autonomous agents to consume AI quota:** rejected because quota and cost are limited and must be controlled.

## Revisit when

The owner changes scope, quota/cost limits, or the product's AI feature behavior changes materially.
