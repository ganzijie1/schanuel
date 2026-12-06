#!/usr/bin/env python3
"""Symbolic checks for the defect-one excess cofactor line of Note 1367."""

from __future__ import annotations

import argparse
import sympy as sp


def audit(n: int):
    entries = sp.symbols(f"a0:{(n + 1) * n}")
    matrix = sp.Matrix(n + 1, n, entries)
    cofactors = sp.Matrix([
        (-1) ** i * matrix.extract(
            [r for r in range(n + 1) if r != i], range(n)
        ).det()
        for i in range(n + 1)
    ])
    residual = (cofactors.T * matrix).applyfunc(sp.expand)
    assert residual == sp.zeros(1, n)

    z = sp.symbols(f"z0:{n}")
    b = sp.symbols(f"b0:{n}")
    jacobian = sp.zeros(n + 1, n)
    for i in range(n):
        jacobian[i, i] = 1
    for j in range(n):
        jacobian[n, j] = b[j]
    normal_cofactor = sp.Matrix([
        (-1) ** i * jacobian.extract(
            [r for r in range(n + 1) if r != i], range(n)
        ).det()
        for i in range(n + 1)
    ])
    expected = sp.Matrix([(-b[i]) for i in range(n)] + [1])
    # The cofactor vector has one global orientation depending on n.
    assert normal_cofactor == expected or normal_cofactor == -expected
    assert (normal_cofactor.T * jacobian) == sp.zeros(1, n)
    return {"n": n, "matrix_shape": matrix.shape,
            "cofactor_entries": n + 1,
            "clean_kernel": [str(x) for x in normal_cofactor]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=4)
    args = parser.parse_args()
    reports = [audit(n) for n in range(1, args.maximum + 1)]
    print(reports)
    print("PASS: generic defect-one cofactor annihilates the D-Jacobian")
