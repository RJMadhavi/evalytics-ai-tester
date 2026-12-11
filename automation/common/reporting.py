"""Safe helpers for test reports. Never persist credential-like values."""

from common.guardrails import redact_sensitive


def safe_report(payload):
    """Return a copy of report data with credential-like fields redacted."""
    return redact_sensitive(payload)
