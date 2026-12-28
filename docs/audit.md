# Phase 0 repository audit

**2026-12-21 · main at 709b1d3 · static review only**

Keep the Python automation under [automation/](../automation/README.md). Its safety utilities and BDD pilot are reusable. **No case is ready for a live run.** The three IDs with explicit BDD bindings are all restricted, and the documented three-input startup path does not exist. No tests, collection, browser, preflight or tenant calls were made. No pass or failure claims follow from source inspection.

## Case baseline

Count distinct first-column EVA-TC IDs in the 18 [feature tables](test-inventory/features/) and compare with distinct ID cells in the [workbook](test-inventory/Evalytics_Master_Candidate_Test_Case_Inventory.xlsx). Use the reviewed feature files provisionally, pending owner confirmation.

| Module | Current rows | Module | Current rows | Module | Current rows |
|---|---:|---|---:|---|---:|
| M01 | 48 | M02 | 13 | M03 | 8 |
| M04 | 10 | M05a | 10 | M06 | 10 |
| M07 | 10 | M08 | 10 | M09 | 12 |
| M10 | 14 | M11 | 10 | M12 | 7 |
| M13 | 12 | M14 | 12 | M15 | 7 |
| M16 | 7 | M17 | 8 | M18 | 10 |

- **218 distinct current IDs** versus 217 in the workbook and the baseline stated by the inventory README and [S01 matrix](../sprints/sprint-01/p0-p1-test-readiness-matrix.md). Workbook-only TC0041 merged into TC0042. Feature-only TC0049 covers recovery and TC0113 split concurrent sessions from TC0112. Do not restore retired rows or count M05b.
- [M02 Gherkin](../automation/bdd/features/m02_authentication.feature) → [pytest-bdd bindings](../automation/ui/tests/test_m02_authentication_bdd.py) → LoginPage. TC0104 and TC0105 have one rejection scenario each. TC0106 has four validation scenarios. The fixture requests manual-only scopes for the first two and skips client validation. Six scenarios cover three IDs, leaving 215 without explicit BDD mappings. Story tests may overlap by intent.
- **Execution accounting** across feature IDs — 0 passed, 0 failed, 218 not run. All 218 have a common live block, a status overlapping the not-run count. See [BLOCKED.md](BLOCKED.md) for specific conflicts and conditional holds. Design priority, authorization and implementation are separate decisions.

## What exists and what needs repair

| Area | Evidence and assessment |
|---|---|
| Implemented offline | Nine test modules under automation/common/tests contain 129 test functions or methods before parametrization. They cover authorization, profiles, credential policy, secrets, guardrails, live windows, reporting, scoring and extraction. The local authorization CLI and fictional fixtures support offline review. Credential policy is a prototype. No deployed vault or shared usage ledger is established by these files. |
| Partial UI controls | [UI fixtures](../automation/ui/conftest.py) require live opt-in, a matching TOML profile and JSON host, session window and exam/contact confirmations, then per-test scopes, kill checks, request filtering and navigation pacing. They reject parallel workers, restrict login POST paths and handle 5xx and timeouts. Window checks are session-scoped. Continuous enforcement, unreachable-site and exposure stops, cross-run serialization and actual browser behavior remain unverified. |
| Broken scope match | The fixture requests “Automated UI testing”. [Exact aliases](../automation/common/authorization.py) include “automated ui and regression testing” while [§3](governance/AUTHORIZATION.md) says “Automated UI and regression”. Neither accepted spelling matches. Expect rejection before navigation. Preserve strict parsing and the original evidence. |
| Conflicting configuration | [agents.md](../agents.md) requires HTTPS TENANT_URL in config/allowed_hosts.yaml, which contains only a placeholder. Runtime instead uses EVALYTICS_BASE_URL, a fixed pilot profile and automation/config/allowed-hosts.json. Negative steps use separate EVALYTICS_* inputs. Local secret lookup permits keyring and prompts outside the required env/ignored .env contract. No positive credential preflight or reusable logged-in session exists. |
| Broken legacy integration | Both public smoke and create-academy suites import pages.* unlike the pilot's ui.pages.* and call open() without the origin required by BasePage. The former assumes home, pricing, login and registration. The latter includes legal-link xfail and gated submissions. Root ui/conftest.py expects missing root common.guardrails and describes a public default and looser pacing. Root common/reachability.py and its tests are separate. Keep these and the standalone dump_form.py out of the live path. |
| Missing operator path | Root requirements.txt, .env.example, framework.preflight, smoke marker and pytest-html dependency are absent. automation/requirements.txt uses ranges. pytest.ini discovers common and ui under automation. A redacted daily JSON summary can overwrite earlier runs and ignores write errors. It is no case-level HTML report. Safe failure evidence, traceability.md and handover.md remain outstanding. |
| Other assets | automation/ai_eval contains four PDF/truth pairs, generator and scorer for deferred extraction. Preserve as offline assets. Backlog has 3 epics, 16 stories and 2 tasks. scripts/ checks backlog, creates issues and measures story coverage against an absent test-cases/ path, so it cannot establish feature-row coverage. |

