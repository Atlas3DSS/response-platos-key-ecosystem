#!/usr/bin/env python3
"""Deterministic verifier entrypoint for PK-004 (delegates to hub scripts/verify_common.py)."""

from __future__ import annotations

import sys
from pathlib import Path

UNIT_ROOT = Path(__file__).resolve().parent.parent
HUB_SCRIPTS = UNIT_ROOT.parent.parent / "scripts"
if str(HUB_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(HUB_SCRIPTS))

from verify_common import run_verify_response_cli  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(run_verify_response_cli(UNIT_ROOT))
