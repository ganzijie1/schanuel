#!/usr/bin/env python3
"""Exact checks for Note 1426's mixed-radix tail/collision ledger."""

from fractions import Fraction
from math import comb, log, sqrt

import sympy as sp


def coeff(poly, t, degree):
    return sp.expand(poly).coeff(t, degree)


def tail_determinant_d2():
    D = 2
    L = D + 1
    t, eps = sp.symbols("t eps")
    max_degree = D * L
    G = sum(Fraction((-1) ** (r + 1), r) * t**r for r in range(1, L + 1))
    R = sum(
        Fraction((-1) ** (r + 1), r) * t**r
        for r in range(L + 1, max_degree + 1)
    )
    H = G + eps * R
    columns = sorted(
        ((i, j) for i in range(D + 1) for j in range(D + 1 - i)),
        key=lambda ij: ij[0] * L + ij[1],
    )
    rows = [i * L + j for i, j in columns]
    matrix = sp.Matrix(
        [[coeff(H**i * (1 + t) ** j, t, s) for i, j in columns] for s in rows]
    )
    return sp.factor(matrix.det())


def count_and_sum_leq(x, h):
    """Count and sum the multiset {r+h*a} entries at most x."""
    if x < 0:
        return 0, 0
    top_a = x // h
    count = 0
    total = 0
    for a in range(top_a + 1):
        m = x - h * a
        count += m + 1
        total += (m + 1) * h * a + m * (m + 1) // 2
    return count, total


def q_min(h, n):
    """Sum of the n smallest marginal costs r+h*a, exactly."""
    lo, hi = -1, n - 1  # a=0 alone supplies costs 0,...,n-1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if count_and_sum_leq(mid, h)[0] >= n:
            hi = mid
        else:
            lo = mid
    count_below, sum_below = count_and_sum_leq(hi - 1, h)
    return sum_below + (n - count_below) * hi


def brute_q(h, n):
    values = sorted(r + h * a for a in range(n // h + 2) for r in range(n))
    return sum(values[:n])


def main():
    # Exact terminal-index support formula.
    for D in range(1, 25):
        L, h = D + 1, D + 2
        for i in range(D + 1):
            for j in range(D + 1 - i):
                expected = i if j >= i else i - 1
                assert (i * L + j) // h == expected

    # The first tail assignment is genuinely present and crosses zero.
    eps = sp.symbols("eps")
    P = tail_determinant_d2()
    expected = (160 + 234 * eps - 405 * eps**2) / sp.Integer(12960)
    assert sp.expand(P - expected) == 0
    assert sp.simplify(sp.diff(P, eps).subs(eps, 0) / P.subs(eps, 0)) == sp.Rational(117, 80)
    assert sp.simplify(P.subs(eps, 1) / P.subs(eps, 0)) == -sp.Rational(11, 160)
    positive_root = (234 + sqrt(313956)) / 810
    assert 0 < positive_root < 1

    # The marginal-cost characterization agrees with direct enumeration.
    for h in range(2, 10):
        for n in range(1, 40):
            assert q_min(h, n) == brute_q(h, n)

    # Numerical convergence to q ~ D^(7/2)/3 and the exact threshold scale.
    for D in (100, 400, 1600):
        n, h = comb(D + 2, 2), D + 2
        q = q_min(h, n)
        asymptotic_ratio = q / (D ** 3.5 / 3)
        threshold = comb(D + 2, 3) * log(D + 1) / q
        threshold_ratio = threshold / (log(D) / (2 * sqrt(D)))
        tolerance = 0.35 if D == 100 else 0.18 if D == 400 else 0.10
        assert abs(asymptotic_ratio - 1) < tolerance
        assert abs(threshold_ratio - 1) < tolerance

    print("PASS: mixed-radix tail support, first variation, and ledger threshold")


if __name__ == "__main__":
    main()
