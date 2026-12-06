#!/usr/bin/env python3
"""Numerical and exact checks for Cayley-tail initial-form rigidity."""

import math
from fractions import Fraction


def tail(x: Fraction, N: int, terms: int = 2000) -> float:
    xf = float(x)
    return 2.0 * sum(xf ** (2*k + 1) / (2*k + 1)
                     for k in range(N, N + terms))


for x in (Fraction(1, 2), Fraction(1, 3), Fraction(-1, 4)):
    for N in (20, 40, 80):
        exact_tail = tail(x, N)
        main = (2.0 * float(x) ** (2*N + 1)
                / ((2*N + 1) * (1.0 - float(x) ** 2)))
        assert abs(exact_tail / main - 1.0) < 0.06

# Unique tropical weight for a finite derivative support.
support = [(1, 0), (0, 2), (3, 1), (0, 4)]
weights = (1.0, math.sqrt(2.0))
values = [a * weights[0] + b * weights[1] for a, b in support]
assert len({round(v, 12) for v in values}) == len(values)
winner = support[values.index(min(values))]
assert winner == (1, 0)

# The predicted dominant monomial wins for small tail parameters.
for N in (20, 40, 60):
    t1 = math.exp(-weights[0] * N) / N
    t2 = math.exp(-weights[1] * N) / N
    terms = {
        (1, 0): 3.0 * t1,
        (0, 2): -5.0 * t2**2,
        (3, 1): 7.0 * t1**3 * t2,
        (0, 4): 11.0 * t2**4,
    }
    dominant = abs(terms[winner])
    remainder = sum(abs(v) for k, v in terms.items() if k != winner)
    assert dominant > remainder

print("PASS note2184: Cayley tails have the stated asymptotic and unique weighted initial derivatives dominate")

