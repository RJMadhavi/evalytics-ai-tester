import unittest

from common.secrets import SecretConfigurationError, get_secret


class RuntimeSecretTests(unittest.TestCase):
    TENANT_ID = "madhavis-academy"

    def test_reads_canonical_value_from_injected_environment(self):
        self.assertEqual(
            get_secret(
                "EVALYTICS_PASSWORD",
                tenant_id=self.TENANT_ID,
                environ={"EVALYTICS_PASSWORD": "not-logged"},
            ),
            "not-logged",
        )

    def test_reads_scenario_secret_name_from_environment(self):
        self.assertEqual(
            get_secret(
                "EVALYTICS_INVALID_PASSWORD",
                tenant_id=self.TENANT_ID,
                environ={"EVALYTICS_INVALID_PASSWORD": "x"},
            ),
            "x",
        )

    def test_missing_secret_fails_without_revealing_value(self):
        with self.assertRaisesRegex(
            SecretConfigurationError, "EVALYTICS_PASSWORD.*missing or empty"
        ):
            get_secret("EVALYTICS_PASSWORD", tenant_id=self.TENANT_ID, environ={})

    def test_empty_secret_fails_closed(self):
        with self.assertRaises(SecretConfigurationError):
            get_secret(
                "EVALYTICS_PASSWORD",
                tenant_id=self.TENANT_ID,
                environ={"EVALYTICS_PASSWORD": ""},
            )

    def test_invalid_secret_name_is_rejected(self):
        for name in ("password", "EVALYTICS_PASSWORD; echo unsafe", "EVALYTICS password"):
            with self.assertRaises(SecretConfigurationError):
                get_secret(name, tenant_id=self.TENANT_ID, environ={})

    def test_invalid_tenant_id_is_rejected(self):
        with self.assertRaises(SecretConfigurationError):
            get_secret("EVALYTICS_PASSWORD", tenant_id="../other", environ={})

    def test_reads_from_tenant_scoped_keyring_provider(self):
        self.assertEqual(
            get_secret(
                "EVALYTICS_USERNAME",
                tenant_id=self.TENANT_ID,
                keyring_get=lambda service, name: (
                    "qa-user"
                    if service == "evalytics-qa:madhavis-academy"
                    and name == "EVALYTICS_USERNAME"
                    else None
                ),
                interactive=False,
            ),
            "qa-user",
        )

    def test_uses_hidden_prompt_when_interactive_and_keyring_is_empty(self):
        self.assertEqual(
            get_secret(
                "EVALYTICS_PASSWORD",
                tenant_id=self.TENANT_ID,
                keyring_get=lambda service, name: None,
                prompt=lambda name: "prompted-value",
                interactive=True,
            ),
            "prompted-value",
        )

    def test_noninteractive_missing_value_fails_without_prompt(self):
        with self.assertRaises(SecretConfigurationError):
            get_secret(
                "EVALYTICS_PASSWORD",
                tenant_id=self.TENANT_ID,
                keyring_get=lambda service, name: None,
                interactive=False,
            )


if __name__ == "__main__":
    unittest.main()
