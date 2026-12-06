#!/usr/bin/env python3
"""Verify the Pascal-chain extension inverse and terminal coordinates."""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from math import comb, factorial, prod
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC_W = importlib.util.spec_from_file_location(
    "wedge", HERE / "check-interior-canonical-wedge-minor.py")
assert SPEC_W is not None and SPEC_W.loader is not None
WEDGE = importlib.util.module_from_spec(SPEC_W)
SPEC_W.loader.exec_module(WEDGE)


def extension_coefficients(R, P):
    assert P >= 1
    return [(-1) ** (P - q - 1) * comb(R + P - q - 1, P - q)
            for q in range(P)]


def verify_extension(R, P):
    coefficients = extension_coefficients(R, P)
    for p in range(P):
        lhs = sum(comb(R + p, q) * coefficients[q] for q in range(P))
        assert lhs == comb(R + p, P)


def audit(s):
    width, _last, _all_rows, rows, old_columns, current_columns = WEDGE.parameters(s)
    old = WEDGE.rational_matrix(s, rows, old_columns)
    current = WEDGE.rational_matrix(s, rows, current_columns)
    coordinates = old.inv() * current
    R = 2 * s + 1
    m = s - 3
    extension_checks = 0
    coordinate_checks = 0

    for P in range(1, m + 2):
        verify_extension(R, P)
        extension_checks += P

    for j in range(1, s - 1):
        pairs = s - 1 - j
        start = (j - 1) * width
        for q in range(pairs):
            P = q + j
            rising = prod(R + h for h in range(j))
            expected = ((-1) ** (j - 1) * comb(P, j) * rising)
            for delta in range(2):
                row = start + 2 * q + delta
                column = 2 * P + delta
                actual = coordinates[row, column]
                actual_fraction = Fraction(int(actual.p), int(actual.q))
                assert actual_fraction == Fraction(expected), (
                    s, j, q, delta, actual_fraction, expected)
                coordinate_checks += 1

        # No rows beyond the Ferrers support occur in source j.
        for a in range(2 * pairs, width):
            row = start + a
            assert all(coordinates[row, column] == 0
                       for column in range(width))

    return {"s": s, "pascal_extension_equations": extension_checks,
            "exact_terminal_diagonal_entries": coordinate_checks,
            "terminal_support_verified": True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[3, 4, 5, 6])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
