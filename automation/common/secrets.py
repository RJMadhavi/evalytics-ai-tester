"""Repository-independent runtime credential access.

GitHub Actions injects the executing repository's environment secrets as
process environment variables. Local runs may use an OS keyring or a hidden
interactive prompt. This module never persists credentials itself.
"""
from __future__ import annotations

import getpass
import os
import re
import sys
from collections.abc import Mapping
from typing import Callable

_SECRET_NAME = re.compile(r"^[A-Z][A-Z0-9_]*$")
_KEYRING_SERVICE = "evalytics-qa"


class SecretConfigurationError(RuntimeError):
    """Raised when a required runtime credential is unavailable or invalid."""


def _keyring_value(name: str) -> str | None:
    """Read a value from an installed OS keyring backend, if available."""
    try:
        import keyring  # type: ignore[import-not-found]
    except ImportError:
        return None

    try:
        return keyring.get_password(_KEYRING_SERVICE, name)
    except Exception:
        # A missing/locked backend may still be handled by an interactive prompt.
        return None


def get_secret(
    name: str,
    *,
    environ: Mapping[str, str] | None = None,
    keyring_get: Callable[[str], str | None] | None = None,
    prompt: Callable[[str], str] | None = None,
    interactive: bool | None = None,
) -> str:
    """Resolve a required value without exposing it.

    Resolution order for normal execution:
      1. Process environment (GitHub Actions or explicitly configured local env).
      2. OS credential store through the optional Python keyring package.
      3. Hidden prompt, only when a terminal is available.

    Supplying environ is a deterministic test seam: only that mapping is
    consulted, and no keyring or prompt fallback occurs.
    """
    if not isinstance(name, str) or not _SECRET_NAME.fullmatch(name):
        raise SecretConfigurationError(
            "Credential names must be uppercase environment-variable identifiers"
        )

    if environ is not None:
        value = environ.get(name)
        if not isinstance(value, str) or not value:
            raise SecretConfigurationError(
                f"Required runtime value '{name}' is missing or empty"
            )
        return value

    value = os.environ.get(name)
    if value is not None:
        if not value:
            raise SecretConfigurationError(
                f"Required runtime value '{name}' is empty"
            )
        return value

    reader = keyring_get or _keyring_value
    try:
        value = reader(name)
    except Exception:
        value = None
    if isinstance(value, str) and value:
        return value

    can_prompt = sys.stdin.isatty() if interactive is None else interactive
    if can_prompt:
        ask = prompt or (lambda label: getpass.getpass(f"Enter {label}: "))
        value = ask(name)
        if isinstance(value, str) and value:
            return value

    raise SecretConfigurationError(
        f"Required runtime value '{name}' is unavailable; configure the executing "
        "GitHub environment, local OS keyring, or an interactive prompt"
    )
