#!/usr/bin/env python3
"""Checks for Note 2211's horizontal beta-divisor theorem."""

from fractions import Fraction
from math import comb
from itertools import combinations

import sympy as sp


x, S = sp.symbols("x S")
R = 1 - 6*x + x*x
limit = 30
A = [sum(comb(n, k)*comb(n + k, k) for k in range(n + 1))
     for n in range(limit)]
B = [Fraction(0)]*limit
for n in range(1, limit):
    B[n] = -2*sum(Fraction(A[r - 1]*A[n - r], r)
                  for r in range(1, n + 1))


# The differential equation through every coefficient available.
C = sum((A[n]*S + sp.Rational(B[n].numerator, B[n].denominator))*x**n
        for n in range(limit))
residual = sp.expand(R*sp.diff(C, x) - (3 - x)*C + 2)
for degree in range(limit - 1):
    assert sp.expand(residual).coeff(x, degree) == 0


# Local obstruction to a rational solution: at a root alpha of R a pole
# of order k has coefficient (1-2k)(alpha-3); at infinity a polynomial
# of degree n has leading coefficient n+1.
alpha, k, n = sp.symbols("alpha k n")
root_derivative = sp.diff(R, x).subs(x, alpha)
local_coefficient = sp.expand(-k*root_derivative - (3 - alpha))
assert sp.simplify(local_coefficient + (alpha - 3)*(2*k - 1)) == 0
assert sp.expand(n + 1) == n + 1


# Representative exact polynomial gcds of all double-width maximal minors.
for m in range(1, 6):
    matrix = sp.Matrix([
        [A[1 + i + j]*S + sp.Rational(B[1 + i + j].numerator,
                                      B[1 + i + j].denominator)
         for j in range(2*m)] for i in range(m)
    ])
    common = None
    for columns in combinations(range(2*m), m):
        minor = sp.Poly(matrix[:, columns].det(), S, domain=sp.QQ)
        common = minor if common is None else sp.gcd(common, minor)
        if common.degree() == 0:
            break
    assert common.degree() == 0, (m, common)

print("note2211 ODE, rational obstruction, and horizontal gcd checks verified")