## History, documentation and CI

The base has 173 tracked files and 402 reachable commits. Early planning and the b84c956 scaffold were followed by removal of root tests, pages and setup files (5c19ba6, d8b1a62, 97f211c, f2853e3, 5440b4e). The later 0b59be1 scaffold and S0021 work explain the parallel layouts. Preserve the current automation lineage.

- [Sprint records](../sprints/) include S00 and S01 reviews and retrospectives, then S02 planning, notes and burndown. The root README still advertises Sprint 0. The Markdown and Word test plans, version changes, modules, recon, risk register, defect process and test design provide requirements history. Earlier broad plans and Claude.md cannot expand current authorization.
- PRs #35–36 split M02 and closed S01. #37–42 planned S02, reconciled automation and added BDD. #43–44 recorded owner limits and tightened guards. #45–49 added owner execution design, framework v1, templates, offline validation and vault policy. [ADRs 0001–0009](adr/) and [architecture docs](automation/) describe broader options than the implemented pilot. The subsequent agents.md, YAML and empty tracking files introduce a new operator contract. Keep prior records and use docs/decisions for future decisions.
- [CI](../.github/workflows/ci.yml) runs on PR open, ready, reopen or dispatch. No synchronize trigger. Markdown changes select lint. Python changes select common tests and M02 collection only. Root common/ and ui/ escape those filters. Workflow changes parse only ci.yml. No live job or BDD HTML upload. Revalidate manually after updates.
- Claude.yml handles mentions and claude-sprint.yml handles ceremonies. agent-run.yml is a separate manual/reusable Playwright MCP route with charter and authorization gates, QA secrets and evidence upload. No tracked charter, and AI-agent testing is declined. Do not dispatch it or reuse its credentials.

## Release boundary

[Owner authorization](governance/AUTHORIZATION.md) covers one named academy from 2026-12-13 through 2027-03-31. Require the intersection of the owner record, repository rules and current task. Only Monday–Saturday, 22:00–07:00 IST, never Sunday or during exams. Confirm emergency contact and exam schedule, one sequential browser and at least two seconds between navigations. Stop immediately for a page over five seconds, any 5xx, unreachability, owner request, unexpected impact or real data exposure. Notify privately with IST time and case. Respect §5 budgets and §8 reporting. No secrets, personal data or sensitive findings in artifacts.

The owner approved limited functional UI, regression, BDD and API testing, including GitHub Actions. The [roadmap](sprints/roadmap.md) requires a live functional pilot. A human operator must verify the complete case against current scope and satisfy the [execution gates](BLOCKED.md) before dispatch. AI-agent testing remains excluded.

## Sprint 03 reconciliation

[ID comparison](sprints/sprint-03.md) confirmed 218 distinct working cases and one missing historical priority, TC0113. See the [case matrix](traceability.md).

## Sprint 04 update

The historical scope and setup findings above describe Phase 0. [Sprint 04](sprints/sprint-04.md) reconciles the UI label and input names, retires the public probe and leaves live selection empty.

[Lifecycle records](../sprints/) now cover S00–04. See the [guide](sprint-working-guide.md) for the closure checks and limits of reconstructed evidence.

Sprint 05 adds [B7](traceability.md#scenario-bindings) in an isolated suite. The historical six-scenario audit predates this change. No live mapping was added.

### 2026-12-26 · Inventory change

The Markdown inventory now contains 219 cases including the approved M19 subject addition. The historical workbook predates this change. Creation coverage is offline only.

### 2026-12-27 · Manual login

One manual workflow targets the allowlisted academy through evalytics-functional. Environment protections remain unverified. See the [operator checklist](handover.md#manual-owner-login-pilot) for boundaries.

### 2026-12-27 · Reporting

Three partial live bindings share one login. The remaining 216 inventory IDs have no enabled live binding. See [traceability](traceability.md) for the per-case hold, including exclusions.

### 2026-12-28 · OwnerFlows

Six selectable smoke bindings now cover parts of four inventory IDs. The other 215 IDs have no live binding. No write access was added.

### 2026-12-28 · Manual question drafts

QuestionBank brings the selectable smoke coverage to nine checks across seven inventory IDs. 212 IDs have no live binding. No full question creation result has been recorded.
