#!/usr/bin/env python3
"""Audit strict sign regularity of arbitrary reciprocal-factorial minors."""

from __future__ import annotations

import argparse
from itertools import combinations

import sympy as sp


def audit(size: int):
    matrix = sp.Matrix(
        size, size, lambda i, j: sp.Rational(1, sp.factorial(i+j)))
    checked = 0
    for order in range(1, size + 1):
        expected_sign = -1 if order * (order - 1) // 2 % 2 else 1
        for rows in combinations(range(size), order):
            for columns in combinations(range(size), order):
                determinant = matrix.extract(rows, columns).det()
                assert determinant != 0
                assert sp.sign(determinant) == expected_sign
                checked += 1
    return {"size": size, "strict_minors": checked}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, default=7)
    args = parser.parse_args()
    print(audit(args.size))
    print("PASS: every audited reciprocal-factorial minor has the "
          "predicted strict sign")
