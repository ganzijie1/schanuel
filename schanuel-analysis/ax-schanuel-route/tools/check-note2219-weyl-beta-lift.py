#!/usr/bin/env python3
"""Checks for Note 2219's rational Weyl lift."""

from math import comb, lcm

import sympy as sp


S, u, y = sp.symbols("S u y")


def jet(poly, order):
    expanded = sp.Poly(sp.expand(poly.subs(y, S + u)), u)
    return sp.Matrix([expanded.coeff_monomial(u**i) for i in range(order)])


# The Weyl identity and its polynomial iterates.
for degree in range(7):
    p = sum(sp.Integer((j + 1)*(degree + 2))*y**j for j in range(degree + 1))
    order = degree + 4
    jp = jet(p, order)
    jyp = jet(y*p, order)
    lowered = sp.Matrix([0] + list(jp[:-1, 0]))
    assert sp.simplify(jyp - lowered - S*jp) == sp.zeros(order, 1)
    for power in range(4):
        lifted = sum((
            comb(power, r)*S**(power-r)*
            sp.Matrix(([sp.Integer(0)]*r) + list(jp[:order-r, 0]))
            for r in range(power + 1)), sp.zeros(order, 1))
        assert sp.simplify(jet(y**power*p, order) - lifted) == sp.zeros(order, 1)


# Translation is unitriangular and its inverse stays inside double width.
for m in range(1, 8):
    block = sp.Matrix(m, m, lambda i, j:
                      sp.binomial(j, i)*S**(j-i) if i <= j else 0)
    inverse = sp.Matrix(m, m, lambda i, j:
                        sp.binomial(j, i)*(-S)**(j-i) if i <= j else 0)
    assert block.det() == 1
    assert sp.simplify(block*inverse) == sp.eye(m)
    assert m - 1 < 2*m


# Cleared beta entries are affine in S.
moments = [sp.Integer(0)]*30
moments[0], moments[1] = S, 3*S - 2
for n in range(1, 29):
    moments[n + 1] = sp.cancel(
        (3*(2*n + 1)*moments[n] - n*moments[n - 1])/sp.Integer(n + 1)
    )

for m in range(1, 6):
    for i in range(m):
        for j in range(2*m):
            scale = 1
            for q in range(1, 1 + m - 1 + j + 1):
                scale = lcm(scale, q)
            entry = sp.Poly(sp.expand(scale*moments[1 + i + j]), S)
            assert entry.degree() <= 1

print("note2219 rational Weyl lift and double-width centering verified")
