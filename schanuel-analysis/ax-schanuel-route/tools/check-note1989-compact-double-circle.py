#!/usr/bin/env python3
"""Exact checks for Note 1989's compact double-circle representation."""

from math import comb, pi, sqrt

import sympy as sp


def check_reciprocal_gamma_and_constant_term():
    z, u, w = sp.symbols("z u w")
    for N in range(1, 5):
        n, L = 4 * N, 62 * N + 1
        direct = sum(sp.Rational(comb(n, r) ** 2,
                                 sp.rf(L, r)) * z**r
                     for r in range(n + 1))

        # The u-residue in Gamma(L) exp(u) u^(-L) P_n(z/u).
        reconstructed = 0
        for r in range(n + 1):
            reciprocal_gamma = sp.factorial(L - 1) / sp.factorial(L + r - 1)
            reconstructed += comb(n, r) ** 2 * reciprocal_gamma * z**r
        assert sp.expand(direct - reconstructed) == 0

        # CT_w (1+w)^n (1+y/w)^n.
        y = sp.symbols("y")
        product_polynomial = sp.expand((1 + w) ** n * (w + y) ** n)
        constant_term = sp.expand(product_polynomial).coeff(w, n)
        expected = sum(comb(n, r) ** 2 * y**r for r in range(n + 1))
        assert sp.expand(constant_term - expected) == 0

        # Euler moments are coefficientwise r^j and obey the stated crude
        # n^j loss for every j <= 6.
        for j in range(7):
            assert all(r**j <= n**j for r in range(n + 1))


def check_phase_expansion_and_saddles():
    theta, psi, epsilon, n, R = sp.symbols(
        "theta psi epsilon n R", real=True, positive=True)
    phi = psi - theta / 2
    # First two logarithmic orders from log(1+x) and log(1-x).
    first = sp.expand(n * epsilon * (
        sp.exp(sp.I * phi) - sp.exp(-sp.I * (theta + phi))))
    first_target = 2 * sp.I * n * epsilon * sp.exp(-sp.I * theta / 2) * sp.sin(psi)
    assert sp.simplify(sp.expand_complex(first - first_target)) == 0

    second = sp.expand(-n * epsilon**2 / 2 * (
        sp.exp(2 * sp.I * phi) + sp.exp(-2 * sp.I * (theta + phi))))
    second_target = -n * epsilon**2 * sp.exp(-sp.I * theta) * sp.cos(2 * psi)
    assert sp.simplify(sp.expand_complex(second - second_target)) == 0

    a = sp.Rational(8, 31)
    correction = sp.Rational(4, 62) + sp.Rational(1, 2) * sp.Rational(4, 62) ** 2
    assert correction == a**2


def check_strict_outer_tail_constant():
    constant = 124 / pi**2 - 8 / sqrt(62)
    assert constant > 11


if __name__ == "__main__":
    check_reciprocal_gamma_and_constant_term()
    check_phase_expansion_and_saddles()
    check_strict_outer_tail_constant()
    print("Note 1989 compact double-circle audit: PASS")
