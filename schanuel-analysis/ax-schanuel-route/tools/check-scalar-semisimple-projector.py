#!/usr/bin/env python3
"""Exact regression checks for Note 1498."""

from __future__ import annotations

import argparse
from functools import lru_cache, reduce
from math import factorial, gcd, lcm

import sympy as sp


X, N = sp.symbols("X N")


def content(poly):
    coeffs = [abs(int(c)) for c in sp.Poly(poly, X).all_coeffs()]
    return reduce(gcd, coeffs, 0)


def rad(n):
    ans = 1
    for p in sp.factorint(n):
        ans *= p
    return ans


def falling(x, k):
    return sp.prod(x - i for i in range(k))


@lru_cache(maxsize=None)
def interp(values):
    """Newton interpolation on consecutive integers, cached across m."""
    differences = list(values)
    answer = 0
    for k in range(len(values)):
        answer += differences[0] * falling(X, k) / factorial(k)
        differences = [differences[i + 1] - differences[i]
                       for i in range(len(differences) - 1)]
    return sp.Poly(sp.expand(answer), X)


def rank_mod(rows, prime=1000003):
    a = [[int(x) % prime for x in row] for row in rows]
    rank = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, prime)
        a[rank] = [(x * inv) % prime for x in a[rank]]
        for i in range(rank + 1, len(a)):
            if a[i][col]:
                factor = a[i][col]
                a[i] = [(x - factor * y) % prime
                        for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def check_projector(q, m):
    B = sp.Poly(sp.prod(X - j for j in range(q)), X)
    P = B ** m
    H = B ** (m - 1)
    d = q * (m - 1)
    T = q * m - 1

    assert H.degree() == d and P.diff().degree() == T
    assert content(H.as_expr()) == 1
    assert content(P.diff().as_expr()) == m * q // rad(q)

    # Exact truncated block formula for P'.
    for j in range(q):
        lhs = sp.Poly(P.diff().as_expr().subs(X, j + N), N).rem(sp.Poly(N ** m, N))
        weight = m * sp.prod((j - ell) ** m for ell in range(q) if ell != j)
        assert sp.expand(lhs.as_expr() - weight * N ** (m - 1)) == 0

    # No polynomial below d satisfies all multiplicity m-1 conditions.
    rows = []
    for j in range(q):
        for a in range(m - 1):
            rows.append([0 if k < a else factorial(k) // factorial(k - a) * j ** (k - a)
                         for k in range(d)])
    # Full rank modulo one prime proves full rank over Q.
    assert rank_mod(rows) == d

    # Primitive-height factorial sandwiches.
    hheight = max(abs(int(c)) for c in H.all_coeffs())
    assert factorial(q - 1) ** (m - 1) <= hheight <= factorial(q) ** (m - 1)
    cq = q // rad(q)
    Pprim = sp.Poly(P.diff().as_expr() / (m * cq), X)
    pheight = max(abs(int(c)) for c in Pprim.all_coeffs())
    harmonic = sum(sp.Rational(1, a) for a in range(1, q + 1))
    assert sp.Rational(factorial(q - 1) ** m, cq) <= pheight
    assert pheight <= sp.Rational(factorial(q) ** m, cq) * harmonic

    # Exact block-matrix contents.
    weights_h = [abs(int(sp.prod((j - ell) ** (m - 1)
                                 for ell in range(q) if ell != j)))
                 for j in range(q)]
    gq = factorial(q - 1) * q // lcm(*range(1, q + 1))
    assert reduce(gcd, weights_h) == gq ** (m - 1)
    weights_p = [m * abs(int(sp.prod((j - ell) ** m
                                     for ell in range(q) if ell != j)))
                 for j in range(q)]
    assert reduce(gcd, weights_p) == m * gq ** m
    return T, d


def check_fermat(q, m, p, max_power):
    s = q - 1
    B = sp.Poly(sp.prod(X - j for j in range(q)), X)
    H = B ** (m - 1)
    a_values = [(pow(j, p) - j) // p for j in range(q)]
    A1 = interp(tuple(a_values))
    stirling_form = sum((sp.functions.combinatorial.numbers.stirling(p, k, kind=2) // p)
                         * falling(X, k) for k in range(2, s + 1))
    assert sp.expand(A1.as_expr() - stirling_form) == 0
    if s >= 2:
        assert A1.degree() == s
    assert all(c.q == 1 for c in A1.all_coeffs())

    P = B ** m
    for r in range(1, max_power + 1):
        Ar = interp(tuple(v ** r for v in a_values))
        assert all(c.q == 1 for c in Ar.all_coeffs())
        if s >= 2:
            assert Ar.degree() == s
            assert (H * Ar).degree() == q * m - 1
        # Endomorphism identity is polynomial divisibility modulo P.
        numerator = sp.Poly((X ** p - X) ** r * H.as_expr()
                            - p ** r * H.as_expr() * Ar.as_expr(), X)
        assert numerator.rem(P).is_zero


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    # The rank systems grow quadratically in q*m; this still extends every
    # default range without turning the regression into a benchmark.
    qmax = 7 if args.full else 6
    mmax = 5 if args.full else 4

    projector_cases = 0
    for q in range(2, qmax + 1):
        for m in range(2, mmax + 1):
            check_projector(q, m)
            projector_cases += 1

    primes = [3, 5, 7, 11, 13]
    fermat_cases = 0
    for p in primes:
        for q in range(3, min(qmax, p) + 1):
            for m in range(2, min(mmax, 4) + 1):
                check_fermat(q, m, p, 4 if args.full else 3)
                fermat_cases += 1

    print(f"PASS: {projector_cases} scalar projector/content/height cases")
    print(f"PASS: {fermat_cases} normalized Fermat-power interpolation cases")


if __name__ == "__main__":
    main()
