# CI validation and cost-control policy

- **Status:** Approved policy direction; workflow implementation remains subject to PR review
- **Date:** 2026-12-17
- **Related:** ADR-0008, [GitHub Actions credential lifecycle](GITHUB-ACTIONS-SECRETS-LIFECYCLE.md), [framework v1](FRAMEWORK-V1.md)

## 1. Purpose

Use continuous integration (CI) to catch documentation, configuration, and framework regressions without running unnecessary jobs or contacting the live Evalytics application.

CI validation is not the same as an authorized live test run. Pull-request checks must remain offline and must not consume Evalytics API, email, browser-audit, or AI quotas.

## 2. GitHub Actions cost facts

The official `RJMadhavi/evalytics-ai-tester` repository is public. Under GitHub's current billing policy, standard GitHub-hosted runners used by public repositories are free. This applies to standard runner labels such as `ubuntu-latest`; larger runners are a separate billed category. See [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) and [choosing a runner](https://docs.github.com/en/actions/how-tos/write-workflows/choose-where-workflows-run/choose-the-runner-for-a-job).

Important distinctions:

- **Official public QA repository:** standard GitHub-hosted runner compute is free under the current policy. This means ordinary PR checks in this repository should not create standard runner-minute charges.
- **User-owned public clone/fork:** standard GitHub-hosted runner compute is also free while that repository remains public.
- **User-owned private repository:** eligible runner usage draws from the owner's included GitHub compute allowance and may be billed after that allowance is exhausted. GitHub charges the repository owner, not the person who clicked Run.
- **Local execution:** does not consume GitHub Actions runner minutes.
- **Storage:** artifacts and caches have separate allowances and can incur charges, including in cases where runner compute is free. Avoid storing artifacts/caches unless there is a clear need.
- **Larger runners:** do not use them for this project without a separate cost and approval decision.

GitHub may change its billing model. Recheck the official billing documentation and the executing repository owner's billing settings before relying on these facts for a future private repository or plan.

## 3. CI principles

1. **Offline by default.** PR validation must not log in to Evalytics, send email, call live APIs, run Lighthouse against the tenant, or invoke live AI/agent services.
2. **No credentials in CI validation.** Offline PR jobs should not receive `EVALYTICS_BASE_URL`, `EVALYTICS_USERNAME`, `EVALYTICS_PASSWORD`, or other tenant secrets.
3. **Run checks relevant to changed files.** Documentation-only changes should not install the browser stack or run the full automation suite.
4. **Prefer one standard Linux runner.** Use a single `ubuntu-latest` job and sequential steps for the normal validation path.
5. **Avoid matrices and parallel jobs by default.** Add them only when a demonstrated compatibility requirement justifies the extra runner jobs.
6. **Avoid duplicate triggers.** Prefer pull-request validation as the primary gate. A push-to-main run should be retained only when it provides a distinct required check; otherwise it duplicates work already performed on the PR.
7. **No scheduled CI by default.** Do not schedule recurring offline jobs unless there is a specific maintenance need.
8. **No artifacts or caches by default.** Upload reports, screenshots, traces, videos, or caches only when necessary, with retention and privacy reviewed first.
9. **Cancel superseded PR runs.** Use workflow concurrency so a newer commit can cancel an obsolete run for the same PR.
10. **Keep live execution separate.** A live Evalytics run must use its own explicitly approved, manually gated execution path and central authorization, quota, concurrency, and stop controls. It must never be an automatic consequence of opening or updating a PR.

## 4. Recommended validation by change type

| Change type | Minimum useful validation | Do not run by default |
|---|---|---|
| Markdown/docs only | Markdown lint and link/structure checks that do not need the application | Python dependency installation, browser setup, live tests |
| Python utilities or secret provider | Relevant offline pytest unit tests | Browser launch or live authentication |
| Page Objects or BDD scenarios | Python checks, offline unit tests, and pytest collection-only validation | Browser execution against Evalytics |
| Workflow YAML/configuration | YAML/workflow static validation and relevant offline tests | Dispatching a live workflow or exposing tenant secrets |
| Combined framework changes | One sequential offline validation job covering the affected utilities and BDD collection | Full browser suite against the live tenant |
| Live Evalytics test request | Separate approved manual execution workflow after all preflight gates pass | Automatic PR or push trigger |

