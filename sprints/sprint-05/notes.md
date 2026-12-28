# Sprint 05 notes

## Menu follow-up · 2026-12-25

Replaced the invented management label with Academy Settings. Kept teacher role display separate from permissions. The first run located the account name in both greeting and hidden profile. Scoped the greeting assertion to its container. No live actions or screenshots recorded.

## Dashboard follow-up · 2026-12-25

Recorded the observed login POST path and updated the synthetic UI. Playwright exposed no redirected_from pointer for the intercepted response. Verified ordered request and response events instead. Keep the operational hold.

## 2026-12-25

Opened from merged PR #52 after PR #1 closed unmerged. Reuse the current automation tree. Plan an isolated TC0101 rehearsal with fictional values. No effort figures supplied.

- Reused BasePage and LoginPage. Implemented OwnerDashboard, AcademyTotals and an isolated in-memory session. The first run failed in pytest-bdd fixture discovery on pytest 9.2.0. Pinning pytest 8.4.2 restored execution.
- Verified one successful synthetic sign-in, changing counts and four deliberately corrupted views. Seven BDD bindings collected across four case IDs. No live preflight or tenant request. Review prerequisites with the operator before further live work.

- 2026-12-25 · [Issue triage](../../docs/work-log.md) after PR #53. Verified three closures and six open items. Project settings unavailable through the integration. No tenant requests.

## 2026-12-26

Added empty and no-enrollment data variations. The first run exposed missing parameter discovery for a fixture resolved inside BDD steps. Declaring the fixture on the scenario made all three runs collect and pass. Added a stale-card regression check. No tenant activity.

### 2026-12-26 · Creation

The owner approved a new subject case after inventory review. M19 adds EVA-TC1801 to the 218-case baseline. Batch creation reuses EVA-TC0307. Both exercise in-memory records only. See the [roadmap](../../docs/sprints/roadmap.md) for dashboard work deferred until after baseline automation.

### 2026-12-27 · EVA-TC1801

Three examples share the Create New Subject page. Dashboard buttons and field labels match the screenshots. The hamburger route assumes an intermediate Subjects list with New Subject. Save and redirect are offline simulations. The first-subject transition now has offline coverage. Broader dashboard variations stay deferred.

### 2026-12-27 · Live entry point

Manual smoke coverage checks one login and the teacher landing page. The redirect is followed explicitly after validation. The workflow suppresses raw browser output, with no screenshots or traces containing academy data. The environment review and live result are outstanding.

### 2026-12-27 · Reporting

Added single and sequential report selections, durations, IST start and explicit partial scope. Proposed first dispatch on 2026-12-28 at 22:00 IST, conditional on main deployment, operator reservation, contact and exam checks. No scheduled trigger.

### 2026-12-28 · OwnerFlows

Verified #55, #57 and #58 landed on main. Added three partial checks with the existing paced request sequence. New destination expectations come from the provisional sitemap. Interactive menu behavior, the actual batch field name and persistence remain unverified.

### 2026-12-28 · Manual question drafts

Added an optional QuestionBank batch after OwnerFlows. The subject and section names are synthetic conventions. The sitemap provides route shapes only. A single draft is shared in order and discarded on teardown. Live controls and persistence remain unverified.
