#!/usr/bin/env python3
"""Audit the positive first-lift band and its first honest-source overlap."""

from __future__ import annotations

import argparse
import itertools

import sympy as sp


def audit(size: int, maximum_d: int) -> None:
    t, w, z = sp.symbols("t w z")

    # The simultaneous first-lift symbol.
    z_tw = w / (1 + t*w)
    h = (sp.exp(t*w**2) - 1) / t - z_tw**2
    first = sp.expand(sp.limit(h / t, t, 0))
    assert first == 2*w**3 + w**4 / 2

    # Finite bidiagonal path matrix.  Audit every square minor.
    band = sp.zeros(size + 1, size)
    for col in range(size):
        band[col, col] = 2
        band[col + 1, col] = sp.Rational(1, 2)
    for order in range(1, size + 1):
        for rows in itertools.combinations(range(size + 1), order):
            for cols in itertools.combinations(range(size), order):
                minor = band.extract(rows, cols).det()
                assert minor >= 0
    assert band[:size, :].det() == 2**size

    # Exact first 3 x 3 overlap, uniform in d.
    for d in range(2, maximum_d + 1):
        overlap = sp.Matrix([
            [1, 1, 0],
            [-d, -(d - 2), 1],
            [0, sp.Rational(1, 2), 0],
        ])
        assert overlap.det() == -sp.Rational(1, 2)

    # All-order z expansion begins with the claimed two polynomials.
    phi = (
        sp.exp(t*z**2 / (1 - t*z)**2) - 1
    ) / t
    phi_series = sp.series(phi, t, 0, 2).removeO().expand()
    assert phi_series.coeff(t, 0) == z**2
    assert phi_series.coeff(t, 1) == 2*z**3 + z**4 / 2


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--size", type=int, default=8)
    parser.add_argument("--maximum-d", type=int, default=20)
    args = parser.parse_args()
    audit(args.size, args.maximum_d)
    print("PASS: positive first-lift band; first full-source overlap det = -1/2")
