#!/usr/bin/env python3
"""Symbolic checks for paired normal-residue collision (Note 2070)."""

import sympy as sp


x, y, T, tau = sp.symbols("x y T tau", nonzero=True)
F = x**4 + x**2*y + 3*y**3 + x + 2
k1 = (2, -1)
k2 = (-3, 4)


def D(k, f):
    return sp.expand(k[0]*sp.diff(f, x) + k[1]*sp.diff(f, y))


kappa = x*y + 2*x - y
rho = 7*x**2 - 5*y
identity1 = sp.expand(kappa + tau*D(k1, F) + rho)
identity2 = sp.expand(kappa + tau*D(k2, F) + rho)
assert sp.expand(identity1 - identity2 - tau*D((k1[0]-k2[0], k1[1]-k2[1]), F)) == 0

# Split suspensions have different normal classes unless the desired
# directional derivative has already vanished.
H1 = sp.expand(F.subs({x: x-T*k1[0], y: y-T*k1[1]}, simultaneous=True))
H2 = sp.expand(F.subs({x: x-T*k2[0], y: y-T*k2[1]}, simultaneous=True))
kap1 = sp.expand(sp.diff(H1, T).subs(T, 0))
kap2 = sp.expand(sp.diff(H2, T).subs(T, 0))
assert sp.expand(kap1 + D(k1, F)) == 0
assert sp.expand(kap2 + D(k2, F)) == 0
assert sp.expand(kap1 - kap2 + D((k1[0]-k2[0], k1[1]-k2[1]), F)) == 0

# Equality is invariant under a common unit normalization at the marked
# special fibre.
U = 1 + x + y**2
assert sp.expand(U*(identity1-identity2) - U*tau*D((5, -5), F)) == 0

print("Note 2070 checks passed: paired cancellation, distinct horizontal "
      "difference, and split-family guardrail.")

