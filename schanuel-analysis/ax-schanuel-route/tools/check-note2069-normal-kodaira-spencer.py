#!/usr/bin/env python3
"""Symbolic checks for the normal-class cancellation in Note 2069."""

import sympy as sp


x, y, T = sp.symbols("x y T")
k1, k2 = 2, -3
F = x**3 + x*y + y**2 + 7
H = sp.expand(F.subs({x: x - T*k1, y: y - T*k2}, simultaneous=True))

dT = sp.diff(H, T)
Dk = k1 * sp.diff(H, x) + k2 * sp.diff(H, y)
assert sp.expand(dT + Dk) == 0
assert sp.expand(dT.subs(T, 0) + k1*sp.diff(F, x) + k2*sp.diff(F, y)) == 0

# Multiplying the Cartier equation by a unit changes N(H) only by a unit
# modulo H.  Verify the exact product-rule identity.
g = 1 + T + x*T
Hg = sp.expand(g * H)
Ng = sp.diff(g, T) + k1*sp.diff(g, x) + k2*sp.diff(g, y)
NH = sp.diff(H, T) + k1*sp.diff(H, x) + k2*sp.diff(H, y)
NHg = sp.diff(Hg, T) + k1*sp.diff(Hg, x) + k2*sp.diff(Hg, y)
assert sp.expand(NHg - (g*NH + Ng*H)) == 0
assert NH == 0 and sp.expand(NHg - Ng*H) == 0

# Multi-parameter cancellation.
S = sp.symbols("S")
l1, l2 = -1, 4
H2 = sp.expand(F.subs({x: x-T*k1-S*l1, y: y-T*k2-S*l2}, simultaneous=True))
assert sp.expand(sp.diff(H2, T) + k1*sp.diff(H2, x) + k2*sp.diff(H2, y)) == 0
assert sp.expand(sp.diff(H2, S) + l1*sp.diff(H2, x) + l2*sp.diff(H2, y)) == 0

print("Note 2069 checks passed: one- and multi-parameter normal-class "
      "cancellation and unit-coordinate invariance.")

