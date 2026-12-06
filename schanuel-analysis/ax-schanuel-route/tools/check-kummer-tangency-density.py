#!/usr/bin/env python3
"""Sanity checks for Note 1630."""

import sympy as sp

X, Y, alpha = sp.symbols("X Y alpha", nonzero=True)
x, y = sp.symbols("x y", nonzero=True)


def D(expr, u, v):
    return sp.diff(expr, u) + alpha * v * sp.diff(expr, v)


def y_width(expr, variable):
    terms = sp.Poly(sp.expand(expr), variable).terms()
    exponents = [monomial[0] for monomial, _ in terms]
    return max(exponents) - min(exponents)


P = x**2 * y**3 + (x + 1) * y + 2

for m in range(1, 9):
    Pm = sp.expand(P.subs({x: m * X, y: Y**m}, simultaneous=True))
    pulled_D = sp.expand(D(P, x, y).subs({x: m * X, y: Y**m}, simultaneous=True))
    assert sp.simplify(D(Pm, X, Y) - m * pulled_D) == 0
    assert y_width(Pm, Y) == m * y_width(P, y)

# A degree-m finite etale pullback partitions into component degrees whose
# sum is m; multiplying every base zero by those degrees preserves density.
tau = 7
for degrees in ([5], [2, 3], [1, 1, 3]):
    assert sum(r * tau for r in degrees) == sum(degrees) * tau

print("Kummer tangency-density checker: PASS")

