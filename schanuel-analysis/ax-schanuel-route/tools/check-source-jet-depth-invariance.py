#!/usr/bin/env python3
"""Check stable depth invariance after the smallest chart truncation."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "actual_triangle", HERE / "check-actual-triangular-jet-modp.py"
)
assert SPEC is not None and SPEC.loader is not None
TRIANGLE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TRIANGLE)


def audit(max_s: int, prime: int):
    words = {}
    reports = []
    # (s,n)=(2,2) is an explicit exceptional chart-boundary case: its
    # second pivot is (1,2,2,0).  The stable word begins at s=3.
    for n in range(2, max_s + 1):
        for s in range(max(3, n), max_s + 1):
            report = TRIANGLE.audit(s, n, prime)
            word = tuple(report["source_pivots"])
            if n in words:
                assert word == words[n], (n, s, word, words[n])
            else:
                words[n] = word
            reports.append((s, n, len(word), word[:n], word[n:]))
    return words, reports


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=5)
    parser.add_argument("--primes", nargs="+", type=int, default=[1_000_003])
    args = parser.parse_args()
    for prime in args.primes:
        words, reports = audit(args.max_s, prime)
        print({"prime": prime, "words": words})
        print({"prime": prime, "cases": [(s, n, size) for s, n, size, _, _ in reports]})
    print("PASS: intrinsic source-jet pivot word is depth-independent in the audited stable range")
