import json
import pathlib
import tempfile
import unittest

from common import guardrails as g


class HostRules(unittest.TestCase):
    def test_explicit_hosts_only(self):
        self.assertEqual(g.parse_hosts("qa1.evalytics.in, QA2.evalytics.in"),
                         ("qa1.evalytics.in", "qa2.evalytics.in"))
        self.assertEqual(g.parse_hosts(None), ())

    def test_exact_tenant_only(self):
        hosts = g.parse_hosts("madhavis-academy.evalytics.in")
        self.assertTrue(g.host_allowed("https://madhavis-academy.evalytics.in/login", hosts))
        self.assertFalse(g.host_allowed("https://evalytics.in/pricing", hosts))
        self.assertFalse(g.host_allowed("https://other.evalytics.in/", hosts))

    def test_lookalikes_http_and_nonstandard_port_blocked(self):
        hosts = ("madhavis-academy.evalytics.in",)
        for url in ("https://madhavis-academy.evalytics.in.evil.com/",
                    "http://madhavis-academy.evalytics.in/",
                    "https://user@madhavis-academy.evalytics.in/",
                    "https://madhavis-academy.evalytics.in:8443/"):
            self.assertFalse(g.host_allowed(url, hosts))

    def test_invalid_or_wildcard_host_rejected(self):
        for host in ("*.evalytics.in", "https://madhavis-academy.evalytics.in", "evalytics.in/path"):
            with self.assertRaises(g.GuardrailError):
                g.parse_hosts(host)

    def test_load_allow_list_and_empty_fails_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "hosts.json"
            path.write_text(json.dumps({"hosts": ["madhavis-academy.evalytics.in"]}))
            self.assertEqual(g.load_allowed_hosts(path), ("madhavis-academy.evalytics.in",))
            for payload in ('{"hosts": []}', '{"hosts": ["evalytics.in"]}', '{"hosts": ["other.example.com"]}'):
                path.write_text(payload)
                with self.assertRaises(g.GuardrailError):
                    g.load_allowed_hosts(path)

    def test_require_raises_for_apex_domain(self):
        with self.assertRaises(g.GuardrailError):
            g.require_host_allowed("https://evalytics.in/", ("madhavis-academy.evalytics.in",))


class KillSwitch(unittest.TestCase):
    def test_environment_and_file(self):
        with tempfile.TemporaryDirectory() as directory:
            file = pathlib.Path(directory) / "KILL"
            self.assertFalse(g.kill_switch_active({}, file))
            self.assertTrue(g.kill_switch_active({"EVA_KILL": "1"}, file))
            file.write_text("stop")
            self.assertTrue(g.kill_switch_active({}, file))


class WritesAndThrottle(unittest.TestCase):
    def test_safe_methods_and_write_methods_fail_closed(self):
        for method in ("GET", "HEAD", "OPTIONS"):
            self.assertTrue(g.write_allowed(method))
        for method in ("POST", "PUT", "PATCH", "DELETE"):
            self.assertFalse(g.write_allowed(method))

    def test_only_exact_configured_login_post_is_allowed(self):
        self.assertTrue(g.write_allowed(
            "POST",
            allow_login_submit=True,
            request_path="/api/login",
            allowed_login_path="/api/login",
        ))
        self.assertFalse(g.write_allowed(
            "POST",
            allow_login_submit=True,
            request_path="/api/other",
            allowed_login_path="/api/login",
        ))
        self.assertFalse(g.write_allowed(
            "POST",
            allow_login_submit=True,
            request_path="/api/login",
            allowed_login_path=None,
        ))
        for method in ("PUT", "PATCH", "DELETE"):
            self.assertFalse(g.write_allowed(
                method,
                allow_login_submit=True,
                request_path="/api/login",
                allowed_login_path="/api/login",
            ))

    def test_login_path_must_be_a_clean_absolute_path(self):
        for path in ("api/login", "//evil.example/login", "/api/login?next=/home",
                     "/api/../admin/login", "https://example.com/login"):
            self.assertFalse(g.write_allowed(
                "POST",
                allow_login_submit=True,
                request_path=path,
                allowed_login_path=path,
            ))

    def test_throttle(self):
        now, slept = [100.0], []
        def clock(): return now[0]
        def sleep(seconds):
            slept.append(round(seconds, 3))
            now[0] += seconds
        throttle = g.Throttle(2, clock, sleep)
        throttle.wait()
        now[0] += 0.5
        throttle.wait()
        self.assertEqual(slept, [1.5])

    def test_throttle_has_two_second_minimum(self):
        now, slept = [10.0], []
        def clock(): return now[0]
        def sleep(seconds):
            slept.append(round(seconds, 3))
            now[0] += seconds
        throttle = g.Throttle(0.1, clock, sleep)
        throttle.wait()
        now[0] += 0.5
        throttle.wait()
        self.assertEqual(slept, [1.5])

    def test_safe_url_removes_credentials_query_and_fragment(self):
        self.assertEqual(
            g.safe_url("https://user:pass@madhavis-academy.evalytics.in/path?token=secret#frag"),
            "https://madhavis-academy.evalytics.in/path",
        )

    def test_negative_throttle_rejected(self):
        with self.assertRaises(ValueError):
            g.Throttle(-1)

    def test_tracker_detection(self):
        self.assertEqual(g.tracker_hosts({"www.google-analytics.com", "madhavis-academy.evalytics.in"}),
                         ["www.google-analytics.com"])

class AcademyFormSafety(unittest.TestCase):
    valid = ("QA Academy", "my-qa-1", "Test Owner", "a@b.com", "Passw0rd!", "Passw0rd!")

    def test_valid_form_is_refused(self):
        self.assertEqual(g.academy_form_problems(*self.valid), [])
        with self.assertRaises(g.GuardrailError):
            g.require_invalid_academy_form(*self.valid)

    def test_each_single_fault_is_caught(self):
        name, subdomain, your_name, email, password, confirm = self.valid
        cases = [
            ("", subdomain, your_name, email, password, confirm),
            (name, "My_QA", your_name, email, password, confirm),
            (name, subdomain, " ", email, password, confirm),
            (name, subdomain, your_name, "not-an-email", password, confirm),
            (name, subdomain, your_name, email, "", ""),
            (name, subdomain, your_name, email, password, "Different1!"),
        ]
        for fields in cases:
            self.assertTrue(g.require_invalid_academy_form(*fields))

    def test_plus_address_is_valid(self):
        name, subdomain, your_name, _, password, confirm = self.valid
        self.assertEqual(g.academy_form_problems(
            name, subdomain, your_name, "box+o01@gmail.com", password, confirm), [])
