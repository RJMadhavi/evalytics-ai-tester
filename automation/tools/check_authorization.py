#!/usr/bin/env python3
"""Fail-closed authorization gate for manually dispatched browser/agent workflows."""
import argparse, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
REPO = ROOT.parent
sys.path.insert(0, str(ROOT))
from common.authorization import require_authorization
from common.guardrails import GuardrailError, load_allowed_hosts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", required=True)
    parser.add_argument("--scope", required=True)
    args = parser.parse_args()
    hosts = load_allowed_hosts(ROOT / "config" / "allowed-hosts.json")
    try:
        require_authorization(REPO / "docs" / "governance" / "AUTHORIZATION.md",
                              args.target, [args.scope], allowed_hosts=hosts)
    except GuardrailError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
