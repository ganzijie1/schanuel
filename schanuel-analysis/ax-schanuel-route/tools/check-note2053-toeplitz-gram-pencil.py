#!/usr/bin/env python3
"""Exact checks for Note 2053's Toeplitz--Gram reduction."""

from fractions import Fraction
from itertools import combinations
from math import factorial, gcd

from flint import fmpq_mat, fmpq_poly, fmpz_mat


def series_e(limit: int):
    """Coefficients of exp(z/(1-z)), by E' = E/(1-z)^2."""
    values = [Fraction(0) for _ in range(limit)]
    values[0] = Fraction(1)
    for n in range(limit - 1):
        # (n+1)e_(n+1) = sum_(j=0)^n (n-j+1)e_j.
        values[n + 1] = sum(
            Fraction(n - j + 1) * values[j] for j in range(n + 1)
        ) / Fraction(n + 1)
    return values


def matmul(left, right):
    rows, middle, cols = len(left), len(right), len(right[0])
    return [[sum(left[i][k] * right[k][j] for k in range(middle))
             for j in range(cols)] for i in range(rows)]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def determinant_polynomial(a, b):
    """Interpolate det(S A-B) in the Newton basis."""
    n = len(a)
    vals = []
    for point in range(n + 1):
        vals.append(int(fmpz_mat([
            [point * a[i][j] - b[i][j] for j in range(n)]
            for i in range(n)
        ]).det()))
    starts, layer = [], vals
    while layer:
        starts.append(layer[0])
        layer = [layer[j + 1] - layer[j] for j in range(len(layer) - 1)]
    x = fmpq_poly([0, 1])
    choose = fmpq_poly([1])
    answer = fmpq_poly([])
    for k, value in enumerate(starts):
        if k:
            choose = choose * (x - (k - 1)) / k
        answer += value * choose
    assert all(value.q == 1 for value in answer.coeffs())
    return [int(value.p) for value in answer.coeffs()]


def minor(matrix, rows, columns):
    if not rows:
        return Fraction(1)
    block = fmpq_mat([
        [f"{matrix[i][j].numerator}/{matrix[i][j].denominator}"
         for j in columns] for i in rows
    ])
    value = block.det()
    return Fraction(int(value.p), int(value.q))


def main():
    coeffs = series_e(10)
    expected_first = [Fraction(1), Fraction(1), Fraction(3, 2),
                      Fraction(13, 6), Fraction(73, 24),
                      Fraction(501, 120)]
    assert coeffs[:6] == expected_first
    assert all((coeffs[r] * factorial(r)).denominator == 1
               for r in range(10))

    for n in range(1, 11):
        e = [[coeffs[j - i] if j >= i else Fraction(0)
              for j in range(n)] for i in range(n)]
        rdiag = [factorial(j) for j in range(n)]
        u = [[Fraction(rdiag[j], rdiag[i]) * e[i][j]
              for j in range(n)] for i in range(n)]
        assert all(value.denominator == 1 for row in u for value in row)

        d = [[rdiag[i] ** 2 if i == j else 0 for j in range(n)]
             for i in range(n)]
        a_laguerre = matmul(transpose(u), matmul(d, u))
        toeplitz_gram = matmul(transpose(e), e)
        rhs = [[Fraction(rdiag[i] * rdiag[j]) * toeplitz_gram[i][j]
                for j in range(n)] for i in range(n)]
        assert a_laguerre == rhs
        assert all(value.denominator == 1
                   for row in a_laguerre for value in row)

        a_int = [[int(value) for value in row] for row in a_laguerre]
        delta = determinant_polynomial(a_int, d)
        content = 0
        for value in delta:
            content = gcd(content, abs(value))
        predicted = 1
        factorial_det = 1
        for j in range(n):
            predicted *= factorial(j // 2) ** 2
            factorial_det *= factorial(j) ** 2
        assert content == predicted
        assert delta[0] == (-1) ** n * factorial_det
        assert delta[-1] == factorial_det
        assert all(value % predicted == 0 for value in delta)

        # Directly audit Delta/F = det(S E^t E-I) at N+1 integer points.
        gram_q = fmpq_mat([
            [f"{value.numerator}/{value.denominator}" for value in row]
            for row in toeplitz_gram
        ])
        identity_q = fmpq_mat([[1 if i == j else 0
                               for j in range(n)] for i in range(n)])
        for point in range(n + 1):
            lhs = sum(Fraction(delta[k]) * point ** k
                      for k in range(len(delta)))
            determinant = (point * gram_q - identity_q).det()
            rhs_value = Fraction(int(determinant.p), int(determinant.q))
            assert lhs == factorial_det * rhs_value

        if n <= 6:
            for k in range(n + 1):
                square_sum = Fraction(0)
                for rows in combinations(range(n), k):
                    for columns in combinations(range(n), k):
                        square_sum += minor(e, rows, columns) ** 2
                coefficient = Fraction(delta[k], factorial_det)
                assert coefficient == (-1) ** (n - k) * square_sum

    print("PASS: Note 2053 Toeplitz--Gram pencil identities through N=10")


if __name__ == "__main__":
    main()
