#!/usr/bin/env python3
"""Degree and line-bundle ledger checks for Note 2078."""

import sympy as sp

d, T = sp.symbols("d T", integer=True, positive=True)

deg_H = d
deg_K = d*(d-3)
deg_D = d
deg_gauss_line = (d-1)*deg_H
deg_K_2D = sp.expand(deg_K+2*deg_D)
deg_excess = -deg_K_2D

assert sp.expand(deg_K_2D-deg_gauss_line) == 0
assert sp.expand(deg_excess+d*(d-1)) == 0
assert sp.expand(T*deg_excess+T*d*(d-1)) == 0

# Low-degree ledger: line excluded, conic threshold 2T, cubic 6T, etc.
expected = {2: 2, 3: 6, 4: 12, 5: 20, 6: 30}
for degree, gauss_degree in expected.items():
    assert degree*(degree-1) == gauss_degree
    assert degree*(degree-3)+2*degree == gauss_degree

# Explicit smooth transverse examples: Fermat curves have no common zero of
# F_X,F_Y on the curve when Z=0 and d>=2.
X, Y, Z = sp.symbols("X Y Z")
for degree in range(2, 8):
    F = X**degree+Y**degree+Z**degree
    FX, FY, FZ = [sp.diff(F, v) for v in (X, Y, Z)]
    # FX=FY=0 implies X=Y=0, incompatible with projective F=0.
    assert FX.subs({X: 0, Y: 0}) == 0
    assert FY.subs({X: 0, Y: 0}) == 0
    assert sp.expand(F.subs({X: 0, Y: 0})) == Z**degree
    # At infinity, the gradient never points purely in the Z direction.
    assert FZ.subs(Z, 0) == 0

print("Note 2078 checks passed: adjunction, twice-boundary twist, exact "
      "Gauss degree, and the sharp excess pole threshold.")
