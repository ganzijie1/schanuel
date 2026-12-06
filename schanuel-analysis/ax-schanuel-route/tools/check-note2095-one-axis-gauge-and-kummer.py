#!/usr/bin/env python3
"""Symbolic checks for the one-axis gauge and Kummer cancellation."""

import sympy as sp

z, w, w0, a, c = sp.symbols("z w w0 a c")
ell = c*z*w
ell_changed = ell + a*z*w
jet = sp.diff(ell.subs(w, w0), z).subs(z, 0)
jet_changed = sp.diff(ell_changed.subs(w, w0), z).subs(z, 0)
assert sp.expand(jet_changed - jet) == a*w0

# Logarithmic differentials are represented by formal one-form
# coefficients in the basis (dT0, dlogf).
dT0, dlogf = sp.symbols("dT0 dlogf")
dlogZ = dT0
dT = dT0 + dlogf
old_residual = sp.expand(dlogZ - dT)
assert old_residual == -dlogf

dlogZprime = dlogZ + dlogf
graph_residual = sp.expand(dlogZprime - dT)
assert graph_residual == 0

print("PASS: one-axis jet is gauge dependent and graph restoration cancels")

