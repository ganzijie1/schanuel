#!/usr/bin/env python3
"""Symbolic checks for Note 2139's Weyl nonlinear translation identity."""

from __future__ import annotations

import sympy as sp


h1, h2, s = sp.symbols("h1 h2 s")
L1, L2 = sp.symbols("L1 L2")
v1, v2 = sp.symbols("v1 v2")
x, y = sp.symbols("x y")

P = 3 + 2 * x - 5 * y + 7 * x**2 + 4 * x * y + y**3
d = sp.Poly(P, x, y).total_degree()
phi = sp.exp(s * (h1 * L1 + h2 * L2))


def weyl_apply(polynomial, function):
    poly = sp.Poly(polynomial, x, y)
    answer = 0
    for (a, b), coefficient in poly.terms():
        answer += (coefficient * s ** (d - a - b)
                   * sp.diff(function, h1, a, h2, b))
    return sp.expand(answer)


expected = sp.expand(s**d * P.subs({x: L1, y: L2}) * phi)
assert sp.simplify(weyl_apply(P, phi) - expected) == 0

M = v1 * h1 + v2 * h2
commutator1 = sp.expand(weyl_apply(P, M * phi) - M * weyl_apply(P, phi))
directional1 = sp.diff(P, x) * v1 + sp.diff(P, y) * v2
expected1 = sp.expand(s ** (d - 1)
                      * directional1.subs({x: L1, y: L2}) * phi)
assert sp.simplify(commutator1 - expected1) == 0

# A second commutator is the second directional derivative.
commutator2 = sp.expand(
    weyl_apply(P, M**2 * phi)
    - 2 * M * weyl_apply(P, M * phi)
    + M**2 * weyl_apply(P, phi)
)
directional2 = (v1 * sp.diff(directional1, x)
                + v2 * sp.diff(directional1, y))
expected2 = sp.expand(s ** (d - 2)
                      * directional2.subs({x: L1, y: L2}) * phi)
assert sp.simplify(commutator2 - expected2) == 0

print("PASS: Note 2139 mixed polynomial-exponential Weyl identity")
