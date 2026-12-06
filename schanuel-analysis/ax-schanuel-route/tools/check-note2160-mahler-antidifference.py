#!/usr/bin/env python3
"""Finite Mahler algebra checks for Note 2160."""

from __future__ import annotations

import sympy as sp

z = sp.symbols("z")

for k in range(9):
    lhs = sp.expand_func(sp.binomial(z + 1, k + 1) - sp.binomial(z, k + 1))
    rhs = sp.expand_func(sp.binomial(z, k))
    assert sp.simplify(lhs - rhs) == 0

coefficients = [sp.Integer(2*k + 1) for k in range(8)]
g = sum(a * sp.binomial(z, k) for k, a in enumerate(coefficients))
F = sum(a * sp.binomial(z, k + 1) for k, a in enumerate(coefficients))
assert sp.simplify(sp.expand_func(F.subs(z, z + 1) - F - g)) == 0
for n in range(12):
    assert sp.simplify(F.subs(z, n)
                       - sum(g.subs(z, j) for j in range(n))) == 0

for r in (1, 3, 5, 7):
    y = r*r
    for n in range(1, 20):
        finite_sum = sum(sp.Rational(y**k, 2*k + 1) for k in range(n))
        half_log_sum = sum(sp.Rational(r**(2*k + 1), 2*k + 1)
                           for k in range(n))
        assert half_log_sum == r * finite_sum

print("PASS: Note 2160 Mahler antidifference and half-log interpolation")

