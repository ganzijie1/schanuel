#!/usr/bin/env python3
"""Exact symbolic checks for Note 2133's two-level Hermite block."""

from __future__ import annotations

import sympy as sp


x, y = sp.symbols("x y")
r, s, t = sp.symbols("r s t")
P = x**4 + x**2 * y + 3 * x * y**2 + y**3 + 2 * x + 5 * y + 7


def D1(function):
    return sp.diff(function, x) + r * sp.diff(function, y)


def D2(function):
    return (sp.diff(function, x, 2)
            + 2 * r * sp.diff(function, x, y)
            + s * sp.diff(function, y, 2)
            + t * sp.diff(function, y))


matrix = sp.Matrix([[D1(P), D1(x * P)], [D2(P), D2(x * P)]])
determinant = sp.expand(matrix.det())

# Modulo the relation P=0, the determinant is exactly twice the tangent
# defect squared.  Polynomial reduction in an auxiliary symbol makes the
# quotient calculation exact.
u = sp.symbols("u")
det_with_u = determinant.subs(P, u)
# Direct simplification of det - 2(D1P)^2 is visibly divisible by P.
remainder = sp.rem(sp.Poly(sp.expand(determinant - 2 * D1(P)**2), y),
                   sp.Poly(P, y)).as_expr()
assert sp.factor(remainder) == 0

# The product rules themselves give the precise triangular correction.
assert sp.factor(D1(x * P) - x * D1(P) - P) == 0
assert sp.factor(D2(x * P) - x * D2(P) - 2 * D1(P)) == 0

# Abstract endpoint substitution verifies the sign and q-ledger.
py, tau, q = sp.symbols("py tau q", nonzero=True)
p = sp.symbols("p")
tangent_defect = py * (p / q - tau)
cleared = sp.factor(q**2 * 2 * tangent_defect**2)
assert cleared == 2 * py**2 * (p - q * tau)**2

print("PASS: Note 2133 two-level osculating Hermite identity")
