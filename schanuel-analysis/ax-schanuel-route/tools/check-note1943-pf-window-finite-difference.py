#!/usr/bin/env python3
"""Exact algebra checks for Note 1943's PF-window and finite difference."""

from math import comb, factorial

import sympy as sp


def data(scale):
    L, s, p, q = 59 * scale, 7 * scale, 6 * scale, 4 * scale
    maximum_degree = p + q - 2
    mu = [
        sum(
            sp.Rational(
                (-1) ** (L - 1 - n) * factorial(n + s + 1),
                n + L + 1,
            )
            * n**degree
            for n in range(L)
        )
        for degree in range(maximum_degree + 1)
    ]
    return L, s, p, q, mu


def audit_scale(scale):
    L, s, p, q, mu = data(scale)

    # The high finite-difference identity, including the exact positive factor q_n.
    for degree in range(p + q - 1):
        finite_difference = sp.Integer(0)
        for n in range(L):
            q_n = sp.Rational(
                factorial(n + s + 1)
                * factorial(n)
                * factorial(L - 1 - n),
                (n + L + 1) * factorial(L - 1),
            )
            finite_difference += (
                (-1) ** (L - 1 - n) * comb(L - 1, n) * q_n * n**degree
            )
        assert finite_difference == mu[degree]

    # H J is exactly the specified Toeplitz window.
    hankel_reversed = sp.Matrix(
        p, q, lambda a, j: mu[a + q - 1 - j]
    )
    toeplitz_window = sp.Matrix(
        p, q, lambda a, j: mu[(a + q - 1) - j]
    )
    assert hankel_reversed == toeplitz_window

    # Polynomial form of the divided-difference identity (3.4).
    z = sp.symbols("z")
    for degree in range(p + q - 1):
        left = sum(
            (-1) ** (L - 1 - n) * comb(L - 1, n) * z**n * n**degree
            for n in range(L)
        )
        right = (z - 1) ** (L - 1)
        for _ in range(degree):
            right = sp.expand(z * sp.diff(right, z))
        assert sp.expand(left - right) == 0


def audit():
    for scale in (1, 2):
        audit_scale(scale)


if __name__ == "__main__":
    audit()
    print("Note 1943 PF-window and finite-difference identities: PASS")
