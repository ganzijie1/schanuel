#!/usr/bin/env python3
"""Exact regression for Note 2001's fixed-beta two-phase audit."""

from math import factorial, gcd, lcm
from pathlib import Path
import importlib.util

import mpmath as mp
import sympy as sp


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "catalan", HERE / "explore-cauchy-lift-catalan-rows.py")
cat = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cat)


def endpoint_fast(poly, at):
    """sum_j (-1)^j R^(j)(at), evaluated coefficientwise."""
    ans = 0
    for (k,), coeff in poly.terms():
        if at == 0:
            ans += coeff * (-1) ** k * factorial(k)
        else:
            ans += coeff * sum(
                (-1) ** j * factorial(k) // factorial(k-j)
                for j in range(k+1))
    return int(ans)


def endpoint_matrices_fast(rows, length):
    a = sp.zeros(len(rows), length)
    b = sp.zeros(len(rows), length)
    for r, row in enumerate(rows):
        for m in range(length):
            p = sp.Poly(row.as_expr() * cat.t**m, cat.t, domain=sp.ZZ)
            a[r, m] = endpoint_fast(p, 1)
            b[r, m] = endpoint_fast(p, 0)
    return a, b


def primitive_poly(n):
    b = q = g = h = 1
    length, c_parameter = n + 2, n + 3
    p_rows, d_rows = cat.catalan_rows(n, g, h, c_parameter)
    pa, pb = endpoint_matrices_fast(p_rows, length)
    da, db = endpoint_matrices_fast(d_rows, length)
    v = cat.beta_matrix(n, length, b, q)
    w = cat.beta_matrix(n, length, b + 1, q)
    determinant = sp.cancel(
        ((cat.s*pa-pb)*v - 2*(cat.s*da-db)*w).det(method="domain-ge"))
    polynomial = sp.Poly(determinant, cat.s, domain=sp.QQ)
    denominator = 1
    for coefficient in polynomial.all_coeffs():
        denominator = lcm(denominator, int(coefficient.q))
    coefficients = [int(c*denominator) for c in polynomial.all_coeffs()]
    content = 0
    for coefficient in coefficients:
        content = gcd(content, abs(coefficient))
    return [c // content for c in coefficients]


def phase_checks():
    z, y, w = sp.symbols("z y w")
    for d in range(1, 8):
        rho = sp.sqrt(z*z-1)
        alpha = z+rho
        rhs = ((1+w/rho)*alpha**d +
               (1-w/rho)*alpha**(-d))/2
        # Reduce through alpha + alpha^-1 = 2z by numerical algebraic checks.
        for value in (sp.Rational(3, 2), sp.Rational(5, 2)):
            residual = rhs.subs(z, value) - (
                sp.chebyshevt(d, value) +
                w*sp.chebyshevu(d-1, value))
            assert sp.simplify(residual) == 0
        assert sp.chebyshevt(d, 0) == sp.cos(sp.pi*d/2)
        assert sp.chebyshevu(d-1, 0) == sp.sin(sp.pi*d/2)


def energy_checks():
    expected = {
        3: mp.mpf("4.267582084682915"),
        4: mp.mpf("3.610342418186053"),
        5: mp.mpf("3.324670529052728"),
        6: mp.mpf("3.158021614907542"),
        7: mp.mpf("2.911762040362713"),
        8: mp.mpf("2.688001376394269"),
    }
    mp.mp.dps = 70
    previous = None
    for n, target in expected.items():
        coefficients = primitive_poly(n)
        assert len(coefficients) == n+1
        energy = mp.log(abs(mp.polyval(coefficients, mp.e+mp.pi))) / (n*n)
        assert abs(energy-target) < mp.mpf("2e-14")
        assert energy > 0
        if previous is not None:
            assert energy < previous
        previous = energy


def main():
    phase_checks()
    energy_checks()
    print("Note 2001 fixed-beta phase audit: PASS")


if __name__ == "__main__":
    main()
