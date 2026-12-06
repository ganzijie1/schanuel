#!/usr/bin/env python3
"""Check explicit terminal multilevel relations in the actual coefficient formula."""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from math import comb
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "coeff", HERE / "check-d2-finite-lower-packet-counterexample.py")
assert SPEC is not None and SPEC.loader is not None
COEFF = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(COEFF)


def value(u, d_top, m, v, q_row, deficit):
    answer = Fraction(0)
    for j in range(v + 1):
        kind = (d_top - m - j, m - j, j)
        scalar = (-1) ** j * comb(v, j) * 2 ** j
        answer += scalar * COEFF.coefficient(kind, deficit, q_row - u)
    return answer


def audit(s):
    B = s * s + 3 * s + 1
    D = 2 * s + 1
    vectors = 0
    for v in range(1, s + 1):
        for m in range(v, s + 1):
            for d_top in (D - 1, D):
                first_u = B - m - v
                assert first_u >= 0
                for u in range(first_u, B):
                    vectors += 1
                    for q_row in range(B):
                        for deficit in range(2, D + 2 * s + 2):
                            assert value(u, d_top, m, v, q_row, deficit) == 0

                # At the earliest terminal translate, the first wall row is
                # the Pascal vector predicted by B(0) Q_1^v.
                u = first_u
                expected = {
                    d_top + v + k:
                    Fraction((-1) ** v * 2 ** (m - v) * comb(v, k))
                    for k in range(v + 1)
                }
                actual = {
                    deficit: value(u, d_top, m, v, B, deficit)
                    for deficit in range(2, D + 2 * s + 2)
                    if value(u, d_top, m, v, B, deficit)
                }
                assert actual == expected, (s, v, m, d_top, actual, expected)
    return {"s": s, "explicit_terminal_kernel_vectors": vectors,
            "all_lower_rows_zero": True,
            "first_wall_pascal_vectors": True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3, 4])
    args = parser.parse_args()
    for page in args.pages:
        print(audit(page), flush=True)
