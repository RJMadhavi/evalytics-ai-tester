"""Immutable, allow-listed tenant profile loading for the functional pilot."""
from dataclasses import dataclass
from pathlib import Path
import tomllib
from urllib.parse import urlsplit

from common.guardrails import GuardrailError, require_host_allowed


@dataclass(frozen=True)
class TenantProfile:
    profile_id: str
    tenant_mode: str
    academy_name: str
    tenant_id: str
    base_url: str


def load_tenant_profile(path: str | Path, allowed_hosts: tuple[str, ...]) -> TenantProfile:
    """Load one explicitly configured tenant; never discover or select tenants dynamically."""
    config_path = Path(path)
    try:
        data = tomllib.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise GuardrailError(f"Cannot read tenant profile: {config_path}") from exc

    required = ("profile_id", "tenant_mode", "academy_name", "tenant_id", "base_url")
    if any(not isinstance(data.get(key), str) or not data[key].strip() for key in required):
        raise GuardrailError("Tenant profile is missing one or more required string fields")
    if data.get("enabled") is not True:
        raise GuardrailError("Tenant profile is not explicitly enabled")
    if data["tenant_mode"] != "single":
        raise GuardrailError("The current functional pilot supports single-tenant mode only")

    target = data["base_url"].strip().rstrip("/")
    require_host_allowed(target, allowed_hosts)
    parsed = urlsplit(target)
    if parsed.path or parsed.query or parsed.fragment or parsed.port not in (None, 443):
        raise GuardrailError("Tenant base_url must be an HTTPS origin without path, query or fragment")

    return TenantProfile(
        profile_id=data["profile_id"],
        tenant_mode=data["tenant_mode"],
        academy_name=data["academy_name"],
        tenant_id=data["tenant_id"],
        base_url=target,
    )
