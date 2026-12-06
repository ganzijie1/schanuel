#!/usr/bin/env python3
"""Exact checks for Note 1973's generalized-Hahn and d=4 reductions."""

from fractions import Fraction
from itertools import combinations
from math import comb

import sympy as sp


def falling(x, k):
    answer = 1
    for j in range(k):
        answer *= x - j
    return answer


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


def check_pearson_ratio():
    for n in range(3, 10):
        for x in range(n, n + 4):
            for B in range(n + 1, n + 5):
                weights = [Fraction((-1) ** k * comb(n, k) ** 2
                                    * falling(x, k) * (B - k), B)
                           for k in range(n + 1)]
                for k in range(n):
                    ratio = -Fraction((n - k) ** 2 * (x - k) * (B - k - 1),
                                      (k + 1) ** 2 * (B - k))
                    assert weights[k + 1] == ratio * weights[k]


def check_falling_basis_gram():
    for n, x, B, d in [(4, 7, 9, 4), (6, 8, 11, 4), (8, 13, 17, 5)]:
        a = [Fraction((-1) ** k * comb(n, k) ** 2 * falling(x, k) * (B - k), B)
             for k in range(n + 1)]
        ordinary = [[sum(a[k] * k ** (i + j) for k in range(n + 1))
                     for j in range(d)] for i in range(d)]
        factorial_gram = [[sum(a[k] * falling(k, i) * falling(k, j)
                               for k in range(n + 1))
                           for j in range(d)] for i in range(d)]
        assert determinant(ordinary) == determinant(factorial_gram)


def scaled_h4_symbolic(n, u, v):
    """Return B^4 H_4 directly from the four-particle Andreief sum."""
    x, B = n + u, n + v
    total = 0
    for nodes in combinations(range(n + 1), 4):
        delta = 1
        term = 1
        for i, p in enumerate(nodes):
            for q in nodes[i + 1:]:
                delta *= q - p
        for k in nodes:
            term *= ((-1) ** k * comb(n, k) ** 2
                     * sp.prod(x - j for j in range(k)) * (B - k))
        total += delta ** 2 * term
    return sp.expand(total)


def normalized_r(n, u, v):
    x = n + u
    scale = n ** 6 * (n - 1) ** 4 * (n - 2) ** 2 * x ** 3 * (x - 1) ** 2 * (x - 2)
    return sp.expand(sp.cancel(scaled_h4_symbolic(n, u, v) / scale))


def convolve(left, right):
    answer = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        if x:
            for j, y in enumerate(right):
                answer[i + j] += x * y
    return answer


