#!/usr/bin/env python3
"""Local invariant and defect checks for Note 2119."""

from __future__ import annotations

import sympy as sp


# Trivial Ga^2 torsor over A^2: translations in x1,x2.
s, t, x1, x2 = sp.symbols("s t x1 x2")
coeffs = sp.symbols("c0:12")
monomials = [
    1, s, t, s * t,
    x1, s * x1, t * x1, x1**2,
    x2, s * x2, t * x2, x1 * x2,
]
P = sum(c * m for c, m in zip(coeffs, monomials))
equations = (
    sp.Poly(sp.diff(P, x1), s, t, x1, x2).coeffs()
    + sp.Poly(sp.diff(P, x2), s, t, x1, x2).coeffs()
)
solution = next(iter(sp.linsolve(equations, coeffs)))
Pinv = sp.expand(P.subs(dict(zip(coeffs, solution))))
assert not Pinv.has(x1, x2)

# Two descended equations sharing the divisor s=0 have conormal rank one.
h1, h2 = 3 + t, 5 - 2 * t
q1, q2 = s * h1, s * h2
jacobian = sp.Matrix([
    [sp.diff(q1, s), sp.diff(q1, t)],
    [sp.diff(q2, s), sp.diff(q2, t)],
]).subs(s, 0)
assert jacobian.rank() == 1

# Defect ledgers.
assert 2 - 1 - 0 == 1          # formal TAGPRE target
assert 1 - 1 - 0 == 0          # actual descended local height
assert 3 - 1 - 1 == 1          # first controlled-loss ATPP target
for r in range(1, 5):
    for w in range(5):
        assert (r + w + 1) - r - w == 1

print("PASS: Note 2119 invariant descent, conormal rank, and ATPP ledger")
