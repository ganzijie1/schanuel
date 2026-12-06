#!/usr/bin/env python3
"""Exact finite audits for Note 1880; the all-D packet bound is open."""

from math import comb

import sympy as sp


x = sp.symbols("x")


def v2(q):
    q = sp.Rational(q)
    a, b, out = abs(int(q.p)), int(q.q), 0
    if not a:
        return 10**9
    while a % 2 == 0:
        a //= 2
        out += 1
    while b % 2 == 0:
        b //= 2
        out -= 1
    return out


def derivative_data(size, parameter):
    a = [sp.Integer(0)] * size
    for n in range(size - 1):
        a[n + 1] = sp.expand((-1) ** n + parameter * sum(
            comb(n, q) * (-1) ** (n - q) * a[q]
            for q in range(n + 1)))
    b = [sp.expand(sum(comb(n, q) * a[q] * a[n - q]
                       for q in range(n + 1))) for n in range(size)]
    return a, b


def mixed_matrix(D, k, parameter):
    size = 2 * D + k
    a, b = derivative_data(size, parameter)

    def entry(n, column):
        if column < D:
            return int(n == column)
        if column < 2 * D:
            j = column - D
            return 0 if n < j else comb(n, j) * a[n - j]
        j = column - 2 * D
        return 0 if n < j else sp.expand(
            sp.Rational(1, 2) * comb(n, j) * b[n - j]
        )

    return sp.Matrix(size, size, entry)


def tail_and_pascal(D, k, parameter):
    matrix = mixed_matrix(D, k, parameter)
    tail = matrix[D:, D:]
    A = tail[:D, :D]
    B = tail[:D, D:]
    C = tail[D:, :D]
    E = tail[D:, D:]
    T = E - C * A.inv() * B
    return matrix, A, T


def main():
    for D in range(1, 6):
        for k in range(1, D + 1):
            matrix, A, T = tail_and_pascal(D, k, x)
            expression = sp.expand(matrix.det(method="domain-ge"))
            determinant = sp.Poly(expression, x)
            # The Schur identity is a universal block-determinant theorem.
            # Audit it symbolically in the small range where rational-function
            # cancellation stays cheap, and numerically at x=2 below for all D.
            if D <= 3:
                assert sp.cancel(expression - A.det() * T.det()) == 0
            assert determinant.degree() <= (D - 1) * (D + 2 * k)

            base = determinant.eval(0)
            target = k * (D - 1)
            assert v2(base) == target
            assert abs(int(base)) == 2**target

            for (power,), coefficient in determinant.terms():
                if 0 < power <= target:
                    assert v2(coefficient) >= target - power + 1

            actual = mixed_matrix(D, k, 2)
            _, actual_A, actual_T = tail_and_pascal(D, k, 2)
            assert int(actual_A.det()) % 2 == 1
            assert actual.det() == actual_A.det() * actual_T.det()

    print("PASS: Note 1880 imbalanced tau flags through D=5")


if __name__ == "__main__":
    main()