def shifted_compound_coefficients(n, d):
    """Coefficients of (-1)^(d/2) B^d H_d at x=n+u, B=n+v."""
    falling_polynomials = []
    for k in range(n + 1):
        polynomial = [1]
        for j in range(k):
            polynomial = convolve(polynomial, [n - j, 1])
        falling_polynomials.append(polynomial)

    answer = [[0] * (d + 1) for _ in range(d * n + 1)]
    for nodes in combinations(range(n + 1), d):
        scalar = (-1) ** (d // 2 + sum(nodes))
        for k in nodes:
            scalar *= comb(n, k) ** 2
        for i, p in enumerate(nodes):
            for q in nodes[i + 1:]:
                scalar *= (q - p) ** 2

        u_polynomial = [1]
        v_polynomial = [1]
        for k in nodes:
            u_polynomial = convolve(u_polynomial, falling_polynomials[k])
            v_polynomial = convolve(v_polynomial, [n - k, 1])
        for i, x_coefficient in enumerate(u_polynomial):
            if x_coefficient:
                for j, v_coefficient in enumerate(v_polynomial):
                    answer[i][j] += scalar * x_coefficient * v_coefficient
    return answer


def divide_polynomials_exact(numerator, denominator):
    """Exact ascending-coefficient polynomial division with zero remainder."""
    remainder = numerator[:]
    while remainder and remainder[-1] == 0:
        remainder.pop()
    quotient = [0] * (len(remainder) - len(denominator) + 1)
    for degree in range(len(quotient) - 1, -1, -1):
        leading = remainder[degree + len(denominator) - 1]
        assert leading % denominator[-1] == 0
        coefficient = leading // denominator[-1]
        quotient[degree] = coefficient
        for j, value in enumerate(denominator):
            remainder[degree + j] -= coefficient * value
    assert not any(remainder)
    return quotient


def normalized_r_coefficients_fast(n):
    """Integer coefficient table of R_n, avoiding a large symbolic expansion."""
    raw = shifted_compound_coefficients(n, 4)
    denominator = [1]
    for constant in [n, n, n, n - 1, n - 1, n - 2]:
        denominator = convolve(denominator, [constant, 1])
    scalar = n ** 6 * (n - 1) ** 4 * (n - 2) ** 2
    denominator = [scalar * value for value in denominator]
    columns = []
    for v_degree in range(5):
        columns.append(divide_polynomials_exact(
            [row[v_degree] for row in raw], denominator))
    return columns


def check_d4_positive_coefficients():
    u, v = sp.symbols("u v")
    previous = None
    expected_raw_terms = {3: 28, 4: 51, 5: 71, 6: 91, 7: 111}
    for n in range(3, 8):
        raw = sp.Poly(scaled_h4_symbolic(n, u, v), u, v)
        assert len(raw.terms()) == expected_raw_terms[n]
        assert all(coefficient > 0 for _, coefficient in raw.terms())

        current = sp.Poly(normalized_r(n, u, v), u, v)
        assert current.degree(u) == 4 * (n - 3)
        assert current.degree(v) == 4
        assert all(coefficient > 0 for _, coefficient in current.terms())
        leading_u = sp.Poly(current.as_expr(), u).LC()
        assert sp.expand(leading_u - v * (v + 1) * (v + 2) * (v + 3)) == 0
        if previous is not None:
            difference = sp.Poly(current.as_expr() - previous.as_expr(), u, v)
            assert all(coefficient >= 0 for _, coefficient in difference.terms())
        previous = current

    r4 = normalized_r(4, u, v)
    certificate = (24
        + 2 * (3*u**4 + 26*u**3 + 87*u**2 + 112*u + 73) * v
        + (11*u**4 + 96*u**3 + 320*u**2 + 427*u + 227) * v**2
        + (6*u**4 + 53*u**3 + 176*u**2 + 238*u + 119) * v**3
        + (u**4 + 9*u**3 + 30*u**2 + 41*u + 20) * v**4)
    assert sp.expand(r4 - certificate) == 0

    # Normalization itself leaves the coefficient cone at n=15; its first
    # difference fails there as well.
    r14 = normalized_r_coefficients_fast(14)
    r15 = normalized_r_coefficients_fast(15)
    assert r15[1][42] == -42341222088
    assert r15[1][42] - r14[1][42] == -42341306832


def check_even_compound_coefficient_cone():
    ranges = {4: (4, 15), 6: (6, 13), 8: (8, 11), 10: (10, 11)}
    for d, (first_n, last_n) in ranges.items():
        for n in range(first_n, last_n + 1):
            coefficients = shifted_compound_coefficients(n, d)
            nonzero = [value for row in coefficients for value in row if value]
            assert nonzero
            assert min(nonzero) > 0

    # d=2 has the correct value sign but does not lie in this coefficient cone.
    d2 = shifted_compound_coefficients(4, 2)
    assert d2[5][1] == -320

    # The raw d=4 cone itself first fails late: n=21 has exactly these
    # two negative coefficients (all nonzero coefficients through n=20
    # were positive in the independent scan).
    d4_n21 = shifted_compound_coefficients(21, 4)
    assert d4_n21[71][1] == -821565965071443452942390400000
    assert d4_n21[72][1] == -23850877995559037016236160000
    negative = [value for row in d4_n21 for value in row if value < 0]
    assert len(negative) == 2


def audit():
    check_pearson_ratio()
    check_falling_basis_gram()
    check_d4_positive_coefficients()
    check_even_compound_coefficient_cone()


if __name__ == "__main__":
    audit()
    print("Note 1973 generalized-Hahn d=4 audit: PASS")
