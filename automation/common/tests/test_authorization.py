from datetime import date
from pathlib import Path
import tempfile
import unittest

from common.authorization import (
    authorization_problems,
    parse_authorization_record,
    require_authorization,
)
from common.guardrails import GuardrailError


# Entirely fictional fixture. It is not an owner approval and must never be
# copied into AUTHORIZATION.md or used to enable live execution.
FICTIONAL_APPROVED = """---
id: FIXTURE-AUTH-001
title: Fictional QA Authorization Fixture
status: Approved with limits
---

- Tenant(s) the tester may use: qa-fictional.evalytics.in
- Start date: 2030-01-01
- End date: 2030-12-31
- Evidence is stored privately at: Fictional test fixture only
- Reference: FICTIONAL-REFERENCE-001 (not real evidence)
- The owner confirmed this scope on: 2030-01-01

## Permitted testing scope

| Test type | Permitted? | Limits and notes |
|-----------|-----------|------------------|
| Functional testing | Approved with limits | Synthetic data only; no real user data |
| Automated UI and regression testing | Approved with limits | One browser; sequential execution |
| Security testing | Approved with limits | Manual checks only |
| AI-agent testing | Not approved | Explicitly excluded in this fictional fixture |
"""

ALLOWED = ("qa-fictional.evalytics.in",)
TARGET = "https://qa-fictional.evalytics.in"


