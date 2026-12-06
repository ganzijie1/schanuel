#!/usr/bin/env python3
"""Exact checks for Note 2144's recurrence and Hilbert counts."""

from __future__ import annotations

import math
import sympy as sp

a, s = sp.symbols("a s", nonzero=True)

# P(X,Y)=X^2-Y and L=(a,a^2).
def b(i, j):
    return (s * a) ** i * (s * a**2) ** j


for i in range(7):
    for j in range(7):
        # b_(eta+(2,0)) - s*b_(eta+(0,1)) = 0.
        assert sp.expand(b(i + 2, j) - s * b(i, j + 1)) == 0


def standard_count(n, d, total_degree):
    ambient = math.comb(n + total_degree, n)
    divisible = 0 if total_degree < d else math.comb(n + total_degree - d, n)
    return ambient - divisible


def enumerate_standard(n, tau, total_degree):
    answer = []

    def visit(prefix, remaining):
        if len(prefix) == n - 1:
            alpha = tuple(prefix + [remaining])
            if not all(alpha[i] >= tau[i] for i in range(n)):
                answer.append(alpha)
            return
        for value in range(remaining + 1):
            visit(prefix + [value], remaining - value)

    for degree in range(total_degree + 1):
        visit([], degree)
    return answer


for n in range(2, 6):
    for d in range(1, 5):
        tau = (d,) + (0,) * (n - 1)
        for total_degree in range(9):
            indices = enumerate_standard(n, tau, total_degree)
            assert len(indices) == standard_count(n, d, total_degree)

# In two variables with leading monomial X^d, the exact count is
# binomial(T+2,2)-binomial(T-d+2,2), hence linear for T >= d.
for d in range(1, 7):
    for T in range(d, 20):
        assert standard_count(2, d, T) == d * T + d * (3 - d) // 2

# Minimal degree sums are obtained by filling complete degree shells.
for d in range(1, 5):
    indices = enumerate_standard(2, (d, 0), 30)
    degrees = sorted(sum(alpha) for alpha in indices)
    for M in range(1, min(100, len(degrees)) + 1):
        exact = sum(degrees[:M])
        # The quadratic leading law M^2/(2d) has only linear error here.
        assert abs(exact - M * M / (2 * d)) <= 3 * M + 3 * d

# Global homogenization: one equation in three variables has quadratic,
# rather than linear, cumulative Hilbert growth.
for T in range(2, 20):
    homogeneous = math.comb(T + 3, 3) - math.comb(T + 1, 3)
    assert homogeneous == (T + 1) ** 2

print("PASS: Note 2144 recurrence, quotient count, collision law, and S-leakage")

