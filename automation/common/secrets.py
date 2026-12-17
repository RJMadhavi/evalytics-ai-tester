"""Minimal secret access for automation.

Secrets are injected by the execution environment (for example, GitHub
environment secrets). This module never reads credentials from repository
files, tenant profiles, command-line arguments, or test data.
"""
import os
import re
from collections.abc import Mapping


_SECRET_NAME = re.compile(r"^EVA_[A-Z0-9_]+$")


class SecretConfigurationError(RuntimeError):
    """Raised when a required runtime secret is missing or misnamed."""


def get_secret(name: str, *, environ: Mapping[str, str] | None = None) -> str:
    """Return one required runtime secret without exposing its value.

    The caller is responsible for using the returned value only in the
    operation that requires it. Never include it in logs, reports, assertion
    messages, URLs, or test identifiers.
    """
    if not isinstance(name, str) or not _SECRET_NAME.fullmatch(name):
        raise SecretConfigurationError(
            "Secret names must use the EVA_UPPER_SNAKE_CASE convention"
        )

    source = os.environ if environ is None else environ
    value = source.get(name)
    if not isinstance(value, str) or not value:
        raise SecretConfigurationError(
            f"Required runtime secret '{name}' is not available"
        )
    return value
