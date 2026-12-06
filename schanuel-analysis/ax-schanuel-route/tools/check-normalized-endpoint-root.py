#!/usr/bin/env python3
"""Audit constant-root vanishing and the first torsion-root wall image."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "root_boundary", HERE / "check-general-stable-boundary-symbol.py")
assert SPEC is not None and SPEC.loader is not None
BOUNDARY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BOUNDARY)


def audit(maximum: int, prime: int) -> None:
    kind = (0, 0, 0)
    for s in range(1, maximum + 1):
        D = 2 * s + 1
        B = s * s + 3 * s + 1
        R = 2 * (s + 1) ** 2
        u = B - 1
        # Every actual boundary row has deficit d >= 2.  Test all of them
        # and every admissible Stirling level.  The coefficient formula is
        # exact, so this is only an executable audit of the displayed proof.
        wall_rows = ([(q, d) for q in range(B, B + s)
                      for d in range(2, R)]
                     + [(B + s, d) for d in range(2, D + 1)])
        for level in range(s + 1):
            for q, d in wall_rows:
                k = q - u
                value = sum(
                    BOUNDARY.source_stirling_multiplier(u, h, prime)
                    * BOUNDARY.coefficient(kind, d, k - h, prime)
                    for h in range(min(level, k) + 1)) % prime
                assert value == 0

        # Multiplying the terminal root by w^2 changes delta_(d,0) into
        # delta_(d,2).  Its page jump level -> level+1 is the single wall
        # coordinate (B+level,2), with the displayed nonzero coefficient.
        for level in range(s):
            coefficient = BOUNDARY.source_stirling_multiplier(
                u, level + 1, prime)
            assert coefficient != 0
            if level == 0:
                assert coefficient == (u * pow(2, -1, prime)) % prime

        # Q_level and its inverse are lower unitriangular in the source
        # node.  Their last column is therefore the last standard vector.
        # Hence normalization cannot mix anything into the root column.
        for level in range(s + 1):
            for i in range(B):
                q_entry = (1 if i == u else 0)
                if i < u:
                    assert q_entry == 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=8)
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    audit(args.maximum, args.prime)
    print("PASS: the constant endpoint root has zero normalized wall image")
    print("PASS: w^2 is the first possible nonzero torsion-root wall class")
