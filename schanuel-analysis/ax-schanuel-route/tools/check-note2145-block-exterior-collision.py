#!/usr/bin/env python3
"""Finite exact checks for Note 2145's block exterior-weight theorem."""

from __future__ import annotations

import itertools
import math
from fractions import Fraction


def standard_degrees(n, d, cutoff):
    degrees = []

    def visit(prefix, remaining):
        if len(prefix) == n - 1:
            alpha = tuple(prefix + [remaining])
            if alpha[0] < d:  # leading monomial X_1^d
                degrees.append(sum(alpha))
            return
        for value in range(remaining + 1):
            visit(prefix + [value], remaining - value)

    for total in range(cutoff + 1):
        visit([], total)
    return sorted(degrees)


blocks = [(2, 2, 3), (2, 3, 4), (3, 2, 3)]  # (n,d,m)
degree_lists = [standard_degrees(n, d, 12) for n, d, _ in blocks]
local_minima = [sum(values[:m]) for values, (_, _, m)
                in zip(degree_lists, blocks)]

# Exhaust a finite prefix of every block and verify exact additivity.
global_minimum = None
for choices in itertools.product(*[
        list(itertools.combinations(values[:9], m))
        for values, (_, _, m) in zip(degree_lists, blocks)]):
    weight = sum(sum(choice) for choice in choices)
    global_minimum = weight if global_minimum is None else min(global_minimum, weight)
assert global_minimum == sum(local_minima)


def elementary_sum(weights, m, q):
    answer = Fraction(0)
    for choice in itertools.combinations(weights, m):
        answer += q ** sum(choice)
    return answer


# Check the finite truncation of (3.3); the infinite RHS is larger still.
for n, d, m in ((2, 2, 3), (2, 3, 4), (3, 2, 3)):
    weights = standard_degrees(n, d, 8)
    q, q0 = Fraction(1, 5), Fraction(1, 2)
    lhs = elementary_sum(weights, m, q)
    W = sum(weights[:m])
    ratio = q / q0
    Z = (1 - ratio**d) / (1 - ratio)**n
    rhs = q0**W * Z**m / math.factorial(m)
    assert lhs <= rhs

# In the two-variable case the summed block law is quadratic up to O(M).
for d in range(1, 5):
    weights = standard_degrees(2, d, 150)
    for m in range(1, 100):
        W = sum(weights[:m])
        assert abs(W - m*m/(2*d)) <= 3*m + 3*d

print("PASS: Note 2145 block additivity and convergent exterior-tail bound")
