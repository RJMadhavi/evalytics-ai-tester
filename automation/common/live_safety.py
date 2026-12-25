"""Fail-closed preflight checks for owner-approved live Evalytics windows."""
import os
from datetime import date, datetime, time
from zoneinfo import ZoneInfo

IST = ZoneInfo("Asia/Kolkata")
START = time(22, 0)
END = time(7, 0)


def live_window_problems(*, now=None, environ=None):
    env = os.environ if environ is None else environ
    current = now.astimezone(IST) if now else datetime.now(IST)
    clock = current.time().replace(tzinfo=None)
    problems = []
    if current.weekday() == 6 or not (clock >= START or clock < END):
        problems.append("Live testing is permitted only Monday-Saturday, 22:00-07:00 IST")
    if env.get("EVA_EXAM_DATES_CONFIRMED") != "1":
        problems.append("Scheduled exam dates have not been confirmed with the owner for this run")
    exam_dates = {x.strip() for x in env.get("EVA_EXAM_DATES", "").split(",") if x.strip()}
    try:
        if any(date.fromisoformat(day).isoformat() != day for day in exam_dates):
            problems.append("Exam dates require YYYY-MM-DD")
    except ValueError:
        problems.append("Invalid scheduled exam date")
    if current.date().isoformat() in exam_dates:
        problems.append("Live testing is blocked on a scheduled exam date")
    if env.get("EVA_EMERGENCY_CONTACT_CONFIRMED") != "1":
        problems.append("Emergency stop contact availability has not been confirmed")
    if env.get("EVA_LIVE_TESTS_ENABLED") != "1":
        problems.append("EVA_LIVE_TESTS_ENABLED=1 is required")
    if env.get("EVA_KILL") == "1":
        problems.append("Emergency kill switch is active")
    return problems
