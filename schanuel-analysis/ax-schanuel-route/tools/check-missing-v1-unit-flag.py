#!/usr/bin/env python3
"""Verify the unit quadratic-monomial flag for the missing v=1 chart."""

from __future__ import annotations

import argparse

import sympy as sp


def audit(s):
    z = sp.symbols("z")
    columns = []
    for m in range(1, s + 1):
        upper = sp.expand(
            z ** (2 * s - 1) * (2 + z) ** (m - 1) * (1 + z) ** (m + 1))
        lower = sp.expand(
            z ** (2 * s - 2) * (2 + z) ** (m - 1) * (1 + z) ** (m + 2))
        columns.extend([upper, lower])
    rows = range(2 * s - 2, 4 * s - 2)
    matrix = sp.Matrix([
        [polynomial.coeff(z, degree) for polynomial in columns]
        for degree in rows
    ])
    assert matrix.det() == (-1) ** s
    return {"s": s, "determinant": int(matrix.det())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=list(range(1, 9)))
    args = parser.parse_args()
    for value in args.s:
        print(audit(value))
