"""Checks for the all-rank paired full-staircase determinant lemma."""
import math
import sympy as sp


def superfactorial(r):
    return math.prod(math.factorial(j) for j in range(1, r))


# The two subset-sum bounds and the extreme binomial/factorial minors.
for s in range(1, 13):
    n = 2 * s
    low = sum(range(s))
    high = sum(range(s, n))
    assert high - low == s * s

    pascal_extreme = sp.Matrix([
        [sp.binomial(s + i, j) for j in range(s)] for i in range(s)
    ])
    assert pascal_extreme.det() == 1

    confluent = sp.Matrix([
        [sp.Rational(1, math.factorial(s + j - i)) for j in range(s)]
        for i in range(s)
    ])
    expected = sp.Rational(superfactorial(s) ** 2, superfactorial(n))
    assert abs(confluent.det()) == expected


# Direct polynomial and scaling checks in small ranks.
x, t = sp.symbols("x t")
for s in range(1, 5):
    n = 2 * s

    def evaluation(point):
        return sp.Matrix([
            [
                point ** (j - i) / sp.factorial(j - i) if j >= i else 0
                for j in range(n)
            ]
            for i in range(s)
        ])

    def multiplier(parameter):
        return sp.Matrix([
            [
                (-parameter) ** (i - j) * sp.binomial(i, j) if i >= j else 0
                for j in range(n)
            ]
            for i in range(n)
        ])

    A1 = evaluation(sp.Integer(1))
    ft = sp.factor(A1.col_join(A1 * multiplier(t)).det())
    constant = sp.Rational(superfactorial(s) ** 4, superfactorial(n) ** 2)
    ft_poly = sp.Poly(ft, t)
    assert ft_poly.monoms() == [(s * s,)]
    assert abs(ft_poly.LC()) == constant

    Ax = evaluation(x)
    paired_x = sp.factor(Ax.col_join(Ax * multiplier(sp.Integer(1))).det())
    paired_poly = sp.Poly(paired_x, x)
    assert paired_poly.monoms() == [(2 * s * s,)]
    assert abs(paired_poly.LC()) == constant

print("paired full-staircase determinant all-rank lemma: passed")
