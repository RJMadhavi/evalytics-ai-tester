import json
import pathlib
import tempfile
import unittest

from common import guardrails as g


class HostRules(unittest.TestCase):
    def test_repository_allowlist_contains_only_the_qa_tenant(self):
        self.assertEqual(g.load_allowed_hosts(), ("madhavis-academy.evalytics.in",))

    def test_exact_host_only(self):
        allowed = ("madhavis-academy.evalytics.in",)
        self.assertTrue(g.host_allowed("https://madhavis-academy.evalytics.in/login", allowed))
        for url in (
            "https://evalytics.in/",
            "https://another-academy.evalytics.in/",
            "https://madhavis-academy.evalytics.in.evil.com/",
            "http://madhavis-academy.evalytics.in/",
        ):
            self.assertFalse(g.host_allowed(url, allowed), url)

    def test_invalid_allowlist_is_rejected(self):
        for payload in (
            {"hosts": []},
            {"hosts": ["*.evalytics.in"]},
            {"hosts": ["evalytics.in"]},
            {"hosts": ["https://madhavis-academy.evalytics.in"]},
            {"hosts": ["other.example.com"]},
        ):
            with tempfile.TemporaryDirectory() as directory:
                path = pathlib.Path(directory) / "allowed.json"
                path.write_text(json.dumps(payload), encoding="utf-8")
                with self.assertRaises(g.GuardrailError):
                    g.load_allowed_hosts(path)

    def test_environment_cannot_extend_allowlist(self):
        with self.assertRaises(g.GuardrailError):
            g.parse_hosts("another-academy.evalytics.in")

    def test_require_host_and_https(self):
        allowed = ("madhavis-academy.evalytics.in",)
        g.require_host_allowed("https://madhavis-academy.evalytics.in/login", allowed)
        g.require_https("https://madhavis-academy.evalytics.in/login")
        with self.assertRaises(g.GuardrailError):
            g.require_host_allowed("https://evalytics.in/", allowed)
        with self.assertRaises(g.GuardrailError):
            g.require_https("http://madhavis-academy.evalytics.in/")


class KillSwitch(unittest.TestCase):
    def test_env_and_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "KILL"
            self.assertFalse(g.kill_switch_active({}, path))
            self.assertTrue(g.kill_switch_active({"EVA_KILL": "1"}, path))
            path.write_text("stop", encoding="utf-8")
            self.assertTrue(g.kill_switch_active({}, path))


class WritesAndThrottle(unittest.TestCase):
    def test_methods(self):
        for method in ("GET", "HEAD", "OPTIONS"):
            self.assertTrue(g.write_allowed(method, False))
        for method in ("POST", "PUT", "PATCH", "DELETE"):
            self.assertFalse(g.write_allowed(method, False))
            self.assertTrue(g.write_allowed(method, True))

    def test_throttle_never_accepts_less_than_two_seconds(self):
        now = [10.0]
        slept = []

        def clock():
            return now[0]

        def sleep(seconds):
            slept.append(round(seconds, 3))
            now[0] += seconds

        throttle = g.Throttle(0.1, clock, sleep)
        throttle.wait()
        now[0] += 0.5
        throttle.wait()
        self.assertEqual(slept, [1.5])

    def test_safe_url_removes_query_and_credentials(self):
        self.assertEqual(
            g.safe_url("https://user:pass@madhavis-academy.evalytics.in/path?token=secret#frag"),
            "https://madhavis-academy.evalytics.in/path",
        )


class TrackerRules(unittest.TestCase):
    def test_trackers(self):
        hosts = {"madhavis-academy.evalytics.in", "www.google-analytics.com", "cdn.hotjar.com"}
        self.assertEqual(g.tracker_hosts(hosts), ["cdn.hotjar.com", "www.google-analytics.com"])


class AcademyFormSafety(unittest.TestCase):
    valid = ("QA Academy", "my-qa-1", "Test Owner", "a@b.com", "Passw0rd!", "Passw0rd!")

    def test_valid_form_is_refused(self):
        self.assertEqual(g.academy_form_problems(*self.valid), [])
        with self.assertRaises(g.GuardrailError):
            g.require_invalid_academy_form(*self.valid)

    def test_each_single_fault_is_caught(self):
        name, subdomain, owner, email, password, confirm = self.valid
        cases = {
            "empty name": ("", subdomain, owner, email, password, confirm),
            "bad subdomain": (name, "My_QA", owner, email, password, confirm),
            "empty subdomain": (name, "", owner, email, password, confirm),
            "empty owner": (name, subdomain, " ", email, password, confirm),
            "bad email": (name, subdomain, owner, "not-an-email", password, confirm),
            "empty password": (name, subdomain, owner, email, "", ""),
            "mismatch": (name, subdomain, owner, email, password, "Different1!"),
        }
        for label, fields in cases.items():
            self.assertTrue(g.require_invalid_academy_form(*fields), label)


if __name__ == "__main__":
    unittest.main()
