#!/usr/bin/env python3
"""Print low/high coefficient intervals after lambda-slice normalization."""

from __future__ import annotations

import argparse
import importlib.util
from collections import defaultdict
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "combined", HERE / "check-missing-combined-explicit-minor.py")
assert SPEC is not None and SPEC.loader is not None
COMBINED = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(COMBINED)


def inspect(s, prime):
    D = 2 * s + 1
    L = (2 * s * s - s + 3) // 2
    groups = defaultdict(list)
    for lam, poly in COMBINED.normalized_missing_columns(s, L - 1, prime):
        low = next(i for i, value in enumerate(poly) if value)
        high = max(i for i, value in enumerate(poly) if value)
        groups[lam].append((low - (D - 3), high - (D - 3)))
    return {"s": s, "slices": [
        (lam, intervals) for lam, intervals in sorted(groups.items())]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", type=int)
    parser.add_argument("--prime", type=int, default=1009)
    args = parser.parse_args()
    print(inspect(args.s, args.prime))
