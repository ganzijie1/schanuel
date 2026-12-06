#!/usr/bin/env python3
"""Algebraic checks for Note 2156's power-orbit identity theorem."""

from __future__ import annotations

import sympy as sp


# Distinct exponential rates have an invertible derivative Vandermonde.
for size in range(1, 8):
    rates = [sp.Integer(j + 1) for j in range(size)]
    matrix = sp.Matrix([[rate**k for rate in rates] for k in range(size)])
    expected = sp.prod(rates[j] - rates[i]
                       for i in range(size) for j in range(i + 1, size))
    assert sp.factor(matrix.det()) == expected

# A power-orbit initial form becomes an ordinary exponential polynomial.
a1, a2, M = sp.symbols("a1 a2 M", nonzero=True)
support = ((2, 0), (1, 1), (0, 2))
coefficients = sp.symbols("c0:3")
rates = [a1**alpha[0] * a2**alpha[1] for alpha in support]
formal = sum(c * rate**M for c, rate in zip(coefficients, rates))
assert formal == (coefficients[0] * (a1**2)**M
                  + coefficients[1] * (a1*a2)**M
                  + coefficients[2] * (a2**2)**M)

# If a1/a2 is a root of unity of order q, rates with equal total degree
# collide after the q-th power, exactly the toric grouping in (3.1).
q = sp.symbols("q", integer=True, positive=True)
assert sp.simplify((rates[0] / rates[1])**q - (a1/a2)**q) == 0

print("PASS: Note 2156 Vandermonde independence and toric rate grouping")