class AuthorizationChecks(unittest.TestCase):
    def check(self, text=FICTIONAL_APPROVED, scopes=("Automated UI testing",),
              target=TARGET, today=date(2030, 6, 1), mode="automated"):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "AUTHORIZATION.md"
            path.write_text(text, encoding="utf-8")
            return authorization_problems(
                path, target, scopes, allowed_hosts=ALLOWED,
                today=today, execution_mode=mode,
            )

    def test_fictional_approved_with_limits_record_parses(self):
        record, problems = parse_authorization_record(FICTIONAL_APPROVED)
        self.assertEqual(problems, [])
        self.assertEqual(record["id"], "FIXTURE-AUTH-001")
        self.assertEqual(record["status"], "Approved with limits")
        self.assertIn("automated ui and regression testing", record["scopes"])

    def test_valid_fictional_approval_passes(self):
        self.assertEqual(self.check(), [])

    def test_functional_scope_alias_passes(self):
        self.assertEqual(self.check(scopes=("Functional and exploratory testing",)), [])

    def test_approval_is_valid_on_start_and_expiry_dates(self):
        self.assertEqual(self.check(today=date(2030, 1, 1)), [])
        self.assertEqual(self.check(today=date(2030, 12, 31)), [])

    def test_not_yet_effective_authorization_blocks(self):
        self.assertTrue(any("not yet effective" in p for p in self.check(today=date(2029, 12, 31))))

    def test_expired_authorization_blocks(self):
        self.assertTrue(any("expired" in p for p in self.check(today=date(2031, 1, 1))))

    def test_end_date_before_start_date_blocks(self):
        changed = FICTIONAL_APPROVED.replace("End date: 2030-12-31", "End date: 2029-12-31")
        self.assertTrue(any("earlier than its start" in p for p in self.check(text=changed)))

    def test_impossible_calendar_date_blocks(self):
        changed = FICTIONAL_APPROVED.replace("Start date: 2030-01-01", "Start date: 2030-02-30")
        self.assertTrue(any("real YYYY-MM-DD" in p for p in self.check(text=changed)))

    def test_malformed_date_format_blocks(self):
        changed = FICTIONAL_APPROVED.replace("End date: 2030-12-31", "End date: 31-12-2030")
        self.assertTrue(any("real YYYY-MM-DD" in p for p in self.check(text=changed)))

    def test_draft_status_blocks(self):
        changed = FICTIONAL_APPROVED.replace("status: Approved with limits", "status: Draft")
        self.assertTrue(any("status" in p for p in self.check(text=changed)))

    def test_missing_status_blocks(self):
        changed = FICTIONAL_APPROVED.replace("status: Approved with limits\n", "")
        self.assertTrue(any("front-matter field 'status'" in p for p in self.check(text=changed)))

    def test_missing_front_matter_blocks(self):
        changed = FICTIONAL_APPROVED.replace("---\nid: FIXTURE-AUTH-001", "id: FIXTURE-AUTH-001", 1)
        self.assertTrue(any("front-matter" in p for p in self.check(text=changed)))

    def test_duplicate_front_matter_key_blocks(self):
        changed = FICTIONAL_APPROVED.replace(
            "status: Approved with limits",
            "status: Approved with limits\nstatus: Approved",
        )
        self.assertTrue(any("duplicate front-matter key" in p for p in self.check(text=changed)))

    def test_missing_required_evidence_reference_blocks(self):
        changed = FICTIONAL_APPROVED.replace(
            "- Reference: FICTIONAL-REFERENCE-001 (not real evidence)\n", ""
        )
        self.assertTrue(any("Required authorization field 'reference'" in p
                            for p in self.check(text=changed)))

    def test_placeholder_evidence_reference_blocks(self):
        changed = FICTIONAL_APPROVED.replace(
            "FICTIONAL-REFERENCE-001 (not real evidence)", "<TBD>"
        )
        self.assertTrue(any("non-placeholder 'reference'" in p for p in self.check(text=changed)))

    def test_confirmation_date_outside_authorization_period_blocks(self):
        changed = FICTIONAL_APPROVED.replace(
            "The owner confirmed this scope on: 2030-01-01",
            "The owner confirmed this scope on: 2029-12-31",
        )
        self.assertTrue(any("confirmation date must fall" in p for p in self.check(text=changed)))

    def test_wrong_tenant_blocks(self):
        self.assertTrue(any("exact target tenant" in p for p in self.check(
            target="https://another.evalytics.in"
        )))

    def test_tenant_list_must_contain_exact_host(self):
        changed = FICTIONAL_APPROVED.replace(
            "qa-fictional.evalytics.in", "*.evalytics.in"
        )
        self.assertTrue(any("exact, non-placeholder tenant hostname" in p
                            for p in self.check(text=changed)))

    def test_target_must_be_an_origin(self):
        self.assertTrue(any("origin" in p for p in self.check(
            target="https://qa-fictional.evalytics.in/login"
        )))

    def test_target_with_user_info_blocks(self):
        self.assertTrue(any("user-info" in p for p in self.check(
            target="https://user:pass@qa-fictional.evalytics.in"
        )))

    def test_target_with_nonstandard_port_blocks(self):
        self.assertTrue(any("default HTTPS port" in p for p in self.check(
            target="https://qa-fictional.evalytics.in:8443"
        )))

    def test_missing_requested_scope_blocks(self):
        self.assertTrue(any("no explicit row" in p for p in self.check(
            scopes=("Unlisted future activity",)
        )))

    def test_explicitly_declined_scope_blocks(self):
        self.assertTrue(any("not explicitly approved" in p for p in self.check(
            scopes=("AI-agent testing",)
        )))

    def test_manual_only_security_scope_cannot_authorize_automation(self):
        self.assertTrue(any("manual checks only" in p for p in self.check(
            scopes=("Security testing, authentication and account enumeration",)
        )))

    def test_manual_only_scope_is_distinct_from_automated_scope(self):
        self.assertEqual(self.check(
            scopes=("Security testing",), mode="manual"
        ), [])

    def test_placeholder_limits_block(self):
        changed = FICTIONAL_APPROVED.replace(
            "One browser; sequential execution", "<limits TBD>"
        )
        self.assertTrue(any("missing or placeholder limits" in p for p in self.check(text=changed)))

    def test_duplicate_scope_rows_block(self):
        changed = FICTIONAL_APPROVED.replace(
            "| AI-agent testing | Not approved | Explicitly excluded in this fictional fixture |",
            "| AI-agent testing | Not approved | Explicitly excluded in this fictional fixture |\n"
            "| AI-agent testing | Approved | Conflicting duplicate row |",
        )
        self.assertTrue(any("Duplicate authorization scope row" in p
                            for p in self.check(text=changed)))

    def test_unknown_execution_mode_blocks(self):
        self.assertTrue(any("Execution mode" in p for p in self.check(mode="unknown")))

    def test_scope_rows_outside_permitted_scope_section_are_ignored(self):
        changed = FICTIONAL_APPROVED.replace(
            "## Permitted testing scope",
            "## Other notes\n\n| Test type | Permitted? | Limits and notes |\n"
            "|---|---|---|\n| Automated UI and regression testing | Approved | Untrusted row |\n\n"
            "## Permitted testing scope",
        )
        self.assertEqual(self.check(text=changed), [])

    def test_missing_permitted_scope_section_blocks(self):
        changed = FICTIONAL_APPROVED.replace("## Permitted testing scope\n", "")
        self.assertTrue(any("missing the 'Permitted testing scope' section" in p
                            for p in self.check(text=changed)))

    def test_empty_requested_scope_list_blocks(self):
        self.assertTrue(any("At least one requested authorization scope" in p
                            for p in self.check(scopes=())))

    def test_blank_requested_scope_blocks(self):
        self.assertTrue(any("non-empty string" in p
                            for p in self.check(scopes=("",))))

    def test_require_authorization_raises_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "AUTHORIZATION.md"
            path.write_text(FICTIONAL_APPROVED.replace(
                "status: Approved with limits", "status: Draft"
            ), encoding="utf-8")
            with self.assertRaises(GuardrailError):
                require_authorization(
                    path, TARGET, ("Automated UI testing",),
                    allowed_hosts=ALLOWED, today=date(2030, 6, 1),
                )


if __name__ == "__main__":
    unittest.main()
