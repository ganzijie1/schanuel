"""Exact checks for the k-anchor wedge-conditioning criterion."""

from fractions import Fraction
from itertools import combinations
from math import comb, factorial

import sympy as sp


def minors_sum(b: sp.Matrix, x: sp.Matrix) -> int:
    k, m = b.shape
    total = 0
    for index in combinations(range(m), k):
        total += int(b[:, index].det()) * int(x[index, :].det())
    return total


for k, m in ((2, 4), (2, 5), (3, 5), (3, 6)):
    b = sp.Matrix(k, m, lambda i, j: (i + 2) * (j + 1) + (i == j))
    x = sp.Matrix(m, k, lambda i, j: (i + 1) ** j - 2 * j)
    assert minors_sum(b, x) == int((b * x).det())

# Algebraic exponent ledger: the lower rate is the average component gap
# minus one kth of the anchor-conditioning loss.
examples = (
    ((Fraction(1, 10), Fraction(1, 10)), Fraction(0), Fraction(1, 10)),
    ((Fraction(1, 20), Fraction(3, 20)), Fraction(0), Fraction(1, 10)),
    ((Fraction(1, 10),) * 3, Fraction(3, 20), Fraction(1, 20)),
)
for gaps, kappa, expected in examples:
    assert (sum(gaps) - kappa) / len(gaps) == expected

# The finite prefactor in (0.3) is positive for every legal M>=k.
for k in range(1, 6):
    for m in range(k, 12):
        assert factorial(k) ** 2 * comb(m, k) >= 1

print("K_ANCHOR_WEDGE_CONDITIONING_CHECK: PASS")
