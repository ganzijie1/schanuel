#!/usr/bin/env python3
"""Exact endpoint-division checks for Note 2124."""

from __future__ import annotations

import math

import sympy as sp


z = sp.symbols("z")
# A generic finite jet is enough to verify the triangular division formula.
coeffs = sp.symbols("a0:9")
Q = sum(coeffs[j] * z**j / math.factorial(j) for j in range(len(coeffs)))
R = -Q / (1 - z)
for k in range(8):
    direct = sp.diff(R, z, k).subs(z, 0)
    triangular = -math.factorial(k) * sum(
        coeffs[j] / math.factorial(j) for j in range(k + 1)
    )
    assert sp.simplify(direct - triangular) == 0

# If q^j Q^(j)(0) are integral, q^k R^(k)(0) is an integer combination.
q = 6
integral_jets = [sp.Integer(2 * j + 1) for j in range(9)]
Q_rational_jets = [integral_jets[j] / q**j for j in range(9)]
for k in range(8):
    cleared = -sum(
        math.factorial(k) // math.factorial(j)
        * q ** (k - j)
        * integral_jets[j]
        for j in range(k + 1)
    )
    direct_cleared = q**k * (
        -math.factorial(k)
        * sum(Q_rational_jets[j] / math.factorial(j) for j in range(k + 1))
    )
    assert direct_cleared == cleared
    assert sp.sympify(cleared).is_Integer

# Multiplicity growth of powers is linear versus degree^n capacity.
for n in range(2, 6):
    d = 3
    previous_ratio = None
    for m in range(1, 20):
        capacity = (m * d) ** n
        assert m <= capacity
        ratio = sp.Rational(m, capacity)
        if previous_ratio is not None:
            assert ratio <= previous_ratio
        previous_ratio = ratio

print("PASS: Note 2124 endpoint division, integrality, and capacity ledger")
