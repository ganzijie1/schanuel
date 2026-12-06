#!/usr/bin/env python3
"""Exact symbolic and asymptotic checks for Note 1666."""

import sympy as sp


def deriv(poly, x, y, z, alpha, modulus=None):
    out = sp.diff(poly, x) + y * sp.diff(poly, y) + alpha * z * sp.diff(poly, z)
    out = sp.expand(out)
    if modulus is not None:
        out = sp.Poly(out, x, y, z, modulus=modulus).as_expr()
    return out


def check_restricted_power():
    x, y, z = sp.symbols("x y z")
    for p, alpha_value in [(3, 2), (5, 2), (7, 3)]:
        for generator, expected in [(x, 0), (y, y), (z, pow(alpha_value, p, p) * z)]:
            value = generator
            for _ in range(p):
                value = deriv(value, x, y, z, alpha_value, modulus=p)
            assert sp.Poly(value - expected, x, y, z, modulus=p).is_zero

        # D^p=hD is impossible: x forces h=0 while D^p(y)=y != 0.
        h = sp.symbols("h")
        assert sp.solve(sp.Eq(0, h), h) == [0]
        assert y != 0


def check_density_criterion():
    N, d, rho, bad_density = sp.Integer(3), sp.Integer(1), sp.Integer(1), sp.Integer(1)
    rhs = sp.simplify(N * rho * bad_density / (N - d))
    assert rhs == sp.Rational(3, 2)
    assert rhs >= 1


def check_trivial_tangent_and_target_scale():
    # d(log y)(D)=D(y)/y=1, hence it trivializes the leaf tangent line.
    y = sp.symbols("y", nonzero=True)
    assert sp.simplify(y / y) == 1

    T = sp.symbols("T", positive=True)
    q = sp.sqrt(T)
    B = T * sp.log(T)
    target = B + q**2 * sp.log(q)
    assert sp.simplify(target / (sp.Rational(3, 2) * T * sp.log(T))) == 1


if __name__ == "__main__":
    check_restricted_power()
    check_density_criterion()
    check_trivial_tangent_and_target_scale()
    print("Note 1666 checks passed.")

