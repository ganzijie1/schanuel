#!/usr/bin/env python3
"""Exact exponent ledger for Note 2138's rational-center obstruction."""

from __future__ import annotations

from fractions import Fraction

import sympy as sp


x, y = sp.symbols("x y")
P = 3 * x**3 + 2 * x**2 * y - 5 * x * y + 7 * y**2 + x - 4
d = sp.Poly(P, x, y).total_degree()
assert d == 3

for q in range(2, 9):
    p = q - 1
    for Q in range(2, 9):
        for a, b in [(1, 2), (3, -1), (Q + 1, 2 * Q - 1)]:
            rho = {x: sp.Rational(a, Q), y: sp.Rational(b, Q)}
            value = sp.factor(sp.diff(P, x).subs(rho)
                              + sp.Rational(p, q) * sp.diff(P, y).subs(rho))
            cleared = sp.factor(q * Q ** (d - 1) * value)
            assert cleared.is_Integer
            if value != 0:
                assert abs(Fraction(value)) >= Fraction(1, q * Q ** (d - 1))

# The exponent requirements Q > q^(4/3) and Q^(d-1) < q are incompatible
# for every d >= 2 and q > 1.
for d in range(2, 8):
    for q in range(2, 100):
        lower = q ** (4 / 3)
        upper = q ** (1 / (d - 1))
        assert lower > upper

print("PASS: Note 2138 rational-center denominator obstruction")
