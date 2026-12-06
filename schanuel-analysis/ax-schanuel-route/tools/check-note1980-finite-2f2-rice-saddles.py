#!/usr/bin/env python3
"""Audits the exact 2F2 reduction and the two local Rice saddles."""

from math import comb, prod, sqrt

import mpmath as mp
import sympy as sp


def check_finite_2f2_and_euler_correction():
    z = sp.symbols("z")
    for N in range(1, 6):
        n, L, b = 4 * N, 62 * N + 1, 114 * N
        polynomial = sum(sp.Rational(comb(n, r) ** 2,
                                     prod(L + q for q in range(r))) * z**r
                         for r in range(n + 1))
        theta_polynomial = sp.expand(z * sp.diff(polynomial, z))
        corrected = sp.expand(polynomial + theta_polynomial / b)
        for r in range(n + 1):
            expected = (sp.Rational(comb(n, r) ** 2,
                                    prod(L + q for q in range(r)))
                        * (1 + sp.Rational(r, b)))
            assert corrected.coeff(z, r) == expected


def check_rice_residues():
    for N in range(1, 8):
        n, L, b = 4 * N, 62 * N + 1, 114 * N
        for r in range(n + 1):
            gamma_ratio = (sp.factorial(n) ** 2 * sp.factorial(L - 1)
                           / (sp.factorial(r) ** 2
                              * sp.factorial(n - r) ** 2
                              * sp.factorial(L + r - 1)))
            expected = sp.Rational(comb(n, r) ** 2,
                                   prod(L + q for q in range(r)))
            assert sp.factor(gamma_ratio - expected) == 0
            # pi/sin(pi*s) has residue (-1)^r at s=r.
            assert (-1) ** r * gamma_ratio * (1 + sp.Rational(r, b)) == (
                (-1) ** r * expected * (1 + sp.Rational(r, b)))


def check_saddle_scaling_numerically():
    mp.mp.dps = 40
    a = mp.mpf(8) / 31
    shift_limit = a * a - mp.mpf(1) / 2
    for N in (50, 100, 200, 500, 1000):
        n, L = 4 * N, 62 * N + 1
        t = mp.mpf(n) ** 2 / L

        def saddle_equation(s):
            return (-2 * mp.digamma(s + 1)
                    + 2 * mp.digamma(n - s + 1)
                    - mp.digamma(L + s) + 1j * mp.pi)

        saddle = mp.findroot(saddle_equation, 1j * mp.sqrt(t))
        hessian = (-2 * mp.polygamma(1, saddle + 1)
                   - 2 * mp.polygamma(1, n - saddle + 1)
                   - mp.polygamma(1, L + saddle))
        assert abs(mp.re(saddle) - shift_limit) < mp.mpf("0.01")
        assert abs(mp.im(saddle) - mp.sqrt(t)) < mp.mpf("0.05")
        assert abs(hessian * mp.sqrt(N) - 2j / mp.sqrt(a)) < mp.mpf("0.2")


if __name__ == "__main__":
    check_finite_2f2_and_euler_correction()
    check_rice_residues()
    check_saddle_scaling_numerically()
    print("Note 1980 finite-2F2 Rice-saddle audit: PASS")
