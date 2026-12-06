#!/usr/bin/env python3
"""Exact checks for Note 1980's Gross--Richards/Andreief reduction."""

import importlib.util
from fractions import Fraction
from math import factorial, prod
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


DEFECT = load("defect", "check-note1978-defect-schur-hypergeometric.py")
BETA_NO_GO = load("beta_no_go", "check-note1979-beta-integrand-no-go.py")


def determinant(matrix):
    matrix = [[Fraction(value) for value in row] for row in matrix]
    answer = Fraction(1)
    for column in range(len(matrix)):
        pivot = next(row for row in range(column, len(matrix))
                     if matrix[row][column])
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            answer = -answer
        value = matrix[column][column]
        answer *= value
        for j in range(column, len(matrix)):
            matrix[column][j] /= value
        for row in range(column + 1, len(matrix)):
            multiplier = matrix[row][column]
            for j in range(column, len(matrix)):
                matrix[row][j] -= multiplier * matrix[column][j]
    return answer


def beta_integer(a, b):
    return Fraction(factorial(a - 1) * factorial(b - 1),
                    factorial(a + b - 1))


def scalar_weight(n, D, ell):
    return Fraction(
        DEFECT.rising(-n, ell) ** 2 * DEFECT.rising(D + 1, ell),
        factorial(ell) * DEFECT.rising(1, ell) ** 2
        * DEFECT.rising(D, ell))


def gross_richards_constant(n, D, d):
    return prod(Fraction(
        factorial(r) ** 2 * DEFECT.rising(D, r),
        DEFECT.rising(-n, r) ** 2 * DEFECT.rising(D + 1, r))
                for r in range(d))


def g_value(n, D, derivative_order, z):
    return sum((scalar_weight(n, D, ell)
                * DEFECT.falling(ell, derivative_order) * z ** ell
                for ell in range(n + 1)), Fraction(0))


def gross_richards_kernel(n, D, eigenvalues):
    d = len(eigenvalues)
    z = [-value for value in eigenvalues]
    numerator = determinant([
        [g_value(n, D, j, value) for j in range(d)] for value in z])
    denominator = DEFECT.vandermonde(z)
    return gross_richards_constant(n, D, d) * numerator / denominator


def confluent_kernel(n, D, d, t):
    # d^i/dz^i of g_j(z)=sum ell^fall(j) w_ell z^ell.
    matrix = []
    z = -t
    for i in range(d):
        row = []
        for j in range(d):
            derivative = sum((scalar_weight(n, D, ell)
                              * DEFECT.falling(ell, j)
                              * DEFECT.falling(ell, i)
                              * z ** (ell - i)
                              for ell in range(i, n + 1)), Fraction(0))
            row.append(derivative / factorial(i))
        matrix.append(row)
    return gross_richards_constant(n, D, d) * determinant(matrix)


def schur_scalar_kernel(n, D, d, t):
    m = n - d + 1
    answer = Fraction(0)
    for partition in DEFECT.partitions_in_rectangle(d, m):
        coefficient = Fraction(
            DEFECT.generalized_pochhammer(-m, partition) ** 2
            * DEFECT.generalized_pochhammer(D + d, partition),
            DEFECT.generalized_pochhammer(d, partition) ** 2
            * DEFECT.generalized_pochhammer(D + d - 1, partition))
        degree = sum(partition)
        answer += (coefficient * (-t) ** degree
                   * DEFECT.schur_dimension(partition, d)
                   / DEFECT.hook_product(partition))
    return answer


def andreief_ratio(n, K, B, d):
    D = B - n
    q = K - n - d
    integral = [[sum((scalar_weight(n, D, ell) * (-1) ** ell
                      * DEFECT.falling(ell, j)
                      * beta_integer(i + ell + 1, q + 1)
                      for ell in range(n + 1)), Fraction(0))
                 for j in range(d)] for i in range(d)]
    beta_moments = [[beta_integer(i + j + 1, q + 1)
                     for j in range(d)] for i in range(d)]
    orientation = (-1) ** (d * (d - 1) // 2)
    return (orientation * gross_richards_constant(n, D, d)
            * determinant(integral) / determinant(beta_moments))


def check_gross_richards_distinct_and_confluent():
    tests = [
        (5, 23, [Fraction(1, 7), Fraction(2, 5)]),
        (6, 41, [Fraction(1, 9), Fraction(1, 3), Fraction(4, 5)]),
        (8, 228, [Fraction(31, 50), Fraction(12, 25),
                  Fraction(23, 25), Fraction(1, 50)]),
    ]
    for n, D, eigenvalues in tests:
        m = n - len(eigenvalues) + 1
        expected = BETA_NO_GO.kernel(m, D, eigenvalues)
        assert gross_richards_kernel(n, D, eigenvalues) == expected

    for n, D, d, t in [(5, 17, 2, Fraction(1, 3)),
                        (6, 29, 3, Fraction(2, 5)),
                        (8, 228, 4, Fraction(3, 7))]:
        assert confluent_kernel(n, D, d, t) == schur_scalar_kernel(
            n, D, d, t)


def check_andreief_average():
    for n, d, K, B in [(5, 2, 20, 30), (6, 3, 30, 50),
                        (7, 4, 40, 60), (8, 4, 132, 236)]:
        expected = sum((DEFECT.defect_term(n, K, B, d, partition)
                        for partition in DEFECT.partitions_in_rectangle(
                            d, n - d + 1)), Fraction(0))
        assert andreief_ratio(n, K, B, d) == expected


def check_no_chebyshev_sign():
    eigenvalues = [Fraction(31, 50), Fraction(12, 25),
                   Fraction(23, 25), Fraction(1, 50)]
    assert gross_richards_kernel(8, 228, eigenvalues) < 0
    assert confluent_kernel(8, 228, 4, Fraction(1, 100)) > 0


def theta_hankel_on_actual_ray(N):
    n, K, B, d = 4 * N, 66 * N, 118 * N, 4
    A, D = K - n + 1, B - n
    weights = [Fraction(((-1) ** r * factorial(n) ** 2 * (D + r)),
                        (factorial(r) ** 2 * factorial(n - r) ** 2
                         * D * DEFECT.rising(A, r)))
               for r in range(n + 1)]
    moments = [sum(weights[r] * r ** order for r in range(n + 1))
               for order in range(7)]
    theta_hankel = determinant([
        [moments[i + j] for j in range(d)] for i in range(d)])
    ground = DEFECT.vandermonde(range(d)) ** 2 * prod(weights[:d])
    return theta_hankel, ground


def check_theta_hankel_equivalence_and_parameters():
    for N in range(1, 4):
        n, K, B, d = 4 * N, 66 * N, 118 * N, 4
        q = K - n - d
        assert q == 62 * N - 4 and q > -1
        assert B - n == 114 * N
        theta_hankel, ground = theta_hankel_on_actual_ray(N)
        assert ground > 0
        assert theta_hankel / ground == andreief_ratio(n, K, B, d)
        assert gross_richards_constant(n, B - n, d) > 0
        beta_moments = [[beta_integer(i + j + 1, q + 1)
                         for j in range(d)] for i in range(d)]
        assert determinant(beta_moments) > 0


def audit():
    check_gross_richards_distinct_and_confluent()
    check_andreief_average()
    check_no_chebyshev_sign()
    check_theta_hankel_equivalence_and_parameters()


if __name__ == "__main__":
    audit()
    print("Note 1982 Gross--Richards/Andreief audit: PASS")
