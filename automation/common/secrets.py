"""Repository-independent, tenant-scoped runtime credential access.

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
_TENANT_ID = re.compile(r"^[a-z0-9][a-z0-9-]*$")


class SecretConfigurationError(RuntimeError):
    """Raised when a required runtime credential is unavailable or invalid."""


def _keyring_value(service: str, name: str) -> str | None:
    """Read a value from an installed OS keyring backend, if available."""
    try:
        import keyring  # type: ignore[import-not-found]
    except ImportError:
        return None

    try:
        return keyring.get_password(service, name)
    except Exception:
        # A missing/locked backend may still be handled by an interactive prompt.
        return None


def get_secret(
    name: str,
    *,
    tenant_id: str,
    environ: Mapping[str, str] | None = None,
    keyring_get: Callable[[str, str], str | None] | None = None,
    prompt: Callable[[str], str] | None = None,
    interactive: bool | None = None,
) -> str:
    """Resolve a tenant-scoped value without exposing it.

    Resolution order for normal execution:
      1. Process environment (GitHub Actions or explicitly configured local env).
      2. OS credential store through the optional Python keyring package.
      3. Hidden prompt, only when a terminal is available.

    The local keyring service is evalytics-qa:<tenant_id> so values for
    different tenants cannot collide. Supplying environ is a deterministic
    test seam: only that mapping is consulted, with no keyring/prompt fallback.
    """
    if not isinstance(name, str) or not _SECRET_NAME.fullmatch(name):
        raise SecretConfigurationError(
            "Credential names must be uppercase environment-variable identifiers"
        )
    if not isinstance(tenant_id, str) or not _TENANT_ID.fullmatch(tenant_id):
        raise SecretConfigurationError("A valid registered tenant_id is required")

    service = f"evalytics-qa:{tenant_id}"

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
        value = reader(service, name)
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
        f"Required runtime value '{name}' is unavailable for tenant '{tenant_id}'; "
        "configure the executing GitHub environment, tenant-scoped OS keyring, "
        "or an interactive prompt"
    )
