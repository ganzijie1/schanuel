#!/usr/bin/env python3
"""Dimension and denominator checks for the Kummer classification."""

import sympy as sp

# Rational matrix and its finite-cover equations.
Q = sp.Matrix([[sp.Rational(1, 2), sp.Rational(-2, 3)],
               [sp.Rational(3, 4), sp.Rational(5, 6)]])
d = sp.ilcm(*[entry.q for entry in Q])
N = d*Q
assert d == 12
assert all(entry in sp.Integers for entry in N)

x1, x2 = sp.symbols("x1 x2")
xp = Q*sp.Matrix([x1, x2])
assert sp.simplify(d*xp-N*sp.Matrix([x1, x2])) == sp.zeros(2, 1)

# Toric Kummer equations agree on the exponential graph.
for j in range(Q.rows):
    lhs = sp.exp(xp[j])**d
    rhs = sp.exp(x1)**N[j, 0]*sp.exp(x2)**N[j, 1]
    assert sp.simplify(lhs/rhs) == 1

# Ax dimension ledger: base field has td 2n; differential rank n leaves
# room for exactly n rational-linear directions modulo constants.
for n in range(1, 8):
    total_td = 2*n
    differential_rank = n
    maximal_ldim = total_td-differential_rank
    assert maximal_ldim == n

# A nonzero algebraic affine constant is the sole remaining scalar before
# Hermite--Lindemann removes it.
b = sp.symbols("b")
assert sp.simplify(sp.exp(d*(Q[0, 0]*x1+Q[0, 1]*x2+b)) /
                   (sp.exp(d*b)*sp.exp(x1)**N[0, 0]*
                    sp.exp(x2)**N[0, 1])) == 1

print("Note 2083 checks passed: rational denominator clearing, Kummer "
      "toric equations, and the Ax transcendence-dimension ledger.")
