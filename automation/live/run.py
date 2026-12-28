"""Supervised live runs. Only fixed catalog values and timing leave the runner."""
from datetime import datetime
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic

from common.live_safety import IST
from common.preflight import blockers
from live.catalog import CHECKS, SUITES

STATES = ("Passed", "Failed", "Blocked", "Skipped", "Not run")


def execute(nodes):
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "results.json"
        try:
            child = subprocess.run(
                [sys.executable, "-m", "pytest", *("automation/" + n for n in nodes),
                 "-p", "live.result", "-q", "--tb=no", "-p", "no:cacheprovider", "--maxfail=1"],
                env={**os.environ, "EVA_RESULT_FILE": str(path)},
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90,
            )
            code = child.returncode
        except (subprocess.TimeoutExpired, OSError):
            code = -1
        try:
            return code, json.loads(path.read_text())
        except (OSError, ValueError):
            return -1, {}


def publish(report):
    folder = Path("live-results")
    folder.mkdir(exist_ok=True)
    (folder / "results.json").write_text(json.dumps(report, indent=2))
    counts = " · ".join(f"{key} {value}" for key, value in report["counts"].items())
    title = f'Live smoke · {report["suite"]} · {report["browser"]} · {report["outcome"]}'
    meta = f'{report["started_ist"]} IST · {report["seconds"]}s · Preflight blockers {report["blockers"]}'
    columns = ("Case", "Check", "Status", "Seconds")
    rows = [columns] + [tuple(map(str, row.values())) for row in report["checks"]]
    table = "".join("<tr><td>" + "</td><td>".join(row) + "</td></tr>" for row in rows)
    (folder / "index.html").write_text(f"""<!doctype html><meta charset="utf-8">
<title>{title}</title><style>body{{font:17px system-ui;color:#183252;margin:5%}}
table{{border-collapse:collapse;width:100%}}td{{padding:12px;border-bottom:1px solid #ccd}}
tr:first-child{{background:#183252;color:white}}</style>
<h1>{title}</h1><p>{meta}</p><p>{counts}</p><table>{table}</table>
<p>Partial coverage only. No subject or batch saves.</p>""")
    print(title, meta, counts)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as out:
            print(f"## {title}\n{meta}\n\n{counts}\n", file=out)
            rows.insert(1, ("---",) * 4)
            for row in rows:
                print("| " + " | ".join(row) + " |", file=out)


def main():
    start = monotonic()
    stamp = datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S")
    suite = os.environ.get("EVA_SUITE", "Login")
    nodes = SUITES[suite]
    browser = os.environ.get("EVA_BROWSER")
    if browser not in ("chromium", "firefox", "webkit"):
        browser = "Unknown"
    reasons = {reason for node in nodes for reason in blockers(node)}
    code, results = (1, {}) if reasons else execute(nodes)
    rows = []
    for node in nodes:
        case, label = CHECKS[node]
        row = results.get(node, {})
        status = row.get("status")
        if status not in STATES:
            status = "Blocked" if reasons else "Not run"
        rows.append(dict(case=case, check=label, status=status, seconds=round(float(row.get("seconds", 0)), 3)))
    counts = {s: sum(row["status"] == s for row in rows) for s in STATES}
    success = code == 0 and counts["Passed"] == len(nodes)
    publish(dict(suite=suite, browser=browser, started_ist=stamp, seconds=round(monotonic()-start, 3),
                 outcome="Blocked" if reasons else "Passed" if success else "Failed",
                 blockers=len(reasons), counts=counts, checks=rows))
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
