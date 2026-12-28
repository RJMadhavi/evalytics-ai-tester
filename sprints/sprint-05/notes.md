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
