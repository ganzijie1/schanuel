#!/usr/bin/env python3
"""Audit the totally nonnegative Pascal array in the all-order cascade."""

from __future__ import annotations

import argparse
from itertools import combinations

import sympy as sp


def entry(q: int, ell: int):
    if ell < 1 or ell > q + 1:
        return sp.Rational(0)
    return sp.binomial(q + ell, q - ell + 1) / sp.factorial(ell)


def audit(size: int):
    matrix = sp.Matrix(size, size, lambda q, j: entry(q, j + 1))
    negative = []
    nonzero = 0
    for order in range(1, size + 1):
        for rows in combinations(range(size), order):
            for columns in combinations(range(size), order):
                determinant = matrix.extract(rows, columns).det()
                if determinant < 0:
                    negative.append((rows, columns, determinant))
                if determinant:
                    nonzero += 1
    assert not negative
    expected_diagonal = sp.prod(sp.Rational(1, sp.factorial(j + 1))
                                for j in range(size))
    assert matrix.det() == expected_diagonal
    return {"size": size, "nonzero_minors": nonzero,
            "determinant": str(matrix.det())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, default=7)
    args = parser.parse_args()
    print(audit(args.size))
    print("PASS: the audited boundary-cascade Pascal array is totally nonnegative")
