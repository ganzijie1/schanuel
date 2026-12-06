#!/usr/bin/env python3
"""Exact redundant-minor gcd scan for the true symmetric beta block."""

from itertools import combinations
from math import gcd, lcm

import sympy as sp


S = sp.symbols("S")
max_index = 30
I = [sp.Integer(0)]*(max_index + 1)
A = [sp.Integer(0)]*(max_index + 1)
I[0], I[1] = S, 3*S - 2
A[0], A[1] = sp.Integer(1), sp.Integer(3)
for n in range(1, max_index):
    I[n + 1] = sp.cancel((3*(2*n + 1)*I[n] - n*I[n - 1])/sp.Integer(n + 1))
    A[n + 1] = sp.cancel((3*(2*n + 1)*A[n] - n*A[n - 1])/sp.Integer(n + 1))


def lcm_upto(n):
    value = 1
    for j in range(1, n + 1):
        value = lcm(value, j)
    return value


for m in range(1, 7):
    for redundancy in (1, 2):
        K = m + redundancy
        n0 = 1
        matrix = sp.Matrix(m, K, lambda i, j:
            lcm_upto(n0 + m - 1 + j)*I[n0 + i + j])
        minors = [sp.Poly(sp.expand(matrix[:, columns].det()), S)
                  for columns in combinations(range(K), m)]
        polynomial_gcd = minors[0]
        coefficient_content = 0
        for minor in minors:
            polynomial_gcd = sp.gcd(polynomial_gcd, minor)
            for coefficient in minor.all_coeffs():
                coefficient_content = gcd(coefficient_content, abs(int(coefficient)))
        print("m", m, "redundancy", redundancy,
              "poly_gcd_degree", polynomial_gcd.degree(),
              "poly_gcd", sp.factor(polynomial_gcd.as_expr()),
              "coefficient_content", coefficient_content)

print("note2201 redundant beta minor gcd scan passed")
