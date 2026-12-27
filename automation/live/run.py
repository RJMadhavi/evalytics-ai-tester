"""Keep browser output, authentication details and raw assertion failures private."""
from datetime import datetime
import os
from pathlib import Path
import subprocess
import sys
from time import monotonic

from common.live_safety import IST
from common.preflight import LOGIN_NODE, blockers


def main():
    start = monotonic()
    stamp = datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S IST")
    reasons = blockers(LOGIN_NODE)
    status = "Blocked"
    if not reasons:
        status = "Failed"
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pytest", "automation/" + LOGIN_NODE,
                 "-p", "live.result", "-q", "--tb=no", "-p", "no:cacheprovider", "--maxfail=1"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=65,
            )
            if result.returncode == 0:
                status = "Passed"
            elif result.returncode == 6:
                status = "Skipped"
        except subprocess.TimeoutExpired:
            pass
    counts = " | ".join(f"{key} {int(key == status)}" for key in ("Passed", "Failed", "Blocked", "Skipped"))
    summary = (f"EVA-TC0101 · Owner login and dashboard smoke only · {stamp} · "
               f"{monotonic()-start:.1f}s · {counts} · Preflight blockers {len(reasons)}")
    print(summary)
    Path("login-summary.html").write_text(f'<!doctype html><meta charset="utf-8"><h1>{summary}</h1>')
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as out:
            print(summary, file=out)
    return 0 if status == "Passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
