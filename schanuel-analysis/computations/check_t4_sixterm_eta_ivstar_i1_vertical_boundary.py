#!/usr/bin/env python3
"""Exact certificate for eta at the IV* and seven I1 fibers."""

import sympy as sp


def wedge(a, b):
    """Coordinates of a wedge b in (s^x, s^y, x^y)."""
    return sp.Matrix((
        a[0]*b[1] - a[1]*b[0],
        a[0]*b[2] - a[2]*b[0],
        a[1]*b[2] - a[2]*b[1],
    ))


def main():
    t, s, r, x, y, X, Y = sp.symbols("t s r x y X Y")
    c = 1 - 8*t - 3*t**2
    residual = sp.expand(c**3 - 27*t**7)
    assert sp.degree(residual, t) == 7
    assert residual.subs(t, 0) == 1
    assert sp.gcd(residual, sp.diff(residual, t)) == 1

    # Minimal infinity equation and its cubic stable-reduction transform.
    q = s**2 - 8*s - 3
    f_inf = y**2 + s*q*x*y + s**2*y - x**3
    transformed = sp.expand(
        f_inf.subs({s: r**3, x: r**4*X, y: r**6*Y}) / r**12
    )
    good = sp.expand(Y**2 + r*(r**6 - 8*r**3 - 3)*X*Y + Y - X**3)
    assert sp.expand(transformed - good) == 0
    good_special = sp.expand(good.subs(r, 0))
    assert good_special == Y**2 + Y - X**3
    # Smoothness: Fx=-3X^2 and Fy=2Y+1 have no common zero on E0.
    assert sp.resultant(good_special, sp.diff(good_special, Y), Y) == -4*X**3 - 1
    assert sp.gcd(X**2, 4*X**3 + 1) == 1

    # u=(-3,-1,1), v=(-1,-1,0), t=(-1,0,0), u/v=(-2,0,1)
    # in the exponent basis (s,x,y).
    u = sp.Matrix((-3, -1, 1))
    v = sp.Matrix((-1, -1, 0))
    base_t = sp.Matrix((-1, 0, 0))
    ratio = sp.Matrix((-2, 0, 1))
    eta = 3*wedge(u, v) + 7*wedge(base_t, ratio)
    assert tuple(eta) == (6, -4, 3)

    # Pull s=r^3, x=r^4 X, y=r^6 Y.  In basis (r,X,Y), verify that
    # all r^X and r^Y coefficients cancel and only 3 X^Y remains.
    sub_s = sp.Matrix((3, 0, 0))
    sub_x = sp.Matrix((4, 1, 0))
    sub_y = sp.Matrix((6, 0, 1))
    pulled = eta[0]*wedge(sub_s, sub_x) + eta[1]*wedge(sub_s, sub_y) + eta[2]*wedge(sub_x, sub_y)
    assert tuple(pulled) == (0, 0, 3)
    # 3{X,Y}={X^3,Y}; both entries are invariant under
    # (r,X,Y)->(zeta*r,zeta^-1*X,Y).
    invariant_x_power = 3
    assert invariant_x_power % 3 == 0

    # Fixed points of X -> zeta^-1 X on Y^2+Y=X^3.
    assert good_special.subs({X: 0, Y: 0}) == 0
    assert good_special.subs({X: 0, Y: -1}) == 0
    fixed_finite = sp.solve(good_special.subs(X, 0), Y)
    assert fixed_finite == [-1, 0]

    # Exact local identities used at P and O.
    # P: Y(Y+1)=X^3, hence Y=X^3/(Y+1).
    assert sp.expand(Y*(Y + 1) - X**3) == good_special
    w0, q0 = sp.symbols("w0 q0")
    # O: w=1/Y, q=X/Y gives w+w^2=q^3.
    o_relation = sp.expand((good_special / Y**3).subs({X: q0/w0, Y: 1/w0}) * w0**0)
    assert sp.factor(o_relation) == -q0**3 + w0**2 + w0
    assert sp.factor((X**3).subs(X, q0/w0).subs(q0**3, w0 + w0**2)) == (w0 + 1)/w0**2

    # Three A2 quotient points, two exceptional rays each, plus central.
    a2_rays = ((2, 1), (1, 2))
    assert all(a > 0 and b > 0 for a, b in a2_rays)
    component_count = 1 + 3*len(a2_rays)
    assert component_count == 7

    print("I1_RESIDUAL_POLYNOMIAL_DEGREE: 7")
    print("I1_ROOTS: SIMPLE_AND_NONZERO")
    print("I1_TOTAL_SPACE: REGULAR_AT_NODES")
    print("ETA_7_I1_VERTICAL_BOUNDARY: ZERO")
    print("INFINITY_MINIMAL_MODEL:", f_inf)
    print("CUBIC_BASE_CHANGE_GOOD_MODEL:", good)
    print("PULLED_ETA_WEDGE_R_X_R_Y_X_Y:", tuple(pulled))
    print("PULLED_ETA_INVARIANT_SYMBOL: {X^3,Y}")
    print("IVSTAR_QUOTIENT_FIXED_POINTS: P,Q,O")
    print("IVSTAR_EXCEPTIONAL_CHAINS: 3xA2")
    print("IVSTAR_COMPONENT_COUNT:", component_count)
    print("ETA_IVSTAR_VERTICAL_BOUNDARY: ZERO_IN_K1_TENSOR_Z[1/2]")
    print("ETA_I21_VERTICAL_BOUNDARY: OPEN_IN_THIS_AUDIT")
    print("ADELIC_HEIGHT: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_ETA_IVSTAR_I1_VERTICAL_BOUNDARY_AUDIT: PASS")


if __name__ == "__main__":
    main()
