"""Exact finite verification of the paired full-staircase determinant formula."""
import math
import sympy as sp


def superfactorial(r):
    return math.prod(math.factorial(j) for j in range(1, r))


for n in range(4, 18, 2):
    s = n // 2
    matrix_rows = []
    for k in range(s):
        A = [sp.Rational(1, math.factorial(j - k)) if j >= k else 0 for j in range(n)]
        matrix_rows.append(A)
        B = []
        for j in range(n):
            value = 0
            for derivative_order in range(k + 1):
                for degree in range(max(j, derivative_order), n):
                    transformed = (-1) ** (degree - j) * sp.binomial(degree, j)
                    value += sp.binomial(k, derivative_order) * transformed / math.factorial(degree - derivative_order)
            B.append(sp.factor(value))
        matrix_rows.append(B)
    determinant = sp.factor(sp.Matrix(matrix_rows).det(method="domain-ge"))
    expected = sp.Rational(superfactorial(s) ** 4, superfactorial(n) ** 2)
    assert abs(determinant) == expected

print("paired Pade determinant formula holds in all checked even ranks: passed")
