#!/usr/bin/env python3
"""Audit logarithmic residue and graph-cancellation formulas."""

import sympy as sp


q = sp.symbols("q", positive=True)
m, R = sp.symbols("m R")
h = q + q**2
u = 1 + q + 3 * q**2

# Coefficient of dq/q in dlog(q^m u) - d(R log q + h).
theta_times_q = sp.simplify(
    q * (sp.diff(sp.log(q**m * u), q)
         - sp.diff(R * sp.log(q) + h, q))
)
assert sp.simplify(sp.limit(theta_times_q, q, 0) - (m - R)) == 0

# If graph preservation sets m=R and u=exp(h), the residual vanishes.
theta_graph = sp.simplify(
    sp.diff(sp.log(q**R * sp.exp(h)), q)
    - sp.diff(R * sp.log(q) + h, q)
)
assert theta_graph == 0

# A two-level residue matrix can have a quotient direction surviving the
# old diagonal Tate line.
M = sp.Matrix([[1, 0], [0, 1]])
Rmat = sp.Matrix([[1, 0], [1, 0]])
residual = M - Rmat
old = sp.Matrix([[1, 0]])
stacked = old.col_join(residual)
assert residual.rank() == 1
assert stacked.rank() == 2

# If open graph preservation holds in both levels, every residue vanishes.
assert (M - M).rank() == 0

print("PASS: Note 2101 boundary logarithmic residue audit")
print("  residue(dlog Z-dT) is valuation minus period residue")
print("  open graph preservation cancels the complete logarithmic residual")
print("  boundary-only matching may retain a quotient residue, outside ordinary AS")
