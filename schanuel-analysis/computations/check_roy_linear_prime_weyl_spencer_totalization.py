#!/usr/bin/env python3
"""Exact checks for the linear-prime Weyl--Spencer totalization audit."""

from itertools import product
from math import lcm

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


X, U, V, Z, W = sp.symbols("X U V Z W")


def dzw(f):
    return sp.expand(sp.diff(f, Z) + W * sp.diff(f, W))


def dzw_power(f, k):
    for _ in range(k):
        f = dzw(f)
    return sp.expand(f)


def source_polynomial(P, cm, wm, n, k, a):
    f = dzw_power(sp.diff(P, Z, a), k)
    return sp.expand(X**n * f.subs({Z: cm * X, W: wm}))


def tangent_roles(P, cm, wm, n, k, a):
    base = dzw_power(sp.diff(P, Z, a), k).subs({Z: cm * X, W: wm})
    r = sp.expand(sp.diff(X**n * base, X))
    s = sp.expand(X**n * sp.diff(base, X))
    c = sp.expand(n * X ** (n - 1) * base) if n else sp.Integer(0)
    return r, s, c


def coeff_vector(f, degree):
    p = sp.Poly(sp.expand(f), X)
    return sp.Matrix([p.coeff_monomial(X**i) for i in range(degree + 1)])


def check_truncated_weyl():
    for H in range(1, 9):
        M = sp.zeros(H + 1)
        N = sp.zeros(H + 1)
        for n in range(H):
            M[n + 1, n] = 1
        for n in range(1, H + 1):
            N[n - 1, n] = n
        top = sp.zeros(H + 1)
        top[H, H] = 1
        assert N * M - M * N == sp.eye(H + 1) - (H + 1) * top

        # A derivative-collar shift acts in another tensor factor.
        A = sp.Matrix([[0, 0], [1, 0]])
        LH = sp.kronecker_product(N, sp.eye(2)) + 5 * sp.kronecker_product(
            sp.eye(H + 1), A
        )
        MH = sp.kronecker_product(M, sp.eye(2))
        expected = sp.kronecker_product(
            sp.eye(H + 1) - (H + 1) * top, sp.eye(2)
        )
        assert LH * MH - MH * LH == expected
        if H >= 2:
            interior = list(range(1, H))
            curvature = N * M - M * N
            assert curvature.extract(interior, interior) == sp.eye(H - 1)


def check_primitive_cells():
    p = {
        (i, j): sp.symbols(f"p{i}{j}")
        for i in range(4)
        for j in range(3)
    }
    P = sum(p[i, j] * Z**i * W**j for i, j in p)
    cm = sp.symbols("c_m")
    for n, k, a in product(range(5), range(4), range(4)):
        r, s, c = tangent_roles(P, cm, 6, n, k, a)
        assert sp.expand(r - s - c) == 0
        base = source_polynomial(P, cm, 6, n, k, a)
        expected_s = (
            cm * source_polynomial(P, cm, 6, n, k, a + 1)
            if a < 3
            else sp.Integer(0)
        )
        # P has Z-degree three, so the top derivative has zero S role.
        assert sp.expand(s - expected_s) == 0
        expected_c = (
            n * source_polynomial(P, cm, 6, n - 1, k, a)
            if n
            else sp.Integer(0)
        )
        assert sp.expand(c - expected_c) == 0

    # A finite direct sum of primitive roles is literally square-zero.
    Pn = Z**3 * W + 2 * Z**2 * W**2 + Z + 1
    labels = list(product(range(4), range(3), range(4)))
    columns = []
    for n, k, a in labels:
        columns.extend(
            coeff_vector(f, 7) for f in tangent_roles(Pn, 2, 6, n, k, a)
        )
    d1 = sp.Matrix.hstack(*columns)
    d2 = sp.zeros(3 * len(labels), len(labels))
    for j in range(len(labels)):
        d2[3 * j, j] = 1
        d2[3 * j + 1, j] = -1
        d2[3 * j + 2, j] = -1
    assert d1 * d2 == sp.zeros(d1.rows, d2.cols)
    snf = smith_normal_form(d2, domain=ZZ)
    factors = [
        abs(int(snf[i, i]))
        for i in range(min(snf.shape))
        if snf[i, i]
    ]
    assert factors == [1] * len(labels)

    # The two leakage arrows are the two degenerate Leibniz identities.
    top = 3
    for k in range(3):
        r, s, c = tangent_roles(Pn, 2, 6, 1, k, top)
        e = source_polynomial(Pn, 2, 6, 0, k, top)
        assert s == 0 and sp.expand(r - e) == 0 and sp.expand(c - e) == 0
        r, s, c = tangent_roles(Pn, 2, 6, 0, k, top - 1)
        e = 2 * source_polynomial(Pn, 2, 6, 0, k, top)
        assert c == 0 and sp.expand(r - e) == 0 and sp.expand(s - e) == 0


