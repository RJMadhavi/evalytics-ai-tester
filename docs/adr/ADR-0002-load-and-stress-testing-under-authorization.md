# ADR-0002: Performance, load and stress testing under owner authorization

- **Status:** Accepted; supersedes the earlier conditional production load-testing decision
- **Original decision date:** 2026-11-27
- **Authorization update:** 2026-12-13
- **Deciders:** Madhavi Joshi (QA project owner)
- **Affects:** goals G3 and G4; performance, load and stress test scope; `docs/governance/AUTHORIZATION.md`

## Context

The earlier version of this ADR considered a gradual production load-test ladder because no staging environment was available. That was a proposed approach, not permanent permission.

On 2026-12-13, the Evalytics owner provided a written authorization decision and identified the email as the formal authorization record. The owner clarified that Evalytics runs on a shared production VPS alongside other projects and is used by an academy with approximately 200 active students. The owner declined load, spike, stress and endurance/soak testing on that shared production environment.

## Current decision

| Activity | Current status | Boundary |
|---|---|---|
| Low-volume API performance | Approved with limits | Off-peak only; max 1 request/second, 500 requests/day and 30 minutes/session |
| Browser performance / Lighthouse / Core Web Vitals | Approved with limits | Max 20 audits/day and 30 minutes/session |
| Load testing | **Declined** | Not authorized on production |
| Spike testing | **Declined** | Not authorized |
| Stress testing | **Declined** | Not authorized |
| Endurance / soak testing | **Declined** | Not authorized |

All permitted performance activity must also follow the days/hours, tenant, stop conditions and other restrictions in `docs/governance/AUTHORIZATION.md` and `docs/governance/CAPACITY-RULES.md`.

## Consequences

- The previously proposed production load ladder, target of 500 students, dedicated load-test academies, ramp-up steps, virtual-user scripts and associated account-creation plan are **not authorized** and must not be executed.
- The earlier production load-testing proposal is retained here as historical context only; it is superseded by the owner's 2026-12-13 written decision.
- Stress, spike and soak testing remain out of scope.
- Low-volume API performance and browser performance audits remain separately permitted within the owner's explicit limits.
- Multi-tenancy/data-isolation testing on production is declined under the same authorization.
- Any reconsideration requires a separate staging environment where applicable and new written owner authorization. A future environment or approval must not be inferred.

## Revisit when

The owner provides a dedicated staging environment and separate written authorization for any currently declined activity, or provides a revised written authorization changing these limits.
