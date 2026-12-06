#!/usr/bin/env python3
"""Exact checks for Note 1942's Pascal and alternating-Hankel reductions."""

from math import comb, factorial

import sympy as sp


def rising(x, length):
    out = sp.Integer(1)
    for offset in range(length):
        out *= x + offset
    return out


def parameters(scale):
    return 59 * scale, 7 * scale, 4 * scale, 2 * scale


def moments(scale):
    L, s, g, h = parameters(scale)
    p, q = g + h, g
    return [
        sum(
            sp.Rational(
                (-1) ** (L - 1 - n) * factorial(n + s + 1),
                n + L + 1,
            )
            * n**degree
            for n in range(L)
        )
        for degree in range(p + q - 1)
    ]


def hankel_reversed(scale):
    L, s, g, h = parameters(scale)
    del L, s
    p, q = g + h, g
    mu = moments(scale)
    return sp.Matrix(p, q, lambda a, b: mu[a + q - 1 - b])


def fekete_certificate(matrix):
    """Check the rectangular initial minors used by Fekete's criterion."""
    for order in range(1, matrix.cols + 1):
        for start in range(matrix.cols - order + 1):
            assert matrix[:order, start : start + order].det(
                method="domain-ge"
            ) > 0
        for start in range(matrix.rows - order + 1):
            assert matrix[start : start + order, :order].det(
                method="domain-ge"
            ) > 0


def pascal_and_moment_identities(scale):
    L, s, g, h = parameters(scale)
    p = g + h

    pascal = sp.Matrix(
        g,
        p,
        lambda k, m: comb(h, m - k) if 0 <= m - k <= h else 0,
    )
    a0 = sp.Matrix(
        p, L, lambda m, n: factorial(L + m + n)
    )
    ah = sp.Matrix(
        g,
        L,
        lambda k, n: sum(
            comb(h, ell) * factorial(L + k + ell + n)
            for ell in range(h + 1)
        ),
    )
    assert ah == pascal * a0

    x = sp.symbols("x")
    r_coeff = sp.zeros(p, p)
    for k in range(p):
        polynomial = sp.Poly(rising(x + L + 1, k), x)
        for degree in range(k + 1):
            r_coeff[k, degree] = polynomial.coeff_monomial(x**degree)

    p_coeff = sp.zeros(g, g)
    p_coeff[0, 0] = 1
    for j in range(1, g):
        polynomial = sp.Poly(
            (x + L + 1) * rising(x + s + 2, j - 1), x
        )
        for degree in range(j + 1):
            p_coeff[j, degree] = polynomial.coeff_monomial(x**degree)

    mu = moments(scale)
    hankel = sp.Matrix(p, g, lambda a, b: mu[a + b])
    transformed = r_coeff * hankel * p_coeff.T

    direct = sp.Matrix(
        p,
        g,
        lambda k, j: sum(
            sp.Rational(
                (-1) ** (L - 1 - n) * factorial(n + s + 1),
                n + L + 1,
            )
            * rising(n + L + 1, k)
            * (
                1
                if j == 0
                else (n + L + 1) * rising(n + s + 2, j - 1)
            )
            for n in range(L)
        ),
    )
    assert transformed == direct


def alternating_sandwich_counterexample():
    A = sp.Matrix([[1, 1, 1], [1, 2, 4]])
    B = sp.Matrix([[1, 1], [1, 2], [1, 4]])
    D = sp.diag(1, -1, 1)
    # All nontrivial maximal minors of both Vandermonde factors are positive.
    assert all(A[:, [i, j]].det() > 0 for i in range(3) for j in range(i + 1, 3))
    assert all(B[[i, j], :].det() > 0 for i in range(3) for j in range(i + 1, 3))
    product = A * D * B
    assert product == sp.Matrix([[1, 3], [3, 13]])
    assert product.det() == 4


def audit():
    alternating_sandwich_counterexample()
    for scale in (1, 2):
        pascal_and_moment_identities(scale)
    for scale in (1, 2, 3, 4):
        fekete_certificate(hankel_reversed(scale))


if __name__ == "__main__":
    audit()
    print("Note 1942 alternating-Hankel reduction and certificates: PASS")
