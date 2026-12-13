# ADR-0006: Single-tenant functional pilot with a multi-tenant extension path

- **Status:** Accepted
- **Date:** 2026-12-13
- **Deciders:** Madhavi Joshi (project owner)
- **Affects:** Automation framework reconciliation; M02 functional automation pilot; future M18 tenant-isolation and separately authorized security/performance work

## Context

The automation framework is being reconciled across the implementation introduced by PR #1 and the safety-oriented framework introduced by PR #38. The immediate pilot is M02 Authentication and Session on one approved QA tenant. The project also needs a maintainable route to future multi-tenant testing, including tenant-isolation, security, load, stress and soak testing, without making those future capabilities part of the current pilot.

The current QA tenant is fixed:

- Academy: Madhavi's Academy
- Tenant subdomain: `madhavis-academy`
- Base URL: `https://madhavis-academy.evalytics.in`

The current functional pilot is not an academy- or tenant-provisioning exercise. It must not create another academy or tenant.

## Decision

Adopt a phased architecture:

1. **Current phase — single-tenant functional automation.**
   - Use the fixed QA academy and tenant above.
   - Treat tenant identity and base URL as immutable, validated environment/profile configuration, not generated test data.
   - Do not implement academy/tenant creation in the M02 functional pilot.
   - Keep application-facing execution blocked until current written authorization is complete and valid.

2. **Future extension — explicitly configured multi-tenant capability.**
   - Provide a tenant-profile/registry abstraction that can later hold multiple individually approved tenant profiles.
   - Each profile must have a stable identifier, academy identity, exact base URL/allowed host, separately supplied credentials, data namespace and explicit execution permissions.
   - Tests must declare the tenant profile(s) they use. Cross-tenant tests must explicitly identify source and target tenants and the access being evaluated.
   - Do not discover, enumerate, or select arbitrary tenants at runtime.
   - Keep parallel execution disabled until tenant isolation, concurrency behavior, cleanup and safety controls have been reviewed and separately approved.

3. **Future specialized test capabilities.**
   - Keep functional UI automation, tenant-isolation/security testing, performance checks, load, stress and soak testing as distinct suites/capabilities.
   - Each capability requires its own applicable written authorization, target scope, limits, monitoring and stop conditions before execution.
   - Use a dedicated performance/load toolchain (for example, evaluate k6 or Locust later); Playwright remains the UI workflow tool rather than the load generator.
   - No architecture decision or code path in this ADR grants permission to run security, performance, load, stress, soak or multi-tenant tests.

4. **Shared controls.**
   - Reuse and strengthen the authorization, host allow-list, request guardrails, kill-switch and redacted-reporting foundations from PR #38 after code-level review.
   - Keep credentials and sensitive student data out of source control, logs and reports.
   - Reports may identify the approved tenant profile but must redact credentials, tokens and sensitive personal data.

## Consequences

- The first implementation remains small and focused on the fixed QA tenant and M02.
- The framework will have a clear seam for later tenant profiles without generating tenant identities or prematurely implementing tenant provisioning.
- M18 tenant-isolation work and all security/performance/load/stress/soak execution remain future work subject to requirements review and separate authorization.
- Parallel execution remains disabled until explicitly reviewed.
- PR #1 and PR #38 remain separate historical implementation lineages; this ADR does not approve wholesale copying, merging or replacement of either.

## Alternatives considered

- **Build multi-tenant execution immediately.** Rejected for the first pilot: it adds complexity and could enable unapproved cross-tenant activity before the authorization and isolation model is ready.
- **Design only for a single tenant with no extension point.** Rejected: it would create avoidable rework when the project reaches M18 and other approved multi-tenant scenarios.
- **Use generated academy/tenant data for the current pilot.** Rejected: the current pilot uses the existing fixed QA academy and must not create academies or tenants.

## Revisit when

- M02 single-tenant automation has been reconciled and reviewed.
- The M18 requirements and tenant-isolation scenarios are ready for design.
- The application owner has supplied written, current authorization and explicit limits for the relevant multi-tenant, security or performance test scope.
