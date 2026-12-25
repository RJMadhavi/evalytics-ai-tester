"""Check sprint records offline, retaining the historical CSV formats."""
import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
FIELDS = "date planned_hours actual_hours hours_remaining tasks_completed tasks_remaining blockers notes".split()
HOURS = ("planned_hours", "actual_hours", "hours_remaining")


def check_csv(path, number):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        expected = FIELDS if number >= 3 else (
            ["date", "actual_hours", "hours_remaining", "notes"] if number == 2
            else ["date", "hours_remaining", "notes"]
        )
        if reader.fieldnames != expected:
            raise ValueError("expected " + ",".join(expected))
        previous = None
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"wrong field count on line {reader.line_num}")
            day = date.fromisoformat(row["date"])
            if day.isoformat() != row["date"] or (previous and day < previous):
                raise ValueError(f"invalid date order or format on line {reader.line_num}")
            previous = day
            for key in HOURS:
                if row.get(key):
                    value = Decimal(row[key])
                    if not value.is_finite() or value < 0:
                        raise ValueError(f"invalid {key} on line {reader.line_num}")
            if not row["hours_remaining"] and not row["notes"].strip():
                raise ValueError("explain missing remaining effort in notes")
        if not previous:
            raise ValueError("no observations")


def check(root=ROOT, branch=""):
    names = {f"sprint-{i:02}" for i in range(5)}
    for source in [branch, *(p.stem for p in (root / "docs/sprints").glob("sprint-*.md")),
                   *(p.name for p in (root / "sprints").glob("sprint-*") if p.is_dir())]:
        match = re.fullmatch(r"(?:claude/)?(sprint-\d{2,})(?:-open|-close)?", source)
        if match:
            names.add(match[1])
    errors = []
    for name in sorted(names):
        folder = root / "sprints" / name
        number = int(name.split("-")[1])
        required = ["plan.md", "notes.md", "burndown.csv"]
        plan = folder / "plan.md"
        active = plan.is_file() and "Lifecycle: active" in plan.read_text().splitlines()
        if number <= 4 or not active or branch.endswith("-close") and name in branch:
            required += ["review.md", "retro.md"]
        for filename in required:
            path = folder / filename
            try:
                if filename.endswith(".csv"):
                    check_csv(path, number)
                elif not path.read_text(encoding="utf-8").strip():
                    raise ValueError("empty record")
            except (OSError, ValueError, InvalidOperation, csv.Error) as exc:
                errors.append(f"{name}/{filename}: {exc}")
    return errors


if __name__ == "__main__":
    errors = check(branch=sys.argv[1] if len(sys.argv) > 1 else "")
    if errors:
        sys.exit("\n".join(errors))
    print("Sprint records validated")
