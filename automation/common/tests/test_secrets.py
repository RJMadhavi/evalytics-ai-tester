import unittest

from common.secrets import SecretConfigurationError, get_secret


class RuntimeSecretTests(unittest.TestCase):
    def test_reads_secret_from_injected_environment(self):
        self.assertEqual(
            get_secret("EVA_TEST_PASSWORD", environ={"EVA_TEST_PASSWORD": "not-logged"}),
            "not-logged",
        )

    def test_missing_secret_fails_without_revealing_value(self):
        with self.assertRaisesRegex(
            SecretConfigurationError, "EVA_TEST_PASSWORD.*not available"
        ):
            get_secret("EVA_TEST_PASSWORD", environ={})

    def test_empty_secret_fails_closed(self):
        with self.assertRaises(SecretConfigurationError):
            get_secret("EVA_TEST_PASSWORD", environ={"EVA_TEST_PASSWORD": ""})

    def test_invalid_secret_name_is_rejected(self):
        for name in ("PASSWORD", "EVA_TEST_PASSWORD; echo unsafe", "EVA_test_password"):
            with self.assertRaises(SecretConfigurationError):
                get_secret(name, environ={})
