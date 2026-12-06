#!/usr/bin/env python3
"""Exact algebra checks for Note 1990's Legendre endpoint reduction."""

from math import comb

import sympy as sp


def check_legendre_elimination():
    y, u = sp.symbols("y u")
    for n in range(1, 9):
        p = sum(comb(n, r) ** 2 * y**r for r in range(n + 1))
        rhs = sp.expand((1 - y) ** n * sp.legendre(n, (1 + y) / (1 - y)))
        assert sp.cancel(p - rhs) == 0
        specialized = sp.cancel(p.subs(y, -1 / u))
        legendre_form = sp.cancel(
            (1 + 1 / u) ** n * sp.legendre(n, (u - 1) / (u + 1)))
        assert sp.cancel(specialized - legendre_form) == 0


def check_laplace_constant_term():
    q, z = sp.symbols("q z")
    for n in range(1, 9):
        # Average over phi extracts the constant Laurent coefficient.
        laurent = sp.expand(
            (1 + sp.I * q * z) ** n * (1 + sp.I * q / z) ** n)
        ct = sp.expand(laurent * z**n).coeff(z, n)
        expected = sum(comb(n, r) ** 2 * (-q**2) ** r
                       for r in range(n + 1))
        assert sp.expand(ct - expected) == 0


def check_endpoint_data_and_euler_operator():
    q, phi, n = sp.symbols("q phi n", nonzero=True)
    a = 1 - q**2 + 2 * sp.I * q * sp.cos(phi)
    h2 = sp.diff(sp.log(a), phi, 2)
    assert sp.simplify(h2.subs(phi, 0) + 2 * sp.I * q / (1 + sp.I*q)**2) == 0
    assert sp.simplify(h2.subs(phi, sp.pi) - 2 * sp.I * q / (1 - sp.I*q)**2) == 0

    f = sp.Function("f")
    y = sp.symbols("y")
    # Test y*d/dy = (q/2)*d/dq on monomials y^r at y=-q^2.
    for r in range(8):
        lhs = (y * sp.diff(y**r, y)).subs(y, -q**2)
        rhs = q * sp.diff((-q**2)**r, q) / 2
        assert sp.simplify(lhs - rhs) == 0


if __name__ == "__main__":
    check_legendre_elimination()
    check_laplace_constant_term()
    check_endpoint_data_and_euler_operator()
    print("Note 1990 Legendre endpoint audit: PASS")
