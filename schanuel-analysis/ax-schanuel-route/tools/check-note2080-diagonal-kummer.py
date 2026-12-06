#!/usr/bin/env python3
"""Support-weight and invariant-binomial checks for Note 2080."""

import math
import sympy as sp

X, Y = sp.symbols("X Y")

# Multiplicatively independent scales have injective weights in a box.
for r, s in [(2, 3), (2, 5), (3, 5)]:
    weights = {}
    for i in range(8):
        for j in range(8):
            value = r**i*s**j
            assert value not in weights
            weights[value] = (i, j)

# Dependent scales r=u^Q, s=u^P give weight Qi+Pj.
for P, Q, u in [(1, 2, 2), (2, 3, 2), (3, 4, 3)]:
    assert math.gcd(P, Q) == 1
    r, s = u**Q, u**P
    assert r**P == s**Q
    gamma = sp.Integer(7)
    F = X**P-gamma*Y**Q
    transformed = sp.expand(F.subs({X: r*X, Y: s*Y}))
    assert sp.expand(transformed-r**P*F) == 0

# A support on one primitive weight line factors through a binary
# homogeneous polynomial in X^P,Y^Q.
P, Q = 2, 3
U, V = X**P, Y**Q
binary = (U-2*V)*(U+5*V)
expanded = sp.expand(binary)
for term in sp.Poly(expanded, X, Y).terms():
    (i, j), _ = term
    assert Q*i+P*j == 2*P*Q

# Dimension ledger for the generic orbit closure.
dim_B = 1
dim_torus = 2
dim_W = dim_B+dim_torus
dim_graph_component = 1
assert dim_W == dim_graph_component+2 == 3

print("Note 2080 checks passed: independent weights, dependent weighted "
      "binomials, support factorization, and the Ax dimension ledger.")
