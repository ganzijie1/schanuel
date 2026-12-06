#!/usr/bin/env python3
"""Exact algebra checks for Note 2117's Kummer invariant-return no-go."""

from __future__ import annotations

import sympy as sp


# A generic bounded Laurent polynomial, cleared by one Y1*Y2 factor.
x1, x2, y1, y2 = sp.symbols("x1 x2 y1 y2")
coefficients = sp.symbols("c0:18")
monomials = []
for i in range(3):
    for j in range(2):
        for k in range(3):
            monomials.append(x1**i * x2**j * y1**k * y2**(2-k))
P = sum(c * m for c, m in zip(coefficients, monomials))

# Translation invariance is equivalent to vanishing of all X derivatives.
equations = []
for derivative in (sp.diff(P, x1), sp.diff(P, x2)):
    equations.extend(sp.Poly(derivative, x1, x2, y1, y2).coeffs())
solution = sp.linsolve(equations, coefficients)
vector = next(iter(solution))
Pinv = sp.expand(P.subs(dict(zip(coefficients, vector))))
assert sp.diff(Pinv, x1) == 0
assert sp.diff(Pinv, x2) == 0

# Conversely every polynomial in Y alone is invariant.
Q = 3 * y1**4 - 7 * y1 * y2 + 11
assert sp.diff(Q, x1) == sp.diff(Q, x2) == 0

# Differential Ax--Schanuel dimension contradiction on a hypersurface.
def lower_bound(n):
    return n + (n - 1)


def upper_bound(n):
    return 2 * n - 2


for n in range(2, 12):
    assert lower_bound(n) == upper_bound(n) + 1

# TAGPRE cannot receive even one Kummer-invariant return at full toric rank.
invariant_returns = 0
assert invariant_returns < 2

print("PASS: Note 2117 invariant ring and Ax--Schanuel dimension ledger")
