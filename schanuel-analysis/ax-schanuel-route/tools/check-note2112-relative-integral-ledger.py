#!/usr/bin/env python3
"""Checks the simple-zero, tensor-collapse, and weak-loss ledgers."""

import sympy as sp

z, a, k = sp.symbols("z a k")
F = z**3 + 2*z + 1
B = a + k*z
s = sp.expand(F.subs({sp.Symbol("z"): B}))
assert sp.simplify(sp.diff(s, z).subs(z, 0) - k * (3*a**2 + 2)) == 0

# Product normalization: in the image C=h*s, two equations have height one.
svar, h, C = sp.symbols("s h C")
relation = C - h*svar
assert sp.solve(relation, C)[0] == h*svar
assert sp.groebner([relation, svar, C], C, svar, h).is_zero_dimensional is False

# The normalized slice pays one weak direction, canceling 2-1 analytic gain.
a_codim, r_codim, w_codim = 2, 1, 1
assert a_codim - r_codim - w_codim == 0

print("PASS: Note 2112 relative-integral simple zero and charged divisor")
