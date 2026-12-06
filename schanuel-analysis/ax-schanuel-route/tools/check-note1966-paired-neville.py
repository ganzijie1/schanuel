#!/usr/bin/env python3
"""Exact rational checks for Note 1966's paired Neville reduction."""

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


def determinant(matrix):
    a = [row[:] for row in matrix]
    answer = Fraction(1)
    for col in range(len(a)):
        pivot = next(row for row in range(col, len(a)) if a[row][col])
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            answer = -answer
        value = a[col][col]
        answer *= value
        for j in range(col, len(a)):
            a[col][j] /= value
        for row in range(col + 1, len(a)):
            value = a[row][col]
            for j in range(col, len(a)):
                a[row][j] -= value * a[col][j]
    return answer


def first_pair_factor(N, m):
    rho = endpoint_weights(N, m + 1)
    vectors = [[lagrange_value(m, m + a, j) for j in range(m)] for a in range(2)]
    q = [[
        sum(Fraction((-1) ** j * vectors[a][j] * vectors[b][j], 1) / rho[j]
            for j in range(m))
        for b in range(2)] for a in range(2)]
    w0, w1 = (-1) ** m * rho[m], (-1) ** (m + 1) * rho[m + 1]
    direct = ((1 + w0 * q[0][0]) * (1 + w1 * q[1][1])
              - w0 * w1 * q[0][1] ** 2)

    n = m + 1
    moments = [
        sum(Fraction((-1) ** k * comb(n, k) ** 2 * k ** d, 1) / rho[k]
            for k in range(n + 1))
        for d in range(3)
    ]
    two_particle = moments[0] * moments[2] - moments[1] ** 2
    complementary = -rho[m] * rho[m + 1] * two_particle / (m + 1) ** 2
    return direct, complementary, moments


def check_complementary_minors():
    # Independently check (3.2), including its normalization.
    for m in range(1, 8):
        delta = Fraction(1)
        for d in range(1, m):
            delta *= factorial(d)
        all_nodes = set(range(m + 2))
        for p in range(m + 2):
            for q in range(p + 1, m + 2):
                nodes = sorted(all_nodes - {p, q})
                vandermonde = [[Fraction(k ** d) for d in range(m)] for k in nodes]
                lhs = determinant(vandermonde) ** 2
                rhs = (delta ** 2 * comb(m + 1, p) ** 2
                       * comb(m + 1, q) ** 2 * (q - p) ** 2
                       / (m + 1) ** 2)
                assert lhs == rhs


def check_first_pair_identity_and_finite_evidence():
    # This scan is evidence for the inequality, not its all-N proof.
    for N in range(1, 21):
        for m in range(1, 4 * N + 1):
            direct, complementary, moments = first_pair_factor(N, m)
            assert direct == complementary
            assert moments[1] ** 2 > moments[0] * moments[2]
            assert direct > 0

    direct, _, _ = first_pair_factor(6, 24)
    assert Fraction(266, 1000) < direct < Fraction(267, 1000)


def check_two_particle_identity():
    for N, m in [(1, 1), (1, 4), (3, 7), (6, 24)]:
        rho = endpoint_weights(N, m + 1)
        n = m + 1
        b = [Fraction(comb(n, k) ** 2, 1) / rho[k] for k in range(n + 1)]
        pair_sum = sum(
            Fraction((-1) ** (p + q), 1) * b[p] * b[q] * (q - p) ** 2
            for p in range(n + 1) for q in range(p + 1, n + 1)
        )
        moments = [sum(Fraction((-1) ** k, 1) * b[k] * k ** d
                       for k in range(n + 1)) for d in range(3)]
        assert pair_sum == moments[0] * moments[2] - moments[1] ** 2


def audit():
    check_complementary_minors()
    check_two_particle_identity()
    check_first_pair_identity_and_finite_evidence()


if __name__ == "__main__":
    audit()
    print("Note 1966 paired Neville audit: PASS")
