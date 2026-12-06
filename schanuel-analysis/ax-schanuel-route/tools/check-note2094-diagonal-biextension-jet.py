#!/usr/bin/env python3
"""Formal local checks for Note 2094's diagonal biextension jet."""

import sympy as sp

t = sp.symbols("t")
z1, z2, w1, w2 = sp.symbols("z1 z2 w1 w2")
coeffs = sp.symbols("a11 a12 a21 a22")
ell = (coeffs[0] * z1 * w1 + coeffs[1] * z1 * w2
       + coeffs[2] * z2 * w1 + coeffs[3] * z2 * w2)
az1, az2, aw1, aw2 = sp.symbols("az1 az2 aw1 aw2")
arc = sp.expand(ell.subs({z1: az1*t, z2: az2*t,
                          w1: aw1*t, w2: aw2*t}))
assert sp.expand(arc.subs(t, 0)) == 0
assert sp.expand(sp.diff(arc, t).subs(t, 0)) == 0

b = sp.symbols("b")
changed = ell + b * (z1 + z2) * (w1 - w2)
changed_arc = sp.expand(changed.subs({z1: az1*t, z2: az2*t,
                                     w1: aw1*t, w2: aw2*t}))
assert sp.expand(sp.diff(changed_arc, t).subs(t, 0)) == 0

q = sp.symbols("q")
quotient_arc = sp.expand(q * changed_arc)
assert sp.expand(sp.diff(quotient_arc, t).subs(t, 0)) == 0

c = sp.symbols("c", nonzero=True)
real_period = c * t
assert sp.diff(real_period, t).subs(t, 0) == c
assert sp.diff(quotient_arc, t).subs(t, 0) == 0

print("PASS: real linear period is distinct from holomorphic bilinear jet")
