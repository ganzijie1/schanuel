#!/usr/bin/env python3
"""Checks that every positive Cayley derivative recovers one full odd lcm."""

from __future__ import annotations

from math import gcd, log

import sympy as sp

X = sp.symbols("X")


def odd_lcm(M: int) -> int:
    answer = 1
    for j in range(1, M + 1, 2):
        answer = answer * j // gcd(answer, j)
    return answer


for M in range(1, 42, 2):
    L = odd_lcm(M)
    U = 2 * sum(sp.Integer(L // j) * X**j for j in range(1, M + 1, 2))
    for order in range(1, min(9, M + 1)):
        derivative = sp.Poly(sp.diff(U, X, order), X)
        assert all(int(coefficient) % L == 0 for coefficient in derivative.all_coeffs())
    # The first derivative has coefficient 2L at X^0, so the universal
    # content is exactly L up to the fixed factor 2.
    first = sp.Poly(sp.diff(U, X), X)
    content = 0
    for coefficient in first.all_coeffs():
        content = gcd(content, abs(int(coefficient)))
    assert content == 2 * L

# A multivariate chain rule check: if every positive derivative of U_i is
# L-divisible, every positive derivative of a degree-d polynomial in U_i
# after common L^d clearing is L-divisible.
x, y = sp.symbols("x y")
for M in (5, 9, 15):
    L = odd_lcm(M)
    Ux = 2 * sum(sp.Integer(L // j) * x**j for j in range(1, M + 1, 2))
    Uy = 2 * sum(sp.Integer(L // j) * y**j for j in range(1, M + 1, 2))
    P = 3 * Ux**3 + 5 * Ux**2 * Uy - 7 * Uy**3 + L * Ux + L**3
    for a, b in ((1, 0), (0, 1), (2, 0), (1, 1), (0, 2), (3, 1)):
        derivative = sp.Poly(sp.diff(P, x, a, y, b), x, y)
        assert all(int(coefficient) % L == 0 for coefficient in derivative.coeffs())

# One recovered L out of L^d is enough only in degree one for the direct
# rho=1/2, mu=2 threshold.
for degree in range(1, 8):
    recovered = 1 / degree
    required = 1 - log(2) / (2 * degree)
    assert (recovered > required) == (degree == 1)

print("PASS: Note 2165 positive Ferrers derivatives recover exactly one odd lcm")
