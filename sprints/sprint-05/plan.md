# Sprint 05 · Framework design and functional login pilot

Lifecycle: active

## Goal and scope

Map EVA-TC0101 once using the existing Python, Playwright and pytest-bdd stack. Reuse LoginPage and BasePage. Verify one owner sign-in, academy identity, retained owner controls, current counts and absence of foreign records using synthetic browser fixtures. Keep TC0104–0106 excluded. Capture the architecture, component contracts, evidence and handover.

## Acceptance and dependencies

Collect one new scenario. Exercise it in isolated Chromium without tenant access. Prove incorrect data fails and preserve the live hold. A live milestone requires the full approved oracle, reviewed host and submission path, synthetic owner, shared lock and accounting, verified stop controls and a human operator. No simulated result earns live credit.

Capacity, duration and committed hours are unconfirmed. Revisit estimates with the owner. Carry forward Sprint 04's record checklist and check the CSV at each session end.

## 2026-12-26 · TC0101 data variation

Rehearse an academy with no subjects or registered students. Verify successful login and no subject cards without assuming an empty-state message. Preserve populated coverage and test subjects without enrollment separately.

## 2026-12-26 · Creation BDD

Rehearse EVA-TC1801 and EVA-TC0307 independently in offline Chromium. Verify each unique name appears once in the original academy after reload. Keep live writes disabled until the real forms, required fields, save routes and test data lifecycle are verified.

### 2026-12-27 · Subject entry points

Extend EVA-TC1801 with the menu, dashboard and first-subject routes. Require one persistent addition, preservation of existing records and removal of the first-subject prompt.

### 2026-12-27 · Manual live pilot

Enable one supervised owner login and dashboard smoke check under EVA-TC0101. Enforce the approved origin, time, operator confirmations and single session. Record aggregate results only. Keep full data reconciliation and creation cases pending.

### 2026-12-27 · Live conversion and reporting

Start with TC0101, TC1801 and TC0307. Reuse one login across selected read-only checks. Require per-check outcomes and batch totals without tenant data. Keep manual-only and unverified write cases outside dispatch.

### 2026-12-28 · Owner flows

Add an opt-in OwnerFlows selection for TC0201 navigation links, TC1801 draft entry and TC0307 form inspection. Reuse the login and existing GET paths. Require no additional writes and distinct report rows.

### 2026-12-28 · Question bank

Prepare manual MCQ drafts (TC0401), verify a single correct answer (TC0404) and change difficulty and section (TC0405). Use only the named synthetic subject and section. Verify no submission, record partial outcomes separately and keep persistence blocked.
