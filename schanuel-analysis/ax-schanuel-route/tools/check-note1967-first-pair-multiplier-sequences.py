#!/usr/bin/env python3
"""Exact checks for Note 1967's first-pair multiplier-sequence proof."""

from fractions import Fraction
from math import comb


def falling(x, k):
    answer = 1
    for j in range(k):
        answer *= x - j
    return answer


def coefficients(N, m):
    x, B, n = 66 * N, 118 * N, m + 1
    f = [Fraction((-1) ** k * comb(n, k) ** 2 * falling(x, k), 1)
         for k in range(n + 1)]
    q = [f[k] * Fraction(B - k, B) for k in range(n + 1)]
    return x, B, n, f, q


def theta_value(coeffs, power, z=1):
    return sum(c * k ** power * z ** k for k, c in enumerate(coeffs))


def check_hypergeometric_coefficients():
    # (-n)_k^2(-x)_k/(k!)^2 = (-1)^k C(n,k)^2 x^falling(k).
    for N in range(1, 8):
        for m in range(1, 4 * N + 1):
            x, B, n, f, q = coefficients(N, m)
            pn = px = 1
            fact = 1
            for k in range(n + 1):
                if k:
                    pn *= -n + k - 1
                    px *= -x + k - 1
                    fact *= k
                hyper = Fraction(pn * pn * px, fact * fact)
                assert hyper == f[k]
                assert q[k] == f[k] * Fraction(B - k, B)


def check_finite_multiplier_symbol():
    # Coefficient identity in (3.2), checked exactly.
    for N in range(1, 12):
        B = 118 * N
        for n in range(2, 4 * N + 2):
            lhs = [Fraction(comb(n, k) * (B - k), B) for k in range(n + 1)]
            rhs = []
            for k in range(n + 1):
                first = comb(n - 1, k) if k <= n - 1 else 0
                second = (Fraction(B - n, B) * comb(n - 1, k - 1)
                          if 1 <= k <= n else 0)
                rhs.append(first + second)
            assert lhs == rhs
            assert B > n


def check_nonvanishing_congruence_and_turan():
    # Finite exact evidence accompanies, but is not used in, the analytic proof.
    for N in range(1, 21):
        x, B = 66 * N, 118 * N
        for m in range(1, 4 * N + 1):
            _, _, _, _, q = coefficients(N, m)
            values = [theta_value(q, d) for d in range(3)]
            integer_value = B * values[0]
            assert integer_value.denominator == 1
            assert (integer_value.numerator - B) % x == 0
            # The residue equation B+xZ=0 would require 33 | 59.
            assert values[0] != 0
            assert values[1] ** 2 > values[0] * values[2]


def audit():
    check_hypergeometric_coefficients()
    check_finite_multiplier_symbol()
    check_nonvanishing_congruence_and_turan()


if __name__ == "__main__":
    audit()
    print("Note 1967 first-pair multiplier-sequence audit: PASS")

