#!/usr/bin/env python3
"""Algebraic checks for Note 2140's finite-shift eigenvalue statement."""

from __future__ import annotations

import sympy as sp


beta, s, h = sp.symbols("beta s h", nonzero=True)
coefficients = sp.symbols("a0:5")
shifts = [-2, -1, 0, 1, 2]

# A formal exponential sequence: shifting h multiplies by beta^(s*j).
eigenvalue = sum(a * beta ** (s * j)
                 for a, j in zip(coefficients, shifts))
for a, j in zip(coefficients, shifts):
    shifted_ratio = sp.simplify(beta ** (s * (h + j)) / beta ** (s * h))
    assert shifted_ratio == beta ** (s * j)
assert eigenvalue.has(*coefficients)

# The truncated logarithm of the backward shift converges formally to the
# derivative eigenvalue, but no finite stage equals the formal logarithm.
x = sp.symbols("x")
for R in range(1, 8):
    truncation = sum(x**k / sp.Integer(k) for k in range(1, R + 1))
    remainder_series = sp.series(-sp.log(1 - x) - truncation, x, 0, R + 3)
    assert remainder_series.removeO().coeff(x, R + 1) == sp.Rational(1, R + 1)

print("PASS: Note 2140 finite shifts and nonzero logarithmic remainder")
