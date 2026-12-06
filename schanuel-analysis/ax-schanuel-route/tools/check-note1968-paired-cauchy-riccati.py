#!/usr/bin/env python3
"""Checks Note 1968's paired Cauchy-resolvent Riccati identities."""

from fractions import Fraction
from math import comb, factorial, sqrt

import numpy as np


def weights(N, last):
    L, A = 59 * N, 66 * N + 1
    return [
        Fraction(factorial(A - k - 1), factorial(A - 1))
        * Fraction(2 * L, 2 * L - k)
        for k in range(last + 1)
    ]


def lagrange(m, k, j):
    return (-1) ** (m - 1 - j) * comb(k, j) * comb(k - j - 1, m - 1 - j)


def inverse(matrix):
    n = len(matrix)
    a = [matrix[i][:] + [Fraction(i == j) for j in range(n)]
         for i in range(n)]
    for col in range(n):
        pivot = next(row for row in range(col, n) if a[row][col])
        a[col], a[pivot] = a[pivot], a[col]
        value = a[col][col]
        a[col] = [x / value for x in a[col]]
        for row in range(n):
            if row != col:
                value = a[row][col]
                a[row] = [a[row][j] - value * a[col][j]
                          for j in range(2 * n)]
    return [row[n:] for row in a]


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def add(a, b, sign=1):
    return [[a[i][j] + sign * b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def det2(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def determinant(a):
    if not a:
        return Fraction(1)
    work = [row[:] for row in a]
    answer = Fraction(1)
    for col in range(len(work)):
        pivot = next(row for row in range(col, len(work)) if work[row][col])
        if pivot != col:
            work[col], work[pivot] = work[pivot], work[col]
            answer = -answer
        value = work[col][col]
        answer *= value
        for row in range(col + 1, len(work)):
            ratio = work[row][col] / value
            for j in range(col + 1, len(work)):
                work[row][j] -= ratio * work[col][j]
    return answer


def kernel_block(left, gram_inv, right):
    return matmul(transpose(left), matmul(gram_inv, right))


def exact_riccati_checks():
    for N in (1, 2):
        M = 59 * N - 1
        rho = weights(N, M)
        for m in range(1, 4 * N + 1):
            gram = [[Fraction(((-1) ** i) * rho[i] * (i == j))
                     for j in range(m)] for i in range(m)]
            pair_count = min(5, (M - m + 1) // 2)
            for r in range(pair_count):
                K = m + 2 * r
                inv = inverse(gram)
                U = [[Fraction(lagrange(m, K + a, j)) for a in range(2)]
                     for j in range(m)]
                V = [[Fraction(lagrange(m, K + 2 + a, j)) for a in range(2)]
                     for j in range(m)]
                X = kernel_block(U, inv, U)
                B = kernel_block(U, inv, V)
                D = kernel_block(V, inv, V)
                C = [[Fraction(((-1) ** K) * rho[K]), Fraction(0)],
                     [Fraction(0), Fraction(((-1) ** (K + 1)) * rho[K + 1])]]
                Cinv = [[1 / C[0][0], Fraction(0)],
                        [Fraction(0), 1 / C[1][1]]]
                S = add(Cinv, X)
                phi = det2(add([[Fraction(1), Fraction(0)],
                                [Fraction(0), Fraction(1)]], matmul(C, X)))
                assert phi > 0 and det2(S) < 0

                update = matmul(matmul(U, C), transpose(U))
                next_gram = add(gram, update)
                next_inv = inverse(next_gram)
                direct_next_X = kernel_block(V, next_inv, V)
                riccati_next_X = add(D, matmul(matmul(transpose(B), inverse(S)), B), -1)
                assert direct_next_X == riccati_next_X

                # Woodbury identity itself.
                correction = matmul(matmul(matmul(matmul(inv, U), inverse(S)),
                                            transpose(U)), inv)
                assert next_inv == add(inv, correction, -1)

                # Cauchy form and consecutive-row displacement.
                for j in range(m):
                    cauchy = (Fraction((-1) ** (m - 1 - j) * m
                                       * comb(K, m) * comb(m - 1, j), K - j))
                    assert U[j][0] == cauchy
                    ratio = Fraction(K + 1, K + 1 - m) * Fraction(K - j, K + 1 - j)
                    assert U[j][1] == ratio * U[j][0]
                gram = next_gram
    print("exact pair Riccati identities passed for N=1,2")


def complementary_hankel_checks():
    rho = weights(1, 12)
    for K in range(2, 11):
        n = K - 1
        full_delta = Fraction(1)
        for j in range(1, K):
            full_delta *= factorial(j)
        total_weight = Fraction(1)
        for k in range(K):
            total_weight *= (-1) ** k * rho[k]
        for m in range(1, K + 1):
            d = K - m
            moments = [sum((-1) ** k * rho[k] * k ** q for k in range(K))
                       for q in range(2 * m - 1)]
            direct = determinant([[moments[i + j] for j in range(m)]
                                  for i in range(m)])
            nu = [sum(Fraction((-1) ** k * comb(n, k) ** 2, 1)
                      / rho[k] * k ** q for k in range(K))
                  for q in range(max(1, 2 * d - 1))]
            complementary = determinant([[nu[i + j] for j in range(d)]
                                         for i in range(d)])
            constant = full_delta ** 2 * total_weight / factorial(n) ** (2 * d)
            assert direct == constant * complementary

    coefficients = [Fraction(1), Fraction(-5), Fraction(33, 4),
                    Fraction(-5), Fraction(1)]
    moment = [sum(coefficients[k] * k ** q for k in range(5))
              for q in range(7)]
    assert determinant([[moment[i + j] for j in range(2)]
                        for i in range(2)]) == Fraction(-1, 2)
    assert determinant([[moment[i + j] for j in range(4)]
                        for i in range(4)]) == -1080
    print("complementary Hankel identity and positive-root counterexample passed")


def numerical_full_pair_scan():
    minimum = (float("inf"), None)
    for N in range(1, 9):
        L, s, M = 59 * N, 7 * N, 59 * N - 1
        rho = np.ones(M + 1)
        for k in range(M):
            rho[k + 1] = (rho[k] * (2 * L - k)
                          / ((L + s - k) * (2 * L - k - 1)))
        for m in range(1, 4 * N + 1):
            # Positive diagonal scaling turns the initial Gram matrix into J_0.
            gram_inv = np.diag([(-1.0) ** j for j in range(m)])
            pending = None
            for k in range(m, M + 1):
                z = np.array([lagrange(m, k, j) * sqrt(rho[k] / rho[j])
                              for j in range(m)])
                # Work in the positively scaled Lagrange coordinates.
                u = gram_inv @ z
                scalar = 1 + (-1.0) ** k * (z @ u)
                gram_inv -= ((-1.0) ** k) * np.outer(u, u) / scalar
                if pending is None:
                    pending = scalar
                else:
                    phi = pending * scalar
                    if phi < minimum[0]:
                        minimum = (phi, (N, m, k - 1))
                    assert phi > 1e-8
                    pending = None
    print("N<=8 full pair scan minimum Phi %.12g at %s" % minimum)


if __name__ == "__main__":
    exact_riccati_checks()
    complementary_hankel_checks()
    numerical_full_pair_scan()
    print("Note 1968 paired Cauchy Riccati checks: PASS")
