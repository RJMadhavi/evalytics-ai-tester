# Evalytics QA: Agile Test Project

[![CI](https://github.com/RJMadhavi/evalytics-ai-tester/actions/workflows/ci.yml/badge.svg)](https://github.com/RJMadhavi/evalytics-ai-tester/actions) ![Status](https://img.shields.io/badge/status-Sprint%200-blue) ![SUT](https://img.shields.io/badge/SUT-Evalytics%20v1.1.0-lightgrey)

This project tests [Evalytics](https://evalytics.in), an AI-powered online exam portal for coaching academies. It combines manual and automated testing across functional, API, security, performance, accessibility and AI-reasoning areas, and finishes by setting up AI agents that test the application.

> **Authorization:** Testing is performed with the permission of the Evalytics owner, and load testing only within limits he confirms in writing. See [`docs/governance/AUTHORIZATION.md`](docs/governance/AUTHORIZATION.md) for scope and permitted test types. Testing is limited to my own QA academies using synthetic data only. No real student data is accessed, stored or published.

## Goals

1. **Functional testing:** verify every module of the app against its documented behaviour.
2. **Unit testing:** unit tests for this repo's own test utilities, scorers and agent code, and for the app's pure logic (scoring, window and enrollment rules). The app's source is shared for review only and is never copied into this repo.
3. **Load testing:** measure behaviour under expected concurrent use, such as a class taking an exam at once. There is no staging environment, so this runs on dedicated QA academies in gradual steps (target up to 500 students), within the capacity rules and only as far as the owner confirms in writing.
4. **Stress testing (deferred):** find where the app degrades as load grows beyond normal. Not run while there is no staging environment, and never against production (see ADR-0002).
5. **Security testing:** authorized and non-destructive checks of authentication, authorization, session handling, lockout and tenant isolation.
6. **Testing the underlying AI functionality (narrowed):** the reasoning of the AI's step-by-step solutions to Math, Physics, Chemistry and Biology problems is tested (see ADR-0004). Upload and extraction, equation conversion, translation and the Genie assistant are out of scope for now (see ADR-0001).
7. **Accessibility testing:** WCAG 2.2 AA checks, automated and manual, including keyboard and screen-reader use.
8. **API testing:** contract, negative and authorization tests on the endpoints the app uses.
9. **AI agents for testing:** set up agents that test the existing features and also pick up new ones as the app changes, and benchmark them against the scripted tests.

## How this project works

The repo is a Git-based "Jira": every work item is a Markdown file with YAML front matter, changed through pull requests. Sprints are tracked on the **EvalyticsQA** GitHub Project board.

| Jira concept            | Where it lives       | ID           |
| ----------------------- | -------------------- | ------------ |
| Epic                    | `backlog/epics/`     | `EVA-E##`    |
| Story                   | `backlog/stories/`   | `EVA-S####`  |
| Task                    | `backlog/tasks/`     | `EVA-T####`  |
| Bug (defect in the SUT) | `backlog/bugs/`      | `EVA-B####`  |
| Spike                   | `backlog/spikes/`    | `EVA-SP####` |
| Test case               | `test-cases/`        | `EVA-TC####` |
| Test run                | `reports/runs/`      | `EVA-TR####` |
| Sprint                  | `sprints/sprint-NN/` | `S##`        |

Work is organised in Scrum-style sprints, each with a plan, review, retro and burndown under `sprints/`. The project runs as a fast-track: ten sprints of 1 to 3 working days each, about 22 working days in total (test plan, section 9.4). Commits follow Conventional Commits and reference item IDs, for example `test(exam): add auto-submit deadline spec [EVA-S0012]`.

## Repository layout

```text
docs/          Test plan, module list (modules.yaml), estimates, governance (authorization, capacity rules), risk register, ADRs
backlog/       Epics, stories, tasks, bugs, spikes
sprints/       Per-sprint plan, review, retro, burndown
test-cases/    Manual and automated case specifications
charters/      Exploratory and agent charters
automation/
  ui/          Playwright UI tests
  api/         API and contract tests
  performance/ Load scripts (stress scripts only if a staging environment appears)
  ai-eval/     Question sets, reference solutions and scorers for the AI reasoning evaluation
  agents/      Agent harness, prompts, guardrails
scripts/       Helper scripts (for example coverage_check.py)
reports/       Run summaries and dashboards
.github/       Issue/PR templates and CI workflows
```

## Test approach at a glance

- **Risk-based:** tenant isolation, exam timing and scoring, and authentication are the highest priority.
- **AI features:** non-deterministic output is evaluated with a hand-made question set that has reference solutions, deterministic answer checks and rubric scoring with human review, rather than exact-match assertions. Only the reasoning of generated solutions is tested for now (ADR-0001, ADR-0004).
- **Performance:** load tests are scripted, throttled and gradual (target up to 500 students, only as far as the owner approves in writing), with abort rules. Stress testing is deferred while there is no staging environment.
- **AI agents:** built in stages after the scripted baseline exists, so there is ground truth to measure them against.

Full detail: [`docs/testplan/TEST-PLAN.md`](docs/testplan/TEST-PLAN.md)

## Out of scope for now

These modules are not being tested. They will be listed as untested in the final report, not as passed.

| Module                                            | Reason                                                                                   |
| ------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| M05b Question upload and AI extraction (PDF/DOCX) | AI feature, deferred (ADR-0001). Questions are entered by hand instead (M05a, in scope). |
| M07 Equation converter                            | AI feature, deferred (ADR-0001)                                                          |
| M13 Genie AI assistant                            | AI feature, deferred (ADR-0001)                                                          |
| M14 Multilingual (AI-translated exams)            | AI feature, deferred (ADR-0001)                                                          |

M06 AI explanations is in scope for reasoning quality only (ADR-0004). Run `python scripts/coverage_check.py` for the live list.

## Agent testing roadmap

| Stage | Description                                                                                                                                                                             | Status      |
| ----- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------- |
| A1    | Agent-assisted test authoring                                                                                                                                                           | Not started |
| A2    | Agent-executed scripted charters                                                                                                                                                        | Not started |
| A3    | Persona-based exploratory agents                                                                                                                                                        | Not started |
| A4    | Oracle agents that check scoring, results and analytics against hand-calculated answer keys, and AI-generated solutions against reference solutions (other AI-feature oracles deferred) | Not started |
| A5    | Orchestrated multi-agent nightly run in CI, including checks on newly released features                                                                                                 | Not started |

Agent guardrails: domain allow-list, action allow-list (no account deletion or payment, no upload, Genie or translation, and no AI explanation generation outside the planned evaluation run), rate and spend caps, kill switch, observe-and-report only.

## Project status

| Sprint | Theme                                        | Status      |
| ------ | -------------------------------------------- | ----------- |
| S0     | Foundations and recon                        | Partially achieved — closed with carryovers |
| S1     | Test design and manual functional baseline   | In progress (2026-11-28 to 2026-12-07) |
| S2     | Automation framework and P0 smoke            | Planned     |
| S3     | P0/P1 functional automation                  | Planned     |
| S4     | Security and API                             | Planned     |
| S5     | AI reasoning evaluation (M06 only, ADR-0004) | Planned     |
| S6     | Cross-browser and accessibility              | Planned     |
| S7     | Load testing (stress deferred, ADR-0002)     | Planned     |
| S8     | Agents A1 to A3                              | Planned     |
| S9     | Agents A4 to A5 and hardening                | Planned     |

Estimates are re-baselined after Sprint 0. See the test plan, section 9.

## Responsible testing

- Only my own QA academies (including dedicated load-test academies) are tested, with synthetic data and dedicated test mailboxes.
- Automation is throttled to avoid affecting server capacity or real users, and follows the rules in [`docs/governance/CAPACITY-RULES.md`](docs/governance/CAPACITY-RULES.md).
- There is no staging environment. Load and security testing run on my own QA academies within limits agreed with the owner, load limits are confirmed in writing before any load test, and stress testing is not run.
- AI features are used only where planned: AI explanations are generated in planned evaluation runs within the quota the owner agrees. Upload, Genie, equation conversion and translation are not used.
- Security findings are kept private and disclosed to the owner before anything is published. Public write-ups redact tenant-specific details.

## Sprint working guide

See [Practical guide to working with sprints](docs/sprint-working-guide.md) for what to record in `plan.md`, `notes.md`, `burndown.csv`, `review.md` and `retro.md`. Sprint 0 is the worked example.

## Documentation

- [Master Test Plan](docs/testplan/TEST-PLAN.md)
- [Authorization and scope](docs/governance/AUTHORIZATION.md)
- [Capacity rules for automation](docs/governance/CAPACITY-RULES.md)
- [Module list and scope](docs/modules.yaml)
- [Sitemap (recon)](docs/recon/sitemap.md)
- [Student workflows (recon)](docs/recon/student-workflows.md)
- [Risk register](docs/risk-register.md)
- [Architecture decision records](docs/adr)

## About

Built by **Madhavi Joshi**. This project is independent and is not an official Evalytics repository. Test findings reflect the app at the version noted in each run.

## License

Test code and documentation are released under the MIT License (see `LICENSE`). This license does not cover the Evalytics application or its content.
