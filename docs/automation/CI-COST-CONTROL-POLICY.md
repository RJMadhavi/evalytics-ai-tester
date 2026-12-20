# CI validation and cost-control policy

- **Status:** Approved policy; event-gated, changed-area workflow implementation proposed in PR #47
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
6. **Do not run CI for every PR commit.** Trigger the normal offline workflow when a PR is opened, marked ready for review, or reopened—not on the `synchronize` event. Provide `workflow_dispatch` for an intentional recheck after later commits. Remove duplicate push-to-main validation unless a separately required check justifies it. Before merge, confirm the successful run's commit SHA matches the PR head SHA; an earlier successful run does not validate later commits.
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

## 5. Target workflow shape and event policy

The normal offline workflow should:

- Trigger on pull-request `opened`, `ready_for_review`, and `reopened` events only. Do not subscribe to `synchronize`; additional commits do not automatically start another CI run.
- Provide `workflow_dispatch` for a deliberate recheck after additional commits or before merge.
- Avoid a duplicate push-to-main run. The PR validation is the primary review signal.
- Use `permissions: contents: read` unless a documented step needs more.
- Run on one standard `ubuntu-latest` runner and execute applicable checks sequentially in one job.
- Use a concurrency group keyed to the PR number and cancel superseded runs.
- Determine changed files and run only relevant checks: Markdown lint for Markdown changes; offline Python unit tests and BDD collection for automation/test/dependency changes; YAML syntax validation for workflow changes.
- On manual dispatch, run the complete offline validation set.
- Install only dependencies required for the applicable checks.
- Never pass tenant credentials to offline CI. BDD collection must not launch a browser or contact Evalytics.
- Avoid browser artifacts, caches, and report uploads unless a separately reviewed requirement exists.

**Revalidation rule:** Because later commits do not trigger CI automatically, the reviewer must deliberately dispatch CI against the intended PR branch when revalidation is needed. Before approval/merge, verify that the completed workflow run's `head_sha` equals the current PR head SHA. A successful run on an older commit is not evidence that newer commits passed.

If branch protection or repository rules require a status check on every PR head SHA, configure the required-check policy to match this event-gated model before relying on it as a merge gate. The repository branch-protection endpoint was not available to this review, so required-check configuration remains unverified.

The workflow implementation proposed in PR #47 is a single sequential job with changed-area detection. This policy does not permit any PR event, push event, or manual offline validation to contact the live Evalytics tenant.

## 6. Workflow implementation status

The workflow implementation proposed in PR #47:

- Uses `pull_request` event types `opened`, `ready_for_review`, and `reopened`; it does not trigger on `synchronize`.
- Uses `workflow_dispatch` for an intentional full offline recheck.
- Does not run on pushes to `main`.
- Uses one standard Linux runner and one sequential job.
- Detects changed files and conditionally runs Markdown lint, offline Python unit tests/BDD collection, or YAML syntax validation.
- Uses Python 3.12 for applicable Python/YAML checks.
- Does not receive tenant secrets, log in to Evalytics, send email, call live APIs, run Lighthouse, or invoke live AI/agent services.
- Does not upload artifacts or use caches.

This is the proposed workflow state on the PR branch, not a claim that the updated workflow has executed or passed. The previously successful CI run on an earlier commit does not validate the new workflow commit. A fresh run should occur when the PR is marked ready for review or by deliberate manual dispatch; its head SHA must match the PR head before merge.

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
- Additional commits to an open PR do not automatically trigger CI; CI can be deliberately dispatched when revalidation is needed.
- Before merge, the successful workflow run SHA matches the current PR head SHA.
- Superseded workflow runs can be cancelled.
- No PR or push trigger can cause live Evalytics traffic or consume owner-authorized quotas.
- Live execution is separately gated and uses the central authorization, ledger, lock, and stop controls.
- Documentation distinguishes the official public repository from user-owned private clones and identifies who is billed.
- Any workflow implementation change is reviewed against required-check behavior and current GitHub billing documentation.

## References

- [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
- [GitHub Actions billing and usage](https://docs.github.com/en/actions/concepts/billing-and-usage)
- [Choosing a runner for a job](https://docs.github.com/en/actions/how-tos/write-workflows/choose-where-workflows-run/choose-the-runner-for-a-job)
