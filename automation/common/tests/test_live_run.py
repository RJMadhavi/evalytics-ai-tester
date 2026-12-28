import json
from pathlib import Path
from live.catalog import LOGIN, SUBJECT, BATCH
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
        Path(kwargs["env"]["EVA_RESULT_FILE"]).write_text(json.dumps({LOGIN: {"status": status}}))
        return SimpleNamespace(returncode=code)
    monkeypatch.setattr(run.subprocess, "run", child)
    assert run.main() == int(code != 0)
    text = (tmp_path / "live-results/index.html").read_text()
    assert status + " 1" in text and "private" not in text


def test_manual_only():
    workflow = yaml.load((ROOT / ".github/workflows/live-functional.yml").read_text(),
                         Loader=yaml.BaseLoader)
    assert list(workflow["on"]) == ["workflow_dispatch"]
    job = workflow["jobs"]["login"]
    assert job["environment"] == "evalytics-functional"
    assert "refs/heads/main" in job["if"]
    assert workflow["concurrency"]["group"] == "evalytics-functional-pilot"


@pytest.mark.parametrize("code,results,expected", [
    (1, {LOGIN: "Passed", SUBJECT: "Failed"}, ["Passed", "Failed", "Not run"]),
    (0, {}, ["Not run"] * 3),
    (0, {LOGIN: "Passed", SUBJECT: "Passed", BATCH: "Passed"}, ["Passed"] * 3),
])
def test_batch(monkeypatch, tmp_path, code, results, expected):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("EVA_SUITE", "ReadOnly")
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(tmp_path / "summary"))
    monkeypatch.setattr(run, "blockers", lambda _: [])
    monkeypatch.setattr(run, "execute", lambda nodes: (code, {
        n: dict(status=s, seconds=1, details="private") for n, s in results.items()}))
    assert run.main() == int(expected != ["Passed"] * 3)
    report = json.loads(Path("live-results/results.json").read_text())
    assert [r["status"] for r in report["checks"]] == expected
    assert sum(report["counts"].values()) == 3
    assert "private" not in str(report)
    assert "EVA-TC0307" in Path("summary").read_text()


def test_owner_flow_report(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("EVA_SUITE", "OwnerFlows")
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    monkeypatch.setattr(run, "blockers", lambda _: [])
    monkeypatch.setattr(run, "execute", lambda nodes: (0, {
        n: {"status": "Passed", "seconds": 1} for n in nodes}))
    assert run.main() == 0
    report = json.loads(Path("live-results/results.json").read_text())
    assert [r["case"] for r in report["checks"]] == [
        "EVA-TC0101", "EVA-TC0201", "EVA-TC1801", "EVA-TC0307"]
    assert report["counts"]["Passed"] == 4
    workflow = yaml.load((ROOT / ".github/workflows/live-functional.yml").read_text(),
                         Loader=yaml.BaseLoader)
    assert set(workflow["on"]["workflow_dispatch"]["inputs"]["suite"]["options"]) == set(run.SUITES)


def test_question_bank_report(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("EVA_SUITE", "QuestionBank")
    monkeypatch.delenv("GITHUB_STEP_SUMMARY", raising=False)
    monkeypatch.setattr(run, "blockers", lambda _: [])
    monkeypatch.setattr(run, "execute", lambda nodes: (1, {
        nodes[0]: {"status": "Passed"}, nodes[1]: {"status": "Passed"},
        nodes[2]: {"status": "Failed"}}))
    assert run.main() == 1
    report = json.loads(Path("live-results/results.json").read_text())
    assert [(r["case"], r["status"]) for r in report["checks"]] == [
        ("EVA-TC0101", "Passed"), ("EVA-TC0401", "Passed"),
        ("EVA-TC0404", "Failed"), ("EVA-TC0405", "Not run")]
