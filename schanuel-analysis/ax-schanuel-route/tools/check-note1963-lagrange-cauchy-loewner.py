#!/usr/bin/env python3
"""Exact checks for Note 1963's Lagrange--Cauchy--Loewner reduction."""

from fractions import Fraction
from math import comb, factorial


def endpoint_weights(N, last):
    L, A = 59 * N, 66 * N + 1
    return [
        Fraction(factorial(A - k - 1), factorial(A - 1))
        * Fraction(2 * L, 2 * L - k)
        for k in range(last + 1)
    ]


def lagrange_value(m, k, j):
    return (-1) ** (m - 1 - j) * comb(k, j) * comb(k - j - 1, m - 1 - j)


def check_extrapolation_identity():
    for m in range(1, 9):
        for k in range(m, m + 8):
            for j in range(m):
                absolute = comb(k, j) * comb(k - j - 1, m - 1 - j)
                cauchy = Fraction(m * comb(k, m) * comb(m - 1, j), k - j)
                assert absolute == cauchy
                assert lagrange_value(m, k, j) == (-1) ** (m - 1 - j) * absolute


def check_absolute_failure():
    def contribution(N):
        return Fraction(16 * N * N * (114 * N + 1), (62 * N + 1) * 114 * N)
    assert contribution(3) < 1
    assert contribution(4) > 1


def first_pair_factors(N):
    m = 4 * N
    rho = endpoint_weights(N, m + 1)
    vectors = [[lagrange_value(m, m + a, j) for j in range(m)] for a in range(2)]
    q = [[
        sum(Fraction((-1) ** j * vectors[a][j] * vectors[b][j], 1) / rho[j]
            for j in range(m))
        for b in range(2)] for a in range(2)]
    c0, c1 = rho[m], -rho[m + 1]  # m=4N is even.
    first = 1 + c0 * q[0][0]
    pair = (1 + c0 * q[0][0]) * (1 + c1 * q[1][1]) - c0 * c1 * q[0][1] ** 2
    second = pair / first
    return first, second, pair


def check_neville_failure_and_pairing():
    for N in range(1, 6):
        first, _, _ = first_pair_factors(N)
        assert first > 0
    first, second, pair = first_pair_factors(6)
    assert Fraction(-72, 1000) < first < Fraction(-71, 1000)
    assert Fraction(-370, 100) < second < Fraction(-369, 100)
    assert Fraction(266, 1000) < pair < Fraction(267, 1000)
    # Finite evidence only for the paired block, not an all-N theorem.
    for N in range(1, 16):
        assert first_pair_factors(N)[2] > 0


def check_loewner_factorization():
    N, m = 1, 4
    L = 59 * N
    rho = endpoint_weights(N, L - 1)
    # Direct signed tail Gram.
    tail = [[
        sum(Fraction((-1) ** k, 1) * rho[k]
            * lagrange_value(m, k, i) * lagrange_value(m, k, j)
            for k in range(m, L))
        for j in range(m)] for i in range(m)]
    # Loewner entries from the Cauchy partial fractions.
    def loewner(i, j):
        total = Fraction(0)
        for k in range(m, L):
            weight = Fraction((-1) ** k, 1) * rho[k] * (m * comb(k, m)) ** 2
            total += weight / ((k - i) * (k - j))
        return total
    for i in range(m):
        for j in range(m):
            ri = (-1) ** (m - 1 - i) * comb(m - 1, i)
            rj = (-1) ** (m - 1 - j) * comb(m - 1, j)
            assert tail[i][j] == ri * loewner(i, j) * rj


def audit():
    check_extrapolation_identity()
    check_absolute_failure()
    check_neville_failure_and_pairing()
    check_loewner_factorization()


if __name__ == "__main__":
    audit()
    print("Note 1963 Lagrange--Cauchy--Loewner audit: PASS")

