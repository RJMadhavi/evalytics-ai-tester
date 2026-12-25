# ADR 003 · Isolated login rehearsal

**2026-12-25 · Proposed**

Collection alone did not exercise BDD fixture resolution. A tenant-backed pilot still lacks operational prerequisites. Use one offline Gherkin mapping, real Chromium and in-memory interception to exercise the existing page objects. Keep the selection gate empty. Pin pytest 8.4.2 because pytest-bdd 8.1.0 failed at step discovery on pytest 9.2.0. Require actual scenario execution before changing these pins again.

This catches fixture and assertion regressions while leaving the live milestone open. Run Chromium only for relevant rehearsal dependencies or full manual CI.
