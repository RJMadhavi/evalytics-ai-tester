import unittest

from common.reporting import safe_report


class SafeReportTests(unittest.TestCase):
    def test_nested_credentials_are_redacted(self):
        payload = {
            "student": {
                "email": "student@example.test",
                "password": "do-not-save",
                "profile": {"access_token": "secret-token"},
            },
            "status": "created",
            "count": 1,
        }
        result = safe_report(payload)
        self.assertEqual(result["student"]["password"], "[REDACTED]")
        self.assertEqual(result["student"]["profile"]["access_token"], "[REDACTED]")
        self.assertEqual(result["student"]["email"], "student@example.test")
        self.assertEqual(result["status"], "created")
        self.assertEqual(payload["student"]["password"], "do-not-save")


if __name__ == "__main__":
    unittest.main()
