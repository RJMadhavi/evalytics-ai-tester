# TC0101 · Owner dashboard architecture

The [case](../test-inventory/features/M02_authentication_session.md#L38) requires a successful owner login, the correct academy, retained owner capabilities and data that matches current records. The offline rehearsal exercises the browser integration with a fictional site. It provides no evidence of Evalytics behavior.

```mermaid
flowchart TD
    A[Gherkin TC0101] --> B[pytest-bdd steps]
    B --> C[Session browser and isolated context]
    C --> D[LoginPage via BasePage]
    D --> E[Intercepted form POST]
    E --> F[In-memory session]
    F --> G[OwnerDashboard]
    G --> H[AcademyTotals]
    I[Synthetic records] --> F
    I --> H
    J[Unexpected request] --> K[Abort]
```

## Contracts

- [Fixtures](../../automation/rehearsal/conftest.py) launch Chromium once, block service workers and disable network access in a fresh context per test. Teardown closes each context and the browser. The suite refuses live opt-in.
- [LocalSession](../../automation/rehearsal/site.py) serves a fictional login form, validates one POST with ephemeral input and serves one authenticated dashboard GET. Any other routed request is aborted. The test checks the complete sequence. No live URL, password or storage state is loaded.
- [LoginPage](../../automation/ui/pages/login_page.py) owns form actions. [OwnerDashboard](../../automation/ui/pages/owner_dashboard.py) checks the exact resulting URL, academy and owner identity, and a visible enabled management control. This is a UI signal only. No management action is executed.
- [AcademyTotals](../../automation/ui/components/academy_totals.py) checks each labelled row against record counts for subjects, batches, students and questions. Playwright assertions retry until the expected DOM state appears. Changing data and deliberate mismatches test the assertions independently of the successful rendering path.
- The fixture supplies both the simulated application and expected records. Real validation requires a separately verified current dataset. DOM selectors and data attributes remain synthetic. Checking labelled content cannot prove that arbitrary unlabelled real content belongs to the academy.

## Operator evidence · 2026-12-25

The operator observed POST `/login` returning 302 followed by GET `/teacher/dashboard` returning 200 on the same academy origin. The offline fixture models a direct redirect and checks both ordered responses. A Location header was not supplied. The observed Teacher Dashboard, greeting, New Subject, Subjects, Total Questions, Students Enrolled, Students Tested and active Batches inform the fixture. Counts come from fictional records.

New Subject is a teaching control. It does not establish owner privileges. The observed Academy Settings entry replaces the fictional Manage academy button. Keep the account name, screenshots, IPs and real totals out of the fixture. Cached third-party assets do not grant permission to expand the allowlist.

## Dashboard menu evidence

The [menu component](../../automation/ui/components/dashboard_menus.py) opens and dismisses each synthetic panel separately. It checks 14 main entries including both Academy Settings and Settings. The profile shows a display name, email, Teacher badge, Language and English, plus Settings, Activity Log, Report an Issue and Logout. The fixture uses invented identities. No menu destination is activated. Popover behavior, accessible names and enabled states are fixture assumptions.

The [flow template](../recon/academy-flows.md) associates academy settings with Owner. The [unverified sitemap](../recon/sitemap.md) lists Teacher. The screenshot confirms visibility for this account only. Keep the full owner capability requirement open until the product rule is known. The badge alone does not establish a defect.

## Live boundary

Keep the synthetic origin and renderer isolated. Never switch this fixture to a tenant URL. The separate [manual smoke check](../handover.md#manual-owner-login-pilot) covers only sign-in and static landing signals. A human reviewer must verify the complete case, owner control, dashboard route, current-data source and permitted observation of academy context without probing another tenant. Keep the case blocked if any expectation lacks evidence. See [remaining controls](../BLOCKED.md) before any separate human-run pilot.

## Empty academy

The same TC0101 scenario runs against populated data, an empty fixture, and subjects without enrollment. Zero registered students implies zero enrolled and tested in these fixtures. Subject visibility follows the subject records independently. Match the visible cards to expected names without assuming order. An empty subject set requires zero cards and allows an absent section. A stale card fails even when the statistics show zero. The Subjects navigation item and New Subject action remain distinct from subject records.

The empty fixture models zero counters for all metrics. The actual application's zero-counter presentation, blank-state message and section layout remain unverified. No existing academy records should be deleted to produce this state.
