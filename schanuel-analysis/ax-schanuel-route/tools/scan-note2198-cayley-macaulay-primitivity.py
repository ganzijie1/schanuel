#!/usr/bin/env python3
"""Primitive Cayley numerators and finite Macaulay divisors for Note 2198."""

from itertools import combinations
from math import gcd, lcm

import sympy as sp


E, X, Y = sp.symbols("E X Y")


def content(poly, variables):
    coefficients = sp.Poly(poly, *variables).coeffs()
    value = 0
    for coefficient in coefficients:
        value = gcd(value, abs(int(coefficient)))
    return value


def cayley_numerator(N):
    odd_lcm = 1
    for k in range(N):
        odd_lcm = lcm(odd_lcm, 2*k + 1)
    polynomial = sum(
        2*(odd_lcm // (2*k + 1))*(E - 1)**(2*k + 1)
        * (E + 1)**(2*N - 2*k - 2)
        for k in range(N)
    )
    return odd_lcm, sp.Poly(sp.expand(polynomial), E)


for N in range(1, 6):
    odd_lcm, C = cayley_numerator(N)
    c = content(C.as_expr(), (E,))
    C0 = sp.expand(C.as_expr()/c)
    assert content(C0, (E,)) == 1
    print("N", N, "odd_lcm", odd_lcm, "raw_content", c,
          "degree", sp.degree(C0, E))

    for Q, p in ((2, 1), (5, 3)):
        F = sp.expand(Q*C0.subs(E, Y) - p*C0.subs(E, X))
        fcontent = content(F, (X, Y))
        F0 = sp.expand(F/fcontent)
        assert content(F0, (X, Y)) == 1

        # Consecutive X-shifts: exact maximal divisor in small ranks.
        for rows in range(1, 4):
            shifted = [sp.Poly(sp.expand(X**j*F0), X, Y) for j in range(rows)]
            monomials = sorted(set().union(*(set(poly.monoms()) for poly in shifted)))
            matrix = sp.Matrix(rows, len(monomials), lambda i, j:
                               shifted[i].coeff_monomial(monomials[j]))
            divisor = 0
            for columns in combinations(range(matrix.cols), rows):
                divisor = gcd(divisor, abs(int(matrix[:, columns].det())))
                if divisor == 1:
                    break
            assert divisor == 1

print("note2198 Cayley Macaulay primitivity scans passed")
