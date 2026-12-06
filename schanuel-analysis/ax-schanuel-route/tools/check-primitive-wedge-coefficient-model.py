#!/usr/bin/env python3
"""Verify the common bivariate coefficient model of the primitive wedge."""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from math import comb, factorial
from pathlib import Path


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ladder", HERE / "check-primitive-wedge-unit-pivot-ladder.py")
assert SPEC is not None and SPEC.loader is not None
LADDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(LADDER)


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def row_model(s, key):
    epsilon, eta, rho, y = key
    u, d = 2 * rho + epsilon, 2 * y + eta
    C = s + 4 + u + d
    K = 2 * s - 6 - u - 2 * d
    L = min(2 * s + 1 + u // 2, 3 * s - 2 - d)
    return C, K, L


def column_model(s, key):
    delta, beta, P, X = key
    if beta == 0:
        EY = P - X + delta
        EZ = 2 * X - delta
        AX = 2 * s + 1 - delta - 2 * P
        base_Y = -X + delta
        base_X = 2 * s + 1 - delta
    else:
        EY = P + 2 + 2 * X + delta
        EZ = -2 - 2 * X - delta
        AX = 2 * s - 1 - 2 * X - delta - 2 * P
        base_Y = 2 + 2 * X + delta
        base_X = 2 * s - 1 - 2 * X - delta
    assert EY == base_Y + P
    assert AX == base_X - 2 * P
    return P, EY, EZ, AX, base_Y, base_X


def audit(s):
    matrix, rows, columns = LADDER.primitive_data(s)
    checks = 0
    for i, row in enumerate(rows):
        C, K, L = row_model(s, row)
        for j, column in enumerate(columns):
            P, EY, EZ, AX, _base_Y, _base_X = column_model(s, column)
            y_index = C - EY
            z_index = K - EZ
            coefficient = (Fraction(0) if y_index < 0 else
                           Fraction(1, factorial(y_index))
                           * choose(AX, z_index))
            value = Fraction(factorial(L), factorial(P)) * coefficient
            assert value.denominator == 1
            assert value.numerator == int(matrix[i, j]), (
                s, row, column, value, int(matrix[i, j]))
            checks += 1
    return {"s": s, "bivariate_coefficient_entries": checks}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[3, 4, 5, 6, 7])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