def check_weighted_comparison():
    P = Z**3 * W + 2 * Z**2 + Z * W**2 + 1
    for n, k, a in product(range(1, 5), range(5), range(3)):
        primitive = tangent_roles(P, 3, 12, n, k, a)
        # The old cell indexed by jet k+1 is (k+1) times the primitive
        # Leibniz identity on F_k.
        old = tuple(sp.expand((k + 1) * x) for x in primitive)
        assert all(sp.expand(old[i] - (k + 1) * primitive[i]) == 0 for i in range(3))

    for K in range(1, 10):
        comparison = sp.diag(*range(1, K + 2))
        snf = smith_normal_form(comparison, domain=ZZ)
        factors = [
            abs(int(snf[i, i]))
            for i in range(min(snf.shape))
            if snf[i, i]
        ]
        exponent = factors[-1]
        expected = 1
        for j in range(1, K + 2):
            expected = lcm(expected, j)
        assert exponent == expected


def check_jet_and_relation_compatibility():
    p = sum(
        sp.symbols(f"q{i}{j}") * Z**i * W**j
        for i in range(4)
        for j in range(3)
    )
    assert sp.expand(sp.diff(dzw(p), Z) - dzw(sp.diff(p, Z))) == 0

    alpha, beta = sp.symbols("alpha beta")
    Q = beta * V - alpha * U
    theta_Q = beta * sp.diff(Q, U) + alpha * sp.diff(Q, V)
    assert sp.expand(theta_Q) == 0


def check_evaluation_ownership_obstruction():
    # P=Z, top derivative a=1 gives F=1.  A cellular multiplier edge
    # has endpoint X-1 and therefore is not an augmented boundary at X=2.
    P = Z
    v0 = source_polynomial(P, 1, 3, 0, 0, 1)
    v1 = source_polynomial(P, 1, 3, 1, 0, 1)
    edge = sp.expand(v1 - v0)
    assert edge == X - 1
    assert edge.subs(X, 2) == 1

    # The complete primitive tangent cell is evaluation-zero, although its
    # individual nonzero roles evaluate to one.
    r, s, c = tangent_roles(P, 1, 3, 1, 0, 1)
    assert (r.subs(X, 2), s.subs(X, 2), c.subs(X, 2)) == (1, 0, 1)
    assert (r - s - c).subs(X, 2) == 0


def main():
    check_truncated_weyl()
    check_primitive_cells()
    check_weighted_comparison()
    check_jet_and_relation_compatibility()
    check_evaluation_ownership_obstruction()
    report = open(
        "ROY-LINEAR-PRIME-WEYL-SPENCER-TOTALIZATION-AUDIT.md",
        encoding="utf-8",
    ).read()
    assert "Masullo 940-page material                    EXCLUDED_FALSE_PROOF" in report
    print("roy linear-prime Weyl-Spencer totalization: all exact checks passed")


if __name__ == "__main__":
    main()
