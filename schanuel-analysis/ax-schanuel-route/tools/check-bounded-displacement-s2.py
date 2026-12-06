#!/usr/bin/env python3
"""Exact rational counterexample to the local Note-1162 cap."""

from __future__ import annotations

import importlib.util
from math import factorial

import sympy as sp


HERE = __file__.rsplit("\\", 1)[0]
SPEC = importlib.util.spec_from_file_location(
    "boundary", HERE + "\\check-general-stable-boundary-symbol.py")
assert SPEC is not None and SPEC.loader is not None
BOUNDARY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BOUNDARY)


def coefficient(kind, ell, d):
    a, r, _v = kind
    if d < a + r + 2 * ell:
        return sp.Rational(0)
    value = sp.Rational(0)
    for alpha in range(r + 1):
        beta = d - (a + r + 2 * ell + alpha)
        if beta < 0 or (a == 0 and beta):
            continue
        negative_binomial = (1 if beta == 0 else
                             (-1) ** beta * sp.binomial(a + beta - 1, beta))
        value += sp.binomial(r, alpha) * 2 ** (r - alpha) * negative_binomial
    return value


def main():
    s, B, lam, j = 2, 11, 2, 1
    D = 2 * s + 1
    honest = tuple((a, r, v) for a in range(D + 1)
                   for r in range(a + 1)
                   for v in range((D - a - r) // 2 + 1))
    types = BOUNDARY.saturated_chart(s, honest)

    source = [(2, 0, 0), (2, 2, 0), (1, 0, 1),
              (1, 1, 1), (0, 0, 1), (0, 0, 2)]
    assert all(0 <= lam + a + v < B for a, _r, v in source)
    A = B - 1 - lam
    diagonal = sp.Matrix([
        [coefficient(kind, kind[2], d) for kind in source]
        for d in range(A + 1)
    ])
    x = sp.Matrix([-1, 1, -2, -2, 1, 1])
    assert diagonal * x == sp.zeros(A + 1, 1)

    mu, target_A = lam - j, B - 1 - (lam - j)
    forcing = sp.Matrix([
        sum(x[i] * sp.Rational(
            factorial(kind[2]) * BOUNDARY.stirling2(kind[2] + j, kind[2]),
            factorial(kind[2] + j)) * coefficient(kind, kind[2] + j, d)
            for i, kind in enumerate(source))
        for d in range(target_A + 1)
    ])
    assert list(forcing) == [0, 0, 0, 0, sp.Rational(1, 2), -1, 0, 0, 0, 0]

    target = [kind for kind in types
              if 0 <= mu + kind[0] + kind[2] < B]
    capped = [kind for kind in target if kind[0] + kind[2] <= 3]
    full_matrix = sp.Matrix([
        [coefficient(kind, kind[2], d) for kind in target]
        for d in range(target_A + 1)
    ])
    capped_matrix = sp.Matrix([
        [coefficient(kind, kind[2], d) for kind in capped]
        for d in range(target_A + 1)
    ])
    assert capped_matrix.rank() == 8
    assert capped_matrix.row_join(forcing).rank() == 9
    assert full_matrix.row_join(forcing).rank() == full_matrix.rank()
    print("PASS: s=2 local bounded-displacement cap fails with ranks 8 -> 9")


if __name__ == "__main__":
    main()