Use changed-file/path filtering where it makes the workflow materially cheaper. If a workflow is configured as a required status check, design path filtering carefully: a skipped required workflow can leave a PR waiting for a check that never reports. Prefer one workflow with conditional steps/jobs or an always-reported lightweight gate where required checks must remain predictable.

## 5. Target workflow shape

The normal PR workflow should:

- Trigger on `pull_request` for relevant QA documentation, automation, test, dependency, and workflow paths.
- Use `permissions: contents: read` unless a documented step needs more.
- Run on one standard Linux runner.
- Execute applicable checks sequentially in one job where practical.
- Use a concurrency group keyed to the PR and cancel superseded runs.
- Install only the dependencies required for the changed areas.
- Run unit tests that are guaranteed offline.
- Use `pytest --collect-only` for BDD discovery/collection checks; collection must not launch a browser or contact Evalytics.
- Avoid credentials, browser artifacts, caches, and report uploads unless a separately reviewed requirement exists.

The exact workflow YAML must be reviewed against the repository's actual directory structure, Python version, required status checks, and dependency files before implementation. This policy does not itself change `.github/workflows/ci.yml`.

## 6. Current workflow baseline (observed in this PR branch)

At the time this policy was added, `.github/workflows/ci.yml` contains:

- Triggers for `pull_request`, pushes to `main`, and `workflow_dispatch`.
- Two independent jobs on `ubuntu-latest`: Markdown lint and offline Python/BDD collection checks.
- Python 3.12 for the offline test job.
- No tenant credential mapping in this workflow.
- No application login or live Evalytics test step.
- No artifact upload or cache step.

This is a description of the workflow file, not evidence that a workflow run has executed or passed. The two independent jobs may run concurrently. The target policy above recommends consolidating ordinary validation into one runner/job where practical and avoiding a duplicate push-to-main run unless it serves a distinct required purpose. Any workflow edit should be handled and reviewed as a separate implementation change.

## 7. Cost ownership and safeguards for clones

- Workflow compute and storage usage are charged to the repository owner under GitHub's applicable billing rules.
- A user who clones the framework into a separate repository controls that repository's visibility, workflows, and billing settings.
- The official QA repository does not pay for Actions usage in a user's separate repository.
- A private clone owner should review the plan's included compute/storage allowance, usage dashboard, spending limits, and alerts before enabling Actions.
- Do not assume the official public repository's free standard-runner treatment applies to a private clone.
- Do not use a self-hosted or larger runner merely to avoid reviewing billing; those options have separate operational and security considerations.

## 8. Acceptance criteria

- PR CI is offline and receives no tenant credentials.
- Documentation-only changes do not unnecessarily install or execute the browser automation stack.
- Framework changes run the smallest useful offline test set, with BDD collection validation where applicable.
- The normal validation path uses one standard Linux runner and avoids matrices, parallel jobs, recurring schedules, and unnecessary artifacts/caches.
- Superseded PR runs can be cancelled.
- No PR or push trigger can cause live Evalytics traffic or consume owner-authorized quotas.
- Live execution is separately gated and uses the central authorization, ledger, lock, and stop controls.
- Documentation distinguishes the official public repository from user-owned private clones and identifies who is billed.
- Any workflow implementation change is reviewed against required-check behavior and current GitHub billing documentation.

## References

- [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
- [GitHub Actions billing and usage](https://docs.github.com/en/actions/concepts/billing-and-usage)
- [Choosing a runner for a job](https://docs.github.com/en/actions/how-tos/write-workflows/choose-where-workflows-run/choose-the-runner-for-a-job)
