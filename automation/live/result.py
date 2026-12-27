"""Emit only fixed test IDs, durations and outcomes from the isolated child."""
import json
import os
from pathlib import Path

from live.catalog import CHECKS, SUITES

results = {}


def pytest_runtest_logreport(report):
    if report.nodeid not in CHECKS:
        return
    row = results.setdefault(report.nodeid, {"status": "Incomplete", "seconds": 0})
    row["seconds"] += report.duration
    if report.failed:
        row["status"] = "Failed"
    elif report.skipped and row["status"] != "Failed":
        row["status"] = "Skipped"
    elif report.when == "call" and report.passed:
        row["status"] = "Passed"
    if report.when == "teardown":
        path = Path(os.environ["EVA_RESULT_FILE"])
        temp = path.with_suffix(".tmp")
        temp.write_text(json.dumps(results))
        temp.replace(path)


def pytest_sessionfinish(session, exitstatus):
    expected = SUITES[os.environ.get("EVA_SUITE", "Login")]
    if not exitstatus and (tuple(results) != expected or
                           any(r["status"] != "Passed" for r in results.values())):
        session.exitstatus = 6
