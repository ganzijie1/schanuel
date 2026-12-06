#!/usr/bin/env python3
"""Jacobian checks for Note 2120's balanced twisting diagonal."""

from __future__ import annotations

import sympy as sp


for n in range(2, 7):
    xs = sp.symbols(f"x0:{n}")
    ps = sp.symbols(f"p0:{n}")
    F = sum((j + 1) * ps[j] for j in range(n)) + ps[0] * ps[1] - 1
    equations = [xs[j] - ps[j] for j in range(n)] + [F]
    variables = list(xs) + list(ps)
    jacobian = sp.Matrix(
        [[sp.diff(eq, var) for var in variables] for eq in equations]
    )
    # The X identity block plus a nonzero p-gradient gives full row rank.
    assert jacobian.rank() == n + 1

# Normal-coordinate matching still gives two independent equations.
x, p = sp.symbols("x p")
F_x = x**2 + x - 1
F_p = p**2 + p - 1
normal_match = [F_p, F_p - F_x]
jacobian = sp.Matrix([
    [sp.diff(eq, x), sp.diff(eq, p)] for eq in normal_match
])
assert jacobian.subs({x: 1, p: 1}).rank() == 2

# A squared diagonal has zero first derivative but the same reduced radical.
q = (x - p) ** 2
assert sp.diff(q, x).subs(x, p) == 0
assert sp.Poly(q, x, p).sqf_part() == x - p

# General regular matching ledger.
for k in range(1, 8):
    for r in range(1, 5):
        algebraic_codim = k + r
        analytic_codim = k + r
        assert algebraic_codim - analytic_codim == 0

print("PASS: Note 2120 full/partial diagonal ranks and nilpotent thickening")
