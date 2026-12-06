#!/usr/bin/env python3
"""Symbolic audits for Note 2121's logarithmic G-function packet."""

from __future__ import annotations

import math

import sympy as sp


z, c = sp.symbols("z c")
order = 12
series = sum(
    (-1) ** (m + 1) * c**m * z**m / sp.Integer(m)
    for m in range(1, order + 1)
)
residual = sp.expand((1 + c * z) * sp.diff(series, z) - c)
# Truncation satisfies the differential equation through degree order-1.
assert all(
    sp.expand(residual).coeff(z, degree) == 0
    for degree in range(order)
)

# Independent monodromy translations force a polynomial relation to be
# independent of every logarithm variable.
x1, x2, k = sp.symbols("x1 x2 k")
a00, a10, a01, a20, a11 = sp.symbols("a00 a10 a01 a20 a11")
P = a00 + a10 * x1 + a01 * x2 + a20 * x1**2 + a11 * x1 * x2
translated = sp.Poly(sp.expand(P.subs(x1, x1 + 2 * sp.pi * sp.I * k)), k)
leading_conditions = []
for coefficient in translated.all_coeffs()[:-1]:
    leading_conditions.extend(sp.Poly(coefficient, x1, x2).coeffs())
solution = sp.solve(leading_conditions, [a20, a11, a10], dict=True)
assert solution and all(solution[0][symbol] == 0 for symbol in (a20, a11, a10))

# Tensor packet size and distinct monomials.
for n in range(1, 7):
    for d in range(0, 7):
        count = sum(math.comb(n + degree - 1, degree) for degree in range(d + 1))
        assert count == math.comb(n + d, d)

# At z=1 the endpoint of the standard branch is log(beta).
beta = sp.symbols("beta", nonzero=True)
assert sp.simplify((1 + (beta - 1) * z).subs(z, 1) - beta) == 0

print("PASS: Note 2121 Fuchsian equation, monodromy, and tensor count")
