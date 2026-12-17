from datetime import date
from pathlib import Path
import tempfile
import unittest

from common.authorization import authorization_problems

APPROVED = """---
id: EVA-DOC-002
title: Testing Authorization and Scope
status: Approved
---

- Tenant(s) the tester may use: `madhavis-academy.evalytics.in`
- Start date: 2026-05-01
- End date: 2027-03-31
- Evidence is stored privately at: Password manager secure note
- Reference: Owner email dated 2026-12-10, subject "QA test approval"
- The owner confirmed this scope on: 2026-12-10

| Test type | Permitted? | Limits and notes |
|-----------|-----------|------------------|
| Functional and exploratory testing | Yes, with limits | Own tenant only; synthetic students |
| Automated UI testing | Yes, with limits | One browser; sequential; short delay between actions |
| AI-agent testing | | |
"""


class AuthorizationChecks(unittest.TestCase):
    def check(self, text, scopes=("Automated UI testing",)):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "AUTHORIZATION.md"
            path.write_text(text, encoding="utf-8")
            return authorization_problems(
                path, "https://madhavis-academy.evalytics.in", scopes,
                allowed_hosts=("madhavis-academy.evalytics.in",),
                today=date(2026, 12, 11),
            )

    def test_approved_scope_passes(self):
        self.assertEqual(self.check(APPROVED), [])

    def test_approved_with_limits_status_and_owner_labels_pass(self):
        updated = APPROVED.replace("status: Approved", "status: Approved with limits")
        updated = updated.replace("| Functional and exploratory testing | Yes, with limits |",
                                  "| Functional testing | Approved with limits |")
        updated = updated.replace("| Automated UI testing | Yes, with limits |",
                                  "| Automated UI and regression testing | Approved with limits |")
        self.assertEqual(self.check(updated, ("Automated UI testing",)), [])

    def test_draft_blocks(self):
        changed = APPROVED.replace("status: Approved", "status: Draft")
        self.assertTrue(any("status" in issue for issue in self.check(changed)))

    def test_unapproved_scope_blocks(self):
        issues = self.check(APPROVED, ("AI-agent testing",))
        self.assertTrue(any("AI-agent testing" in issue for issue in issues))

    def test_wrong_tenant_blocks(self):
        changed = APPROVED.replace("madhavis-academy.evalytics.in", "other.evalytics.in")
        self.assertTrue(any("exact target tenant" in issue for issue in self.check(changed)))

    def test_expired_approval_blocks(self):
        changed = APPROVED.replace("2027-03-31", "2026-12-01")
        self.assertTrue(any("date range" in issue for issue in self.check(changed)))

    def test_placeholder_limits_block(self):
        changed = APPROVED.replace("One browser; sequential; short delay between actions", "<limits TBD>")
        self.assertTrue(any("incomplete" in issue for issue in self.check(changed)))
