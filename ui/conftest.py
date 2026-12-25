"""Retired public UI entry point. Never probe an unreviewed host."""
import pytest


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_setup(item):
    raise pytest.UsageError("Legacy UI disabled. Use the guarded automation/ pilot.")
