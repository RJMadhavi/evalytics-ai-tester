"""Rehearse the pilot entirely on disk with synthetic inputs."""
from datetime import datetime
import shutil
import pytest
from common import preflight as pilot

NOW = datetime(2026, 12, 14, 22, 30, tzinfo=pilot.IST)
HOST = "madhavis-academy.evalytics.in"


@pytest.fixture
def setup(tmp_path):
    for name in ("docs/governance/AUTHORIZATION.md", "automation/config/allowed-hosts.json",
                 "automation/config/tenant_profiles/functional.toml"):
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(pilot.ROOT / name, tmp_path / name)
    (tmp_path / "config").mkdir()
    (tmp_path / "config/allowed_hosts.yaml").write_text(f"allowed_hosts: [{HOST}]")
    (tmp_path / "config/approved_login_path.txt").write_text("/fictional")
    return dict(EVALYTICS_BASE_URL="https://" + HOST, EVALYTICS_USERNAME="fixture",
                EVALYTICS_PASSWORD="fictional", EVA_LOGIN_POST_PATH="/fictional",
                EVA_EXAM_DATES_CONFIRMED="1", EVA_LIVE_TESTS_ENABLED="1",
                EVA_EMERGENCY_CONTACT_CONFIRMED="1", GITHUB_ACTIONS="true")


def test_real_scope_words_and_no_live_selection(tmp_path, setup):
    assert pilot.configuration_problems(setup, tmp_path, NOW.date()) == []
    assert pilot.blockers("EVA-TC0101", env=setup, root=tmp_path, now=NOW)
    assert not pilot.APPROVED_NODE_IDS


@pytest.mark.parametrize("key,value", [
    *((key, "") for key in pilot.INPUTS),
    ("EVALYTICS_BASE_URL", "https://" + HOST + "/login"),
    ("EVALYTICS_BASE_URL", "https://" + HOST + ".example.org"),
    ("EVA_LOGIN_POST_PATH", "/other"), ("TENANT_URL", "legacy"),
    ("EVA_EXAM_DATES", "2026-99-98"), ("EVA_KILL", "1"),
    ("PYTEST_XDIST_WORKER", "gw0"),
])
def test_independent_blocks(tmp_path, setup, key, value):
    def reasons():
        return set(pilot.blockers("fixture", env=setup, root=tmp_path, now=NOW))
    before = reasons()
    setup[key] = value
    assert reasons() - before


def test_missing_and_mismatched_review(tmp_path, setup):
    path = tmp_path / "config/allowed_hosts.yaml"
    for content in ("allowed_hosts: [other.example.org]", "allowed_hosts: ["):
        path.write_text(content)
        assert len(pilot.blockers("fixture", env=setup, root=tmp_path, now=NOW)) >= 2


def test_expired_in_ist(tmp_path, setup):
    now = datetime(2027, 4, 1, 0, 1, tzinfo=pilot.IST)
    assert any("expired" in p for p in pilot.blockers("fixture", env=setup, root=tmp_path, now=now))


def test_local_only(tmp_path):
    (tmp_path / ".env").write_text("EVALYTICS_USERNAME=local")
    assert pilot.input_values({}, tmp_path)["EVALYTICS_USERNAME"] == "local"
    assert not pilot.input_values({"CI": "true"}, tmp_path)["EVALYTICS_USERNAME"]


def test_report_omits_values(monkeypatch, capsys):
    monkeypatch.setenv("EVALYTICS_PASSWORD", "redaction-marker")
    assert pilot.main() == 2
    output = capsys.readouterr().out
    assert "BLOCKED" in output and "redaction-marker" not in output
