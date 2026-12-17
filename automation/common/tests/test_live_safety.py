from datetime import datetime
from zoneinfo import ZoneInfo

from common.live_safety import live_window_problems

IST = ZoneInfo("Asia/Kolkata")


def env(**overrides):
    values = {"EVA_LIVE_TESTS_ENABLED": "1", "EVA_EMERGENCY_CONTACT_CONFIRMED": "1", "EVA_EXAM_DATES_CONFIRMED": "1", "EVA_EXAM_DATES": ""}
    values.update(overrides)
    return values


def test_allows_monday_overnight_window():
    assert live_window_problems(now=datetime(2026, 12, 14, 22, 30, tzinfo=IST), environ=env()) == []


def test_allows_saturday_early_morning_window():
    assert live_window_problems(now=datetime(2026, 12, 19, 6, 30, tzinfo=IST), environ=env()) == []


def test_blocks_sunday():
    assert any("Monday-Saturday" in p for p in live_window_problems(
        now=datetime(2026, 12, 20, 1, 0, tzinfo=IST), environ=env()))


def test_blocks_outside_window():
    assert any("Monday-Saturday" in p for p in live_window_problems(
        now=datetime(2026, 12, 14, 21, 59, tzinfo=IST), environ=env()))


def test_blocks_exam_date():
    assert any("exam date" in p for p in live_window_problems(
        now=datetime(2026, 12, 14, 23, 0, tzinfo=IST),
        environ=env(EVA_EXAM_DATES="2026-12-14,2026-12-15")))


def test_requires_exam_date_confirmation():
    assert any("exam dates have not been confirmed" in p for p in live_window_problems(
        now=datetime(2026, 12, 14, 23, 0, tzinfo=IST),
        environ=env(EVA_EXAM_DATES_CONFIRMED="0")))


def test_requires_emergency_contact_confirmation():
    assert any("Emergency stop contact" in p for p in live_window_problems(
        now=datetime(2026, 12, 14, 23, 0, tzinfo=IST),
        environ=env(EVA_EMERGENCY_CONTACT_CONFIRMED="0")))


def test_kill_switch_blocks_preflight():
    assert any("kill switch" in p for p in live_window_problems(
        now=datetime(2026, 12, 14, 23, 0, tzinfo=IST), environ=env(EVA_KILL="1")))


def test_live_switch_is_required():
    assert any("EVA_LIVE_TESTS_ENABLED" in p for p in live_window_problems(
        now=datetime(2026, 12, 14, 23, 0, tzinfo=IST),
        environ=env(EVA_LIVE_TESTS_ENABLED="0")))
