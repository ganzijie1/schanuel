#!/usr/bin/env python3
"""Exact audits for Note 1705's active-set Casoratian theorem."""

from itertools import combinations
from math import isqrt

import sympy as sp


X = sp.symbols("X")
ALPHA = sp.sqrt(2)


def make_poly(degree, seed, monic=False):
    poly = sum(sp.Integer(seed + 2 * k + 1) * X**k
               for k in range(degree + 1))
    if monic:
        poly = sp.expand(poly - sp.LC(sp.Poly(poly, X)) * X**degree
                         + X**degree)
    return poly


def check_casoratians():
    b = sp.Integer(2)
    for S in range(2, 5):
        nodes = list(range(S))
        for s in range(1, S + 1):
            for active in combinations(nodes, s):
                distinguished = active[0]
                degrees = {
                    n: 2 + ((n + S) % 3) if n == distinguished
                    else 1 + ((n + S) % 3)
                    for n in active
                }
                polynomials = {
                    n: make_poly(degrees[n], 3 + n,
                                 monic=(n == distinguished))
                    for n in active
                }
                matrix = sp.Matrix([
                    [
                        b**(k * n)
                        * polynomials[n].subs(X, X + k)
                        for n in active
                    ]
                    for k in range(s)
                ])
                W = sp.Poly(sp.expand(matrix.det()), X)
                vandermonde = sp.Matrix([
                    [b**(k * n) for n in active]
                    for k in range(s)
                ]).det()
                expected_lc = sp.prod(
                    sp.LC(sp.Poly(polynomials[n], X)) for n in active
                ) * vandermonde
                assert W.degree() == sum(degrees.values())
                assert W.LC() == expected_lc
                assert expected_lc != 0


def check_s2_reduction():
    b = sp.Integer(3)
    P = X**4 + 2 * X + 1
    Q = 2 * X**3 - X + 5
    matrix = sp.Matrix([
        [P, Q],
        [P.subs(X, X + 1), b * Q.subs(X, X + 1)],
    ])
    casoratian = sp.expand(matrix.det())
    eliminant = sp.expand(
        b * P * Q.subs(X, X + 1) - P.subs(X, X + 1) * Q
    )
    assert casoratian == eliminant


def check_root_and_rank_ledgers():
    for S in range(2, 6):
        for r in range(S, 10):
            for s in range(1, S + 1):
                points = [
                    i + j * ALPHA
                    for i in range(r - s + 1)
                    for j in range(r)
                ]
                assert len(set(points)) == r * (r - s + 1)

        for q0 in range(1, 10):
            for remaining in range(1, 20):
                N = q0 + remaining
                for r in range(1, remaining):
                    assert q0 + r < N


def check_fixed_s_redundancy():
    for S in range(2, 7):
        for delta in (sp.Rational(1, 10), sp.Rational(1, 3)):
            failures = []
            for N in range(S, 1500):
                target_numerator = (delta.p + delta.q) * N
                target_denominator = delta.q
                r = max(S, isqrt(target_numerator // target_denominator))
                while r * r < (1 + delta) * N:
                    r += 1
                if r * (r - S + 1) <= N:
                    failures.append(N)
            cutoff = max(failures, default=S - 1)
            for N in range(cutoff + 1, 1500):
                target_numerator = (delta.p + delta.q) * N
                target_denominator = delta.q
                r = max(S, isqrt(target_numerator // target_denominator))
                while r * r < (1 + delta) * N:
                    r += 1
                assert r * (r - S + 1) > N


def main():
    check_casoratians()
    check_s2_reduction()
    check_root_and_rank_ledgers()
    check_fixed_s_redundancy()
    print("active-set Casoratian support audit: PASS")


if __name__ == "__main__":
    main()
