# Evalytics QA: Agile Test Project

[![CI](https://github.com/RJMadhavi/evalytics-ai-tester/actions/workflows/ci.yml/badge.svg)](https://github.com/RJMadhavi/evalytics-ai-tester/actions) ![Status](https://img.shields.io/badge/status-Sprint%200-blue) ![SUT](https://img.shields.io/badge/SUT-Evalytics%20v1.1.0-lightgrey)

This project tests [Evalytics](https://evalytics.in), an AI-powered online exam portal for coaching academies. It combines manual and automated testing across functional, API, security, performance, accessibility and AI-feature areas, within the owner's written authorization.

> **Authorization:** The owner provided formal written authorization by email dated 2026-12-13. Testing is limited to `https://madhavis-academy.evalytics.in` and the approved scope, time window, rate, volume, concurrency, data and stop limits. Load, spike, stress, soak, vulnerability scanning, penetration testing, automated security tools, production tenant-isolation testing, AI-agent testing and parallel execution are not authorized. See [Authorization and scope](docs/governance/AUTHORIZATION.md).

## Goals

1. **Functional testing:** verify approved workflows in the fixed Madhavi's Academy tenant.
2. **Unit testing:** unit tests for this repo's own test utilities, scorers and framework code. The Evalytics application repository remains read-only.
3. **API testing:** functional API checks within the owner's limit of 1 request/second and 500 requests/day.
4. **Performance checks:** low-volume API performance checks and browser performance / Lighthouse / Core Web Vitals audits within the owner's limits; no more than 30 minutes per session and no more than 20 browser audits/day.
5. **Manual security checks:** login, session, roles, password reset and input validation only, within Madhavi's Academy. No automated security tools.
6. **AI/LLM feature testing:** approved feature evaluation using mocked or recorded responses wherever possible, within 30 calls/day, 300 calls/month and Rs. 500/month.
7. **Regression and BDD automation:** sequential UI automation, one browser, at least 2 seconds between page navigations.

## How this project works

The repo is a Git-based "Jira": every work item is a Markdown file with YAML front matter, changed through pull requests. Sprints are tracked on the **EvalyticsQA** GitHub Project board.

| Jira concept            | Where it lives       | ID           |
| ----------------------- | -------------------- | ------------ |
| Epic                    | `backlog/epics/`     | `EVA-E##`    |
| Story                   | `backlog/stories/`   | `EVA-S####`  |
| Task                    | `backlog/tasks/`     | `EVA-T####`  |
| Bug (defect in the SUT) | `backlog/bugs/`      | `EVA-B####`  |
| Spike                   | `backlog/spikes/`   | `EVA-SP####` |
| Test case               | `test-cases/`        | `EVA-TC####` |
| Test run                | `reports/runs/`      | `EVA-TR####` |
| Sprint                  | `sprints/sprint-NN/` | `S##`        |

Work is organised in Scrum-style sprints, each with a plan, review, retro and burndown under `sprints/`.

## Repository layout

```text
docs/          Test plan, module list, feature inventory, governance, risk register, ADRs
backlog/       Epics, stories, tasks, bugs, spikes
sprints/       Per-sprint plan, review, retro, burndown
test-cases/    Manual and automated case specifications
charters/      Exploratory and agent charters
automation/
  ui/          Playwright UI tests
  api/         API and contract tests
  performance/ Low-volume performance checks only when approved
  ai-eval/     Question sets, reference solutions and scorers
scripts/       Helper scripts
reports/       Run summaries and dashboards
.github/       Issue/PR templates and CI workflows
```

## Test approach at a glance

- **Risk-based:** exam timing, scoring, authentication and role boundaries remain important, but every test must fit the approved scope.
- **API:** functional checks and explicitly approved low-volume performance checks only, within the hard daily and per-second limits.
- **Browser performance:** maximum 20 audits/day, within the approved window and 30-minute session limit.
- **AI features:** mocked or recorded responses wherever possible; live AI calls must remain within the daily, monthly and spending limits.
- **Security:** manual checks only for the explicitly listed areas. Suspected security issues are reported privately to the owner.
- **Automation:** one browser, sequential execution, at least 2 seconds between page navigations. GitHub Actions follows the same restrictions as manual runs.

## Out of scope under current authorization

- Load, spike, stress and endurance/soak testing.
- Vulnerability scanning, penetration testing and automated security tools.
- Production multi-tenancy/data-isolation testing.
- AI-agent testing.
- Parallel execution.
- Additional tenants or environments.
- Any activity outside the owner's stated limits.

These activities must not be treated as approved merely because a framework, script or workflow exists in the repository.

## Project status

| Sprint | Theme | Status |
|---|---|---|
| S0 | Foundations and recon | Partially achieved — closed with carryovers |
| S1 | Test design and manual functional baseline | In progress (2026-11-28 to 2026-12-07) |
| S2 | Automation framework and M02 pilot | In progress |

## Responsible testing

- Only the approved Madhavi's Academy production tenant may be targeted.
- Testing is permitted Monday–Saturday, 22:00–07:00 IST; never on Sundays or during scheduled exams.
- UI browser concurrency is 1; wait at least 2 seconds between page navigations.
- API traffic is limited to 1 request/second and 500 requests/day.
- Browser performance is limited to 20 audits/day; performance sessions are limited to 30 minutes.
- Use synthetic data tagged with `QA_`; never use, copy or export real student data.
- Email workflows are limited to designated test addresses and 20 emails/day.
- AI usage is limited to 30 calls/day, 300 calls/month and Rs. 500/month.
- Stop immediately if a page takes more than 5 seconds, a 5xx error appears, the site becomes unreachable, or the owner asks.
- Security findings are disclosed privately to the owner and are not recorded in public issues or reports.

## Documentation

- [Master Test Plan](docs/testplan/TEST-PLAN.md)
- [Authorization and scope](docs/governance/AUTHORIZATION.md)
- [Owner authorization request email template](docs/governance/templates/OWNER-AUTHORIZATION-REQUEST-EMAIL.md)
- [Owner authorization response email template](docs/governance/templates/OWNER-AUTHORIZATION-RESPONSE-EMAIL.md)
- [Authorization evidence ingestion and versioning design](docs/governance/AUTHORIZATION-INGESTION-DESIGN.md)
- [Capacity and execution rules](docs/governance/CAPACITY-RULES.md)
- [Module list and scope](docs/modules.yaml)
- [Risk register](docs/risk-register.md)
- [Architecture decision records](docs/adr)
- [CI validation and cost-control policy](docs/automation/CI-COST-CONTROL-POLICY.md)

## Owner-operated execution architecture

The owner-facing request experience is designed around an authorization-backed tenant registry. The owner may select only a tenant already registered and activated by a QA administrator after written authorization is verified. A tenant request is not permission to test it. The current owner authorization still covers only Madhavi's Academy; no additional tenant is currently authorized. See [ADR-0007](docs/adr/ADR-0007-authorization-backed-tenant-registry.md), [ADR-0008](docs/adr/ADR-0008-owner-access-without-repository-write.md), [owner-operated execution requirements](docs/automation/OWNER-OPERATED-EXECUTION.md), [detailed execution architecture and diagrams](docs/automation/OWNER-EXECUTION-ARCHITECTURE.md), [tenant registry design](docs/automation/TENANT-REGISTRY-DESIGN.md), and [shared usage ledger design](docs/automation/USAGE-LEDGER-DESIGN.md). These documents describe the target design; they do not mean the owner portal, registry, shared ledger, or live execution controls have been implemented.

## About

Built by **Madhavi Joshi**. This project is independent and is not an official Evalytics repository. Test findings reflect the app version noted in each run.

## License

Test code and documentation are released under the MIT License (see `LICENSE`). This license does not cover the Evalytics application or its content.

## Execution and credential governance

The framework is repository-independent and uses the same credential contract in the official QA repository, a user's own clone/fork, and local execution: `EVALYTICS_BASE_URL`, `EVALYTICS_USERNAME`, and `EVALYTICS_PASSWORD`. Each GitHub repository supplies its own protected environment secrets; local execution uses an OS credential store, environment variables, or a secure prompt. User-owned repositories do not receive the official QA repository's secrets, and a clone/fork does not grant write access to the official repository.

The tenant ID must resolve through the authorization-backed registry. Credentials do not grant tenant authorization. The current owner approval covers Madhavi's Academy only; user-owned GitHub Actions and local live execution require explicit owner confirmation and verified central controls before they may contact Evalytics. See [ADR-0008](docs/adr/ADR-0008-owner-access-without-repository-write.md) and [execution credential storage and lifecycle](docs/automation/GITHUB-ACTIONS-SECRETS-LIFECYCLE.md).