#!/usr/bin/env python3
"""Exact checks for Note 1955's first-shift product and second-shift wall."""

from math import comb, factorial

import sympy as sp


def theta(poly, z):
    return sp.expand(z * sp.diff(poly, z))


def shifted_alternant(M, m, shift, nodes):
    rows = []
    derivatives = [(nodes[0] - 1) ** M]
    # Construct separately at a symbolic node before substituting.
    z = sp.symbols("z")
    flag = [(z - 1) ** M]
    for _ in range(shift + m - 1):
        flag.append(theta(flag[-1], z))
    for i in range(m):
        rows.append([flag[shift + i].subs(z, node) for node in nodes])
    return sp.factor(sp.det(sp.Matrix(rows)))


def falling(M, i):
    return sp.prod(M - j for j in range(i))


def check_first_shift():
    # Full polynomial identities at the first nontrivial orders.
    for M in (5, 6):
        for m in range(1, 4):
            nodes = sp.symbols("z0:" + str(m))
            actual = shifted_alternant(M, m, 1, nodes)
            vandermonde = sp.prod(
                nodes[j] - nodes[i]
                for i in range(m)
                for j in range(i + 1, m)
            )
            constant = (-1) ** (m * (m - 1) // 2) * sp.prod(
                falling(M, i) for i in range(1, m + 1)
            )
            expected = sp.expand(
                constant
                * vandermonde
                * sp.prod(z * (z - 1) ** (M - m) for z in nodes)
            )
            assert sp.expand(actual - expected) == 0

    # Larger orders, including the actual M, are checked exactly at several
    # rational node sets without a costly multivariate expansion.
    for M in (7, 58, 117):
        for m in range(1, min(4, M) + 1):
            for denominator in (M + 3, 2 * M + 5):
                nodes = [sp.Rational(j + 1, denominator) for j in range(m)]
                actual = shifted_alternant(M, m, 1, nodes)
                vandermonde = sp.prod(
                    nodes[j] - nodes[i]
                    for i in range(m)
                    for j in range(i + 1, m)
                )
                constant = (-1) ** (m * (m - 1) // 2) * sp.prod(
                    falling(M, i) for i in range(1, m + 1)
                )
                expected = (
                    constant
                    * vandermonde
                    * sp.prod(z * (z - 1) ** (M - m) for z in nodes)
                )
                assert sp.factor(actual - expected) == 0


def check_second_shift_wall():
    M, z1, z2 = sp.symbols("M z1 z2")
    z = sp.symbols("z")
    # Work through Q_2,Q_3 so symbolic M remains polynomial.
    q0 = sp.Integer(1)
    q1 = sp.factor(z * (M * q0 + (z - 1) * sp.diff(q0, z)))
    q2 = sp.factor(z * ((M - 1) * q1 + (z - 1) * sp.diff(q1, z)))
    q3 = sp.factor(z * ((M - 2) * q2 + (z - 1) * sp.diff(q2, z)))
    residual_det = sp.det(
        sp.Matrix(
            [
                [(z1 - 1) * q2.subs(z, z1), (z2 - 1) * q2.subs(z, z2)],
                [q3.subs(z, z1), q3.subs(z, z2)],
            ]
        )
    )
    residual = M * (M - 1) * z1 * z2 - M * (z1 + z2) + 2
    expected = -M**2 * (M - 1) * z1 * z2 * (z2 - z1) * residual
    assert sp.factor(residual_det - expected) == 0

    positive = sp.factor(
        residual.subs({z1: 1 / (4 * M), z2: 1 / (2 * M)})
    )
    negative = sp.factor(
        residual.subs({z1: 1 / (4 * M), z2: sp.Rational(1, 2)})
    )
    assert sp.simplify(positive - (11 * M - 1) / (8 * M)) == 0
    assert sp.simplify(negative - (-3 * M + 13) / 8) == 0
    for actual_M in (5, 58, 117, 176):
        assert positive.subs(M, actual_M) > 0
        assert negative.subs(M, actual_M) < 0


def check_beta_prime_correction():
    # W has density L(1+w)^(-L-1), hence moment L*B(k+1,L-k).
    for L in range(3, 12):
        for k in range(L):
            # Evaluate the integer beta integral by its Gamma quotient; leaving
            # it as sympy.beta prevents automatic simplification on some builds.
            moment = sp.Rational(
                L * factorial(k) * factorial(L - k - 1), factorial(L)
            )
            exact = sp.Rational(factorial(k) * factorial(L - k - 1), factorial(L - 1))
            assert exact == sp.Rational(1, comb(L - 1, k))
            assert moment == exact


def audit():
    check_first_shift()
    check_second_shift_wall()
    check_beta_prime_correction()


if __name__ == "__main__":
    audit()
    print("Note 1955 first shift and intrasector wall audit: PASS")
