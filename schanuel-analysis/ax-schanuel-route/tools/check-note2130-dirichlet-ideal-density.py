#!/usr/bin/env python3
"""Exact checks for Note 2130's block order and density window."""

from __future__ import annotations

import math

import sympy as sp


# Symbolic block examples: u return rows, s quotient columns.  A generic
# determinant must be divisible by eps^(u-s).
eps = sp.symbols("eps")
for u, s in [(3, 1), (4, 2), (5, 2)]:
    size = u
    ideal = size - s
    matrix = sp.zeros(size)
    for i in range(size):
        for j in range(ideal):
            matrix[i, j] = eps * (2 + 3 * i + 5 * j)
        for j in range(ideal, size):
            matrix[i, j] = 1 + 7 * i + 11 * j + i * j
    determinant = sp.expand(matrix.det())
    # Some deterministic examples may vanish to higher order, but never lower.
    polynomial = sp.Poly(determinant, eps)
    if determinant != 0:
        lowest = min(monomial[0] for monomial, coefficient
                     in polynomial.terms() if coefficient != 0)
        assert lowest >= u - s

# A fully generic small block attains the predicted order.
a = sp.symbols("a0:9")
b = sp.symbols("b0:6")
generic = sp.Matrix([
    [eps * a[3 * i + j] if j < 3 else b[2 * i + j - 3]
     for j in range(5)]
    for i in range(3)
] + [
    [1 + i + 2 * j for j in range(5)]
    for i in range(3, 5)
])
generic_det = sp.Poly(sp.expand(generic.det()), eps)
lowest = min(monomial[0] for monomial, coefficient in generic_det.terms()
             if coefficient != 0)
assert lowest == 3 - 2

# For every fixed n,d, a finite D reaches the strict Dirichlet window.
for n in range(1, 6):
    for d in range(1, 6):
        S = math.comb(n + d, n) - 1
        found = None
        for D in range(d, 200000):
            total = math.comb(n + D, n)
            ideal = math.comb(n + D - d, n)
            quotient = total - ideal
            if (S + 1) * quotient < total:
                found = D
                # This is exactly (1+1/S)R_D > N_D.
                assert (S + 1) * ideal > S * total
                break
        assert found is not None

print("PASS: Note 2130 block order and strict density window")
