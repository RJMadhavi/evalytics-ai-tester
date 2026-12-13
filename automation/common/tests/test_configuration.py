from pathlib import Path
import tempfile
import unittest

from common.configuration import load_tenant_profile
from common.guardrails import GuardrailError

ALLOWED = ("madhavis-academy.evalytics.in",)
VALID = """profile_id = "functional"
tenant_mode = "single"
academy_name = "Madhavi's Academy"
tenant_id = "madhavis-academy"
base_url = "https://madhavis-academy.evalytics.in"
enabled = true
"""


class TenantProfileTests(unittest.TestCase):
    def load_text(self, text):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "functional.toml"
            path.write_text(text, encoding="utf-8")
            return load_tenant_profile(path, ALLOWED)

    def test_loads_fixed_functional_tenant(self):
        profile = self.load_text(VALID)
        self.assertEqual(profile.academy_name, "Madhavi's Academy")
        self.assertEqual(profile.tenant_id, "madhavis-academy")
        self.assertEqual(profile.base_url, "https://madhavis-academy.evalytics.in")
        self.assertEqual(profile.tenant_mode, "single")

    def test_rejects_unlisted_tenant(self):
        changed = VALID.replace("madhavis-academy.evalytics.in", "another.evalytics.in")
        with self.assertRaises(GuardrailError):
            self.load_text(changed)

    def test_rejects_mismatched_tenant_identity(self):
        changed = VALID.replace('tenant_id = "madhavis-academy"', 'tenant_id = "another-academy"')
        with self.assertRaises(GuardrailError):
            self.load_text(changed)

    def test_rejects_mismatched_academy_name(self):
        changed = VALID.replace("Madhavi's Academy", "Other Academy")
        with self.assertRaises(GuardrailError):
            self.load_text(changed)

    def test_rejects_path_in_base_url(self):
        changed = VALID.replace(
            "https://madhavis-academy.evalytics.in",
            "https://madhavis-academy.evalytics.in/login",
        )
        with self.assertRaises(GuardrailError):
            self.load_text(changed)

    def test_rejects_disabled_profile(self):
        with self.assertRaises(GuardrailError):
            self.load_text(VALID.replace("enabled = true", "enabled = false"))

    def test_rejects_multi_tenant_mode_in_pilot_profile(self):
        with self.assertRaises(GuardrailError):
            self.load_text(VALID.replace('tenant_mode = "single"', 'tenant_mode = "multi"'))
