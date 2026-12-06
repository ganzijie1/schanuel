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
    return (A * (A * exp_minus(n)).inv())[:r, r:]


# Exact coefficient checks where symbolic expansion is inexpensive.
for r in range(1, 5):
    P = quotient_pade(r, x)
    bound = sp.Integer(1024) * r**14
    for k in range(1, r + 1):
        for I in combinations(range(r), k):
            order = sum(2 * r - i for i in I) + k * (k - 1) // 2
            for J in combinations(range(r), k):
                raw = sp.Poly(sp.cancel(P.extract(I, J).det() / x**order), x)
                constant = raw.nth(0)
                assert sp.sign(constant) == (-1) ** k
                normalized = sp.Poly(sp.expand(raw.as_expr() / constant), x)
                assert normalized.nth(0) == 1
                for degree in range(1, normalized.degree() + 1):
                    assert abs(normalized.nth(degree)) <= bound**degree


# Every minor has the predicted sign at the proved rational chamber point.
for r in range(1, 7):
    value = sp.Rational(1, 4096 * r**14)
    P = quotient_pade(r, value)
    for k in range(1, r + 1):
        for I in combinations(range(r), k):
            for J in combinations(range(r), k):
                assert sp.sign(P.extract(I, J).det()) == (-1) ** k


print("crude Schur majorant polynomial chamber for quotient Pade minors: passed")
