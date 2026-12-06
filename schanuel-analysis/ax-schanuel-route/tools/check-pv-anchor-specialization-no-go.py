#!/usr/bin/env python3
"""Exact audits for Note 1590's differential-anchor obstruction."""

import sympy as sp


def check_generic_point_residual():
    a, b = sp.symbols("a b", nonzero=True)
    # Coefficients of db-b da on the coordinate derivations d/da,d/db.
    residual = (sp.diff(b, a) - b * sp.diff(a, a),
                sp.diff(b, b) - b * sp.diff(a, b))
    assert residual == (-b, 1)
    print("PASS: an anchored value at one generic point does not kill db-b da")


def check_ratio_jet_at_anchor():
    x, y, E = sp.symbols("x y E", nonzero=True)
    # a=alpha+x, b=E+y, E=exp(alpha).  The horizontal ratio is
    # b exp(-a)=(1+y/E)exp(-x), whose value is 1 but whose first jet is not.
    ratio = (1 + y / E) * sp.exp(-x)
    assert ratio.subs({x: 0, y: 0}) == 1
    assert sp.diff(ratio, x).subs({x: 0, y: 0}) == -1
    assert sp.diff(ratio, y).subs({x: 0, y: 0}) == 1 / E
    print("PASS: value-one anchor has a nonhorizontal first jet")


def check_pole_order_obstruction():
    t = sp.symbols("t")
    for r in range(1, 9):
        a = t ** (-r)
        da = sp.diff(a, t)
        assert da == -r * t ** (-r - 1)
        assert -r - 1 <= -2

    # A local rational unit is t^m u(t), u(0) nonzero.  This sample with a
    # symbolic regular unit exhibits the universal principal part m/t.
    m = sp.symbols("m", integer=True)
    c = sp.symbols("c", nonzero=True)
    u = c * (1 + t + t**2)
    dlog = m / t + sp.diff(u, t) / u
    assert sp.limit(t * dlog, t, 0) == m
    assert sp.limit(t**2 * dlog, t, 0) == 0
    print("PASS: dlog(f) has at most a simple divisorial pole, unlike d(nonconstant a)")


if __name__ == "__main__":
    check_generic_point_residual()
    check_ratio_jet_at_anchor()
    check_pole_order_obstruction()
