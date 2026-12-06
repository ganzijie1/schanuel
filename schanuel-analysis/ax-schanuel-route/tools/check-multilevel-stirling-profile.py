#!/usr/bin/env python3
"""Verify the multilevel Stirling rank profile from Note 1076."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "boundary_symbol", HERE/"check-general-stable-boundary-symbol.py")
assert SPEC is not None and SPEC.loader is not None
BOUNDARY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BOUNDARY)


def delta(n: int) -> int:
    return sum((3*r+1)//2 for r in range(1, n+1))


def predicted(s: int, level: int):
    R = 2*(s+1)**2
    B = s*s+3*s+1
    F = s*(s+1)*(3*s*s+8*s+7)//3
    lower = B*R-F
    expected = [lower]
    for k in range(1, s+1):
        expected.append(lower+k*(R-2)-delta(max(k-level-1, 0)))
    final_defect = delta(s-level)
    if s == 1 and level == 0:
        final_defect = 1
    expected.append(lower+s*(R-2)+2*s-final_defect)
    return expected


def audit(s: int):
    profiles = {}
    for level in range(s+1):
        result = BOUNDARY.audit_page(
            s, chart_only=True, stirling_levels=level)
        want = predicted(s, level)
        assert result["ranks"] == want, (s, level, result["ranks"], want)
        profiles[level] = result["ranks"]
    full = profiles[s]
    assert all(profiles[level] != full for level in range(s))
    return profiles


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--include-five", action="store_true")
    args = parser.parse_args()
    pages = range(1, 6 if args.include_five else 5)
    for s in pages:
        print({"s": s, "minimum_full_level": s,
               "profiles": audit(s)}, flush=True)
    print("PASS: every audited prefix follows the shifted delta profile")
