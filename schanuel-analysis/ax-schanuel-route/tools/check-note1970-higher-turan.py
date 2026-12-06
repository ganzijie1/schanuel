#!/usr/bin/env python3
"""Exact checks for Note 1970's complementary Hankel reduction."""

from fractions import Fraction
from itertools import combinations
from math import comb, factorial


def determinant(matrix):
    a = [row[:] for row in matrix]
    answer = Fraction(1)
    for col in range(len(a)):
        pivot = next((row for row in range(col, len(a)) if a[row][col]), None)
        if pivot is None:
            return Fraction(0)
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


def vandermonde(nodes):
    answer = 1
    for i, p in enumerate(nodes):
        for q in nodes[i + 1:]:
            answer *= q - p
    return answer


def falling(x, k):
    answer = 1
    for j in range(k):
        answer *= x - j
    return answer


def complement_constant(m, d):
    n = m + d - 1
    numerator = 1
    denominator = 1
    for j in range(1, m):
        numerator *= factorial(j)
    for j in range(1, d):
        denominator *= factorial(j)
    for t in range(m, n + 1):
        denominator *= comb(n, t)
    return Fraction(numerator, denominator)


def q_coefficients(N, n):
    x, B = 66 * N, 118 * N
    return [Fraction((-1) ** k * comb(n, k) ** 2 * falling(x, k) * (B - k), B)
            for k in range(n + 1)]


def hankel_from_coefficients(coeffs, d):
    moments = [sum(c * k ** j for k, c in enumerate(coeffs))
               for j in range(2 * d - 1)]
    return determinant([[moments[i + j] for j in range(d)] for i in range(d)])


def check_complementary_minors():
    for m in range(1, 6):
        for d in range(1, 6):
            n = m + d - 1
            constant = complement_constant(m, d)
            universe = set(range(n + 1))
            for S in combinations(range(n + 1), m):
                T = sorted(universe - set(S))
                lhs = vandermonde(S) ** 2
                rhs = (constant ** 2 * vandermonde(T) ** 2
                       * product(comb(n, t) ** 2 for t in T))
                assert lhs == rhs


def product(items):
    answer = 1
    for item in items:
        answer *= item
    return answer


def check_exact_gram_identity():
    for N in range(1, 3):
        x, B = 66 * N, 118 * N
        for m in range(1, 5):
            for d in range(1, 5):
                n = m + d - 1
                rho = [Fraction(B, falling(x, k) * (B - k)) for k in range(n + 1)]
                gram = [[sum(Fraction((-1) ** k, 1) * rho[k] * k ** (i + j)
                             for k in range(n + 1))
                         for j in range(m)] for i in range(m)]
                lhs = determinant(gram)
                hd = hankel_from_coefficients(q_coefficients(N, n), d)
                rhs = (Fraction((-1) ** (n * (n + 1) // 2), 1)
                       * complement_constant(m, d) ** 2 * product(rho) * hd)
                assert lhs == rhs


def check_positive_root_counterexample():
    # (z-1/4)(z-3/8)(z-5/2)(z-11/4), ascending coefficients.
    coeffs = [Fraction(165, 256), Fraction(-613, 128), Fraction(41, 4),
              Fraction(-47, 8), Fraction(1)]
    value = hankel_from_coefficients(coeffs, 4)
    assert value == Fraction(-1122921, 65536)


def check_finite_higher_sign_evidence():
    # Evidence only; the note does not promote this scan to a theorem.
    for N in range(1, 4):
        L = 59 * N
        for m in range(1, 4 * N + 1):
            for d in range(2, min(10, L - m) + 1, 2):
                n = m + d - 1
                hd = hankel_from_coefficients(q_coefficients(N, n), d)
                assert Fraction((-1) ** (d // 2), 1) * hd > 0


def audit():
    check_complementary_minors()
    check_exact_gram_identity()
    check_positive_root_counterexample()
    check_finite_higher_sign_evidence()


if __name__ == "__main__":
    audit()
    print("Note 1970 higher-Turan audit: PASS")

