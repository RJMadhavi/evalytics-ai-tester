# Live automation blocks

Reviewed 2026-12-21 against [agents.md](../agents.md) and [owner authorization](governance/AUTHORIZATION.md) §§2–8. Apply the stricter rule. All 218 current feature rows are **BLOCKED for live execution** until the common gates in the [audit](audit.md) are satisfied. Zero are READY. The following additional restrictions survive fixing setup. Ranges are inclusive EVA-TC suffixes and can overlap. Never run a blocked case or silently remove a conflicting step.

## How to clear a block

The common hold concerns operational readiness. Verify the approved profile and scope parser, protected credentials, cross-run limits, emergency stops and [window checks](audit.md#release-boundary) before human dispatch. Record the reviewer and evidence for each selected case. Clearing these checks leaves manual-only and excluded activities outside live automation. Reconsider those restrictions only if the owner changes the scope in writing.

## Scope conflicts

| EVA-TC suffix | Why live automation is blocked |
|---|---|
| 0001–0040, 0042–0049 | M01 assumes public signup, pricing, provisioning or a newly approved academy. No permission for public or pending hosts, new tenants or external legal links. 0020 also requires concurrency, 0044 is out of scope, 0046 and 0049 involve security, 0048 isolation. Hold 0045 and 0047 until their exact first-login preconditions can be met within the pilot. 0041 was consolidated into 0042. |
| 0102–0103 | Registration steps require account creation. Supplied login credentials alone cannot satisfy those steps. No new identities or real email. |
| 0104–0106 | Manual-only authentication and input validation. Negative login, enumeration and all four field-validation examples stay offline. |
| 0107–0113 | Session, logout, reset and lockout checks require manual handling or classification. No repeated reset mail, token reuse, credential changes or lockout attempts. 0112 lacks attempt and recovery limits. 0113 conflicts with one browser. |
| 0204, 0207–0208, 0510, 0902, 1010, 1206–1209, 1403, 1406, 1505, 1507 | Access denial, revocation, unauthorized visibility, adversarial prompts or sensitive-data checks. No automated security testing. A refusal expectation does not authorize a destructive request. |
| 0048, 0710, 1205, 1312, 1404, 1701–1710 | Production isolation tests are excluded, including same-host isolation probes. Never use a second tenant, another user's data or a foreign identifier. |
| 0310, 0409, 0811, 0907, 0912–0914 | Unenrollment, deletion/archive, cancellation and final submissions risk irreversible changes. Synthetic-data permission does not override the repository ban. |
| 0805, 0807–0809, 0901, 0904–0914 | Active exam, deadline or attempt dependent. No testing during scheduled exams, even for auto-submit. Do not create an exam to satisfy a precondition. |
| 1601–1608 | M17 pricing and billing, including public plan display, trial, handoff and upgrade flows. No billing interaction or public host. |

## Additional holds pending classification

- Treat input validation as manual-only pending explicit functional classification, including 0303–0305, 0308, 0402–0403, 0507, 0608, 0704, 0802–0803, 1210, 1502 and 1504.
- Hold all non-login writes. Examples include 0202–0206, 0301–0309, 0401–0410, 0701–0709, 0801–0803, 1101–1103, 1105–1106 and 1501–1506. Require reversible synthetic fixtures and an approved operation. Never send real-user mail. 0110 and 0812 also need designated test addresses and a shared 20/day ceiling.
- Hold all live AI calls in M06, M13, M14 and any AI-backed M07 steps pending usage accounting. Never consume quota to force exhaustion (0509, 1211, 1310). Prefer existing offline evidence. AI feature approval does not permit AI-agent testing.
- Keep EVA-S0021 public smoke and EVA-S0022 signup tests outside live selection, including invalid submissions. Legacy story names and pytest markers confer no permission. Keep M05b deferred.

Record any later disposition against the complete case, evidence and review date. Absence from a specific row grants no permission.

See the [case matrix](traceability.md) for each primary hold. TC0101 remains conditional on review of the complete functional case.

## Sprint 04 hold

At Sprint 04 TC0101 had no live mapping. At S04 both operator configuration files retained placeholders. See [remaining controls](sprints/sprint-04.md). TC0104–0106 remain excluded.

## Sprint 05 · TC0101

B7 is an offline binding only. No reviewed real dashboard selectors, independent counts or evidence of owner controls were supplied. Keep the full Sprint 04 hold, including the shared lock and accounting. No synthetic result changes the 218 live holds.

S05 follow-up recorded the operator-observed login POST path. The synthetic account and positive workflow were confirmed by the tester. Human host review, verified markup, owner-only evidence, independent current totals and operational controls remain outstanding.

TC0101 menu evidence shows Teacher and Academy Settings together. The [role notes](automation/OWNER-DASHBOARD-PILOT.md#dashboard-menu-evidence) conflict on exclusivity. Keep the live hold.

### Creation rehearsals

EVA-TC0307 and EVA-TC1801 remain blocked for live writes. Confirm the two forms, mandatory inputs, save requests, return views and disposition of synthetic records before live integration. The subject rehearsal models the screenshot fields. The batch form models a name only.

### Manual login smoke exception · 2026-12-27

B10 has a separate manual route subject to the [operator checklist](handover.md#manual-owner-login-pilot) and environment review. Full TC0101 stays blocked for independent current records, owner capability and isolation evidence. All creation writes remain blocked.

### Read-only additions

B11 and B12 extend B10 in the same supervised session. Only direct GETs to the new subject form and batch management page are eligible after sign-in. Keep TC1801 and TC0307 creation outcomes blocked until actual submission and persistence checks are implemented. All other live restrictions remain in force.

### OwnerFlows · 2026-12-28

B13–B15 are supervised partial checks under the same gate as B10. TC0201 does not check other roles or prove the permission matrix. The subject and batch POST destinations are inspected only. Write operations remain blocked.

### QuestionBank · 2026-12-28

B16–B18 inspect only unsaved editor state with the [synthetic prerequisites](handover.md#questionbank). TC0401, TC0404 and TC0405 still require save, listing, reopen and filtering evidence as applicable. Keep writes disabled until the form, save route, persistence and test data lifecycle are reviewed.
