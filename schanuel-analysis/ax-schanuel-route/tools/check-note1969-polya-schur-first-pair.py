#!/usr/bin/env python3
"""Checks for Note 1969's Polya--Schur proof of the first pair."""

from fractions import Fraction
from math import comb

import sympy as sp


def coefficients(n, K, c):
    """Coefficients of Q= (1-theta/c) H, in ascending order."""
    falling = 1
    answer = []
    for k in range(n + 1):
        if k:
            falling *= K - k + 1
        answer.append(Fraction(
            (-1) ** k * comb(n, k) ** 2 * falling * (c - k), c))
    return answer


def moments_from_coefficients(a):
    return [sum(value * k ** d for k, value in enumerate(a))
            for d in range(3)]


def check_legendre_and_multiplier_identities():
    z = sp.symbols("z")
    for n in range(1, 10):
        F = sum((-1) ** k * sp.binomial(n, k) ** 2 * z ** k
                for k in range(n + 1))
        transformed = sp.expand(
            (1 + z) ** n * sp.legendre(n, (1 - z) / (1 + z)))
        assert sp.cancel(F - transformed) == 0

    for K in range(1, 12):
        egf = sum(sp.prod(K - j for j in range(k)) * z ** k
                  / sp.factorial(k) for k in range(K + 1))
        assert sp.expand(egf - (1 + z) ** K) == 0

    for n in range(1, 8):
        for K in range(n, n + 5):
            symbol = sum(sp.binomial(n, k)
                         * sp.prod(K - j for j in range(k)) * z ** k
                         for k in range(n + 1))
            laguerre = (sp.factorial(n) * z ** n
                        * sp.assoc_laguerre(n, K - n, -1 / z))
            assert sp.cancel(symbol - laguerre) == 0


def polynomial_from_ascending(a, z):
    return sp.Poly(sum(sp.Rational(v.numerator, v.denominator) * z ** k
                       for k, v in enumerate(a)), z)


def check_roots_and_interlacing():
    z = sp.symbols("z")
    for n, K, c in [(2, 4, 9), (4, 7, 11), (5, 66, 118),
                    (9, 132, 236), (13, 264, 472)]:
        q = polynomial_from_ascending(coefficients(n, K, c), z)
        h_coeff = coefficients(n, K, 10 ** 9)
        # Remove the harmless finite-c approximation and build H exactly.
        falling = 1
        H = 0
        for k in range(n + 1):
            if k:
                falling *= K - k + 1
            H += (-1) ** k * comb(n, k) ** 2 * falling * z ** k
        h = sp.Poly(H, z)
        h_roots = sorted(float(sp.re(r)) for r in sp.nroots(
            h, n=40, maxsteps=500) if abs(float(sp.im(r))) < 1e-25)
        q_roots = sorted(float(sp.re(r)) for r in sp.nroots(
            q, n=40, maxsteps=500) if abs(float(sp.im(r))) < 1e-25)
        assert len(h_roots) == n and len(q_roots) == n
        assert min(h_roots) > 0 and min(q_roots) > 0
        assert all(h_roots[j] < q_roots[j] < h_roots[j + 1]
                   for j in range(n - 1))
        assert q_roots[-1] > h_roots[-1]


def check_counterexample_and_extended_scan():
    c = sp.symbols("c")
    n, K = 2, 4
    falling = 1
    B = [sp.Integer(0)] * 3
    for k in range(n + 1):
        if k:
            falling *= K - k + 1
        value = (-1) ** k * comb(n, k) ** 2 * falling * (1 - k / c)
        for d in range(3):
            B[d] += value * k ** d
    turan = sp.factor(B[1] ** 2 - B[0] * B[2])
    assert sp.factor(turan - 16 * (2 * c - 3) * (5 * c - 8) / c ** 2) == 0
    assert turan.subs(c, sp.Rational(31, 20)) < 0

    # Expanded exact evidence.  The theorem above, not this scan, proves
    # all scales.
    for N in range(1, 61):
        K, c = 66 * N, 118 * N
        for m in range(1, 4 * N + 1):
            B = moments_from_coefficients(coefficients(m + 1, K, c))
            assert B[1] ** 2 > B[0] * B[2]


if __name__ == "__main__":
    check_legendre_and_multiplier_identities()
    check_roots_and_interlacing()
    check_counterexample_and_extended_scan()
    print("Note 1969 Polya--Schur first-pair checks: PASS")
