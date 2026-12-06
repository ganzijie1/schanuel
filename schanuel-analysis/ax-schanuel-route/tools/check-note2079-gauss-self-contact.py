#!/usr/bin/env python3
"""Exact parallel-tangent contact and ramification checks for Note 2079."""

import sympy as sp

x, y, t = sp.symbols("x y t")

# Unit circle/conic: P=(1,0), Q=(-1,0) have parallel tangent lines.
F = x**2+y**2-1
P = {x: 1, y: 0}
Q = {x: -1, y: 0}
delta_x = Q[x]-P[x]
delta_y = Q[y]-P[y]
H = sp.expand(F.subs({x: x+delta_x, y: y+delta_y}, simultaneous=True))

gradF_P = sp.Matrix([sp.diff(F, v).subs(P) for v in (x, y)])
gradH_P = sp.Matrix([sp.diff(H, v).subs(P) for v in (x, y)])
assert gradH_P == -gradF_P

# u=-1, so G=H+F has zero value and zero gradient at P.
G = sp.expand(H+F)
assert G.subs(P) == 0
assert all(sp.diff(G, v).subs(P) == 0 for v in (x, y))

# Rational parametrization of the conic through P; restriction has exact
# order two, not three.
x_t = (1-t**2)/(1+t**2)
y_t = 2*t/(1+t**2)
G_on_C = sp.factor(G.subs({x: x_t, y: y_t}))
series = sp.series(G_on_C, t, 0, 4).removeO()
assert sp.expand(series).coeff(t, 0) == 0
assert sp.expand(series).coeff(t, 1) == 0
assert sp.expand(series).coeff(t, 2) != 0

# Riemann--Hurwitz and boundary equality for smooth plane degree d.
d = sp.symbols("d", integer=True, positive=True)
m = d*(d-1)
deg_K = d*(d-3)
deg_R = sp.expand(deg_K+2*m)
assert sp.expand(deg_R-(3*d**2-5*d)) == 0
assert sp.expand(deg_R+2*d-3*m) == 0

print("Note 2079 checks passed: parallel tangent translation, exact double "
      "contact on a conic, and the ramification-boundary identity.")
