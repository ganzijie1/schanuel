#!/usr/bin/env python3
"""Exact symbolic checks for Note 1461's projective direction tower."""

import sympy as sp


x, y, bx, by, t = sp.symbols("x y bx by t")


def directional(poly, order):
    out = poly
    for _ in range(order):
        out = sp.expand(bx * sp.diff(out, x) + by * sp.diff(out, y))
    return sp.expand(out.subs({x: 0, y: 0}))


# Directional evaluation is homogeneous and equals differentiation on a leaf.
test_poly = 3 * x**4 + 5 * x**2 * y + 7 * y**3 + x + 2 * y
for j in range(6):
    value = directional(test_poly, j)
    if value:
        assert sp.Poly(value, bx, by).total_degree() == j
    curve_value = sp.diff(
        test_poly.subs({x: t * bx, y: t * by}), t, j
    ).subs(t, 0)
    assert sp.expand(value - curve_value) == 0

# Nonzero conormal of the point ideal, but empty projective Z_1.
assert directional(x, 1) == bx
assert directional(y, 1) == by
assert sp.solve_poly_system([bx, by], bx, by) == [(0, 0)]

# Fixed ideal (xy,x^3): P^1 -> two axes -> y-axis, then stabilization.
f, g = x * y, x**3
assert directional(f, 1) == 0 and directional(g, 1) == 0
assert directional(f, 2) == 2 * bx * by
assert directional(g, 2) == 0
assert directional(g, 3) == 6 * bx**3
for j in range(4, 8):
    assert directional(f, j) == 0
    assert directional(g, j) == 0
assert directional(g, 3).subs({bx: 1, by: 0}) != 0
assert directional(f, 2).subs({bx: 0, by: 1}) == 0
assert directional(g, 3).subs({bx: 0, by: 1}) == 0
assert f.subs({x: 0, y: t}) == 0 and g.subs({x: 0, y: t}) == 0

# Quadratic polarization recovers the mixed symmetric tensor.
a11, a12, a22 = sp.symbols("a11 a12 a22")
u1, u2, v1, v2 = sp.symbols("u1 u2 v1 v2")


def quadratic(X, Y):
    return a11 * X**2 + 2 * a12 * X * Y + a22 * Y**2


bilinear = a11 * u1 * v1 + a12 * (u1 * v2 + u2 * v1) + a22 * u2 * v2
recovered = sp.expand(
    (quadratic(u1 + v1, u2 + v2) - quadratic(u1, u2) - quadratic(v1, v2)) / 2
)
assert sp.expand(recovered - bilinear) == 0

# An additional all-order Taylor identity.
h = x**3 * y**2
for j in range(7):
    lhs = directional(h, j)
    rhs = sp.diff(h.subs({x: t * bx, y: t * by}), t, j).subs(t, 0)
    assert sp.expand(lhs - rhs) == 0

print("point ideal: nonzero conormal but empty projective Z_1")
print("(xy,x^3): projective chain stabilizes at [0:1]")
print("homogeneity, Taylor identity, and polarization: PASS")
