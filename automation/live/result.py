"""Prevent pytest's successful exit for an entirely skipped pilot."""
from common.preflight import LOGIN_NODE

passed = []


def pytest_runtest_logreport(report):
    if report.when == "call" and report.passed:
        passed.append(report.nodeid)


def pytest_sessionfinish(session, exitstatus):
    if exitstatus == 0 and passed != [LOGIN_NODE]:
        session.exitstatus = 6
