from itertools import combinations

import sympy as sp


x = sp.symbols("x")


def translation(n, value):
    return sp.Matrix([
        [value ** (j - i) / sp.factorial(j - i) if j >= i else 0 for j in range(n)]
        for i in range(n)
    ])


def exp_minus(n):
    return sp.Matrix([
        [(-1) ** (i - j) * sp.binomial(i, j) if i >= j else 0 for j in range(n)]
        for i in range(n)
    ])


def quotient_pade(r, value):
    n = 2 * r
    A = translation(n, value)
    S = A * exp_minus(n)
    return (A * S.inv())[:r, r:]


def lowest_term(poly):
    terms = [(monom[0], coeff) for monom, coeff in sp.Poly(sp.expand(poly), x).terms()]
    return min(terms, key=lambda item: item[0])


# Full formal order and sign law in symbolic small ranks.
for r in range(1, 5):
    P = quotient_pade(r, x)
    for k in range(1, r + 1):
        for I in combinations(range(r), k):
            for J in combinations(range(r), k):
                minor = sp.cancel(P.extract(I, J).det())
                assert minor != 0
                order, coefficient = lowest_term(minor)
                expected = sum(2 * r - i for i in I) + k * (k - 1) // 2
                assert order == expected
                assert sp.sign(coefficient) == (-1) ** k


# Exact rational verification of the polynomial chamber in larger ranks.
for r in range(1, 8):
    P = quotient_pade(r, sp.Rational(1, 2 * r))
    for k in range(1, r + 1):
        for I in combinations(range(r), k):
            for J in combinations(range(r), k):
                assert sp.sign(P.extract(I, J).det()) == (-1) ** k


# The associated pivot kernel itself is strictly sign regular.
for r in range(1, 9):
    C = sp.Matrix([
        [-sp.factorial(m) / (sp.factorial(r + m - j) * sp.factorial(r + j)) for j in range(r)]
        for m in range(r)
    ])
    for k in range(1, r + 1):
        for I in combinations(range(r), k):
            for J in combinations(range(r), k):
                assert sp.sign(C.extract(I, J).det()) == (-1) ** k


print("quotient Pade sign-regular chamber checks: passed")
