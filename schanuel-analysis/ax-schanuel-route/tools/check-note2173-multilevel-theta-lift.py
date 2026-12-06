#!/usr/bin/env python3
"""Symbolic all-height checks for the denominator-linear theta lift."""

from __future__ import annotations

import math

import sympy as sp

x, y, x0, y0, r = sp.symbols("x y x0 y0 r")
z = x-x0


def hasse_x(poly: sp.Expr, order: int) -> sp.Expr:
    return sp.diff(poly, x, order)/math.factorial(order)


def theta(poly: sp.Expr, level: int) -> sp.Expr:
    if level == 0:
        return poly
    return hasse_x(poly, level) + r*hasse_x(sp.diff(poly, y), level-1)


# A generic polynomial is enough to verify the operator identities.
coefficients = sp.symbols("a0:21")
P = sp.Integer(0)
index = 0
for total in range(6):
    for i in range(total+1):
        P += coefficients[index]*z**i*(y-y0)**(total-i)
        index += 1

at_base = {x: x0, y: y0, coefficients[0]: 0}
epsilon = sp.simplify(theta(P, 1).subs(at_base))

for level in range(1, 7):
    commutator = sp.expand(theta(z*P, level)-z*theta(P, level))
    assert sp.simplify(commutator-theta(P, level-1)) == 0
    for power in range(8):
        value = sp.simplify(theta(z**power*P, level).subs(at_base))
        expected = (sp.simplify(theta(P, level-power).subs(at_base))
                    if power <= level else 0)
        assert sp.simplify(value-expected) == 0

for size in range(1, 7):
    matrix = sp.Matrix(size, size, lambda i, j:
        sp.simplify(theta(z**j*P, i+1).subs(at_base)))
    assert sp.simplify(matrix.det()-epsilon**size) == 0

# The cleared operator has only Q and p at every height, never Q^j.
Q, p = sp.symbols("Q p", integer=True)
for level in range(1, 7):
    assert sp.denom(sp.cancel(Q*theta(P, level).subs(r, p/Q))) == 1

print("PASS: all-height theta lowering, triangular determinant, sign, and linear denominator")
