from types import SimpleNamespace

import pytest
import yaml

from common.preflight import ROOT
from live import run


@pytest.mark.parametrize("code,status", [(0, "Passed"), (1, "Failed"), (6, "Skipped"), (None, "Blocked")])
def test_summary(monkeypatch, tmp_path, code, status):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    monkeypatch.setattr(run, "blockers", lambda _: ["private"] if code is None else [])
    def child(*args, **kwargs):
        assert code is not None
        assert kwargs["stdout"] == kwargs["stderr"] == run.subprocess.DEVNULL
        return SimpleNamespace(returncode=code)
    monkeypatch.setattr(run.subprocess, "run", child)
    assert run.main() == int(code != 0)
    text = (tmp_path / "login-summary.html").read_text()
    assert status + " 1" in text and "private" not in text


def test_manual_only():
    workflow = yaml.load((ROOT / ".github/workflows/live-functional.yml").read_text(),
                         Loader=yaml.BaseLoader)
    assert list(workflow["on"]) == ["workflow_dispatch"]
    job = workflow["jobs"]["login"]
    assert job["environment"] == "evalytics-functional"
    assert "refs/heads/main" in job["if"]
    assert workflow["concurrency"]["group"] == "evalytics-functional-pilot"
