#!/usr/bin/env python3
"""Verify the Newton--Krawtchouk form of every primitive-wedge entry."""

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


def choose(n: int, k: int):
    return comb(n, k) if 0 <= k <= n else 0


def kernel_parameters(s, row, column):
    epsilon, eta, rho, y = row
    delta, beta, P, X = column
    L = min(2 * s + 1 + rho, 3 * s - 2 - eta - 2 * y)
    if beta == 0:
        c = s + 4 + 2 * rho + epsilon + eta + 2 * y + X - delta
        A = 2 * s + 1 - delta
        k = (2 * s - 6 + delta - 2 * X - 2 * rho - epsilon
             - 2 * eta - 4 * y)
    else:
        c = (s + 2 + 2 * rho + epsilon + eta + 2 * y
             - 2 * X - delta)
        A = 2 * s - 1 - 2 * X - delta
        k = (2 * s - 4 + 2 * X + delta - 2 * rho - epsilon
             - 2 * eta - 4 * y)
    return L, c, A, k


def audit(s):
    matrix, rows, columns = LADDER.primitive_data(s)
    checks = 0
    for i, row in enumerate(rows):
        for j, column in enumerate(columns):
            _delta, _beta, P, _X = column
            L, c, A, k = kernel_parameters(s, row, column)
            assert P >= 0
            value = (Fraction(0) if c < P else
                     Fraction(factorial(L), factorial(c))
                     * choose(c, P) * choose(A - 2 * P, k))
            assert value.denominator == 1
            assert value.numerator == int(matrix[i, j]), (s, row, column, value,
                                                int(matrix[i, j]))
            checks += 1
    return {"s": s, "newton_kernel_entries": checks}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[3, 4, 5, 6, 7])
    args = parser.parse_args()
    for order in args.s:
        print(audit(order), flush=True)
