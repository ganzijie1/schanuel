"""Exact determinant and asymptotic constant for the full Padé staircase frame."""
import math
import sympy as sp
from check_three_channel_pade_frame import rows


for n in range(3, 11):
    L = n - 1
    m = n - 3
    N = n - 1
    us = [L - j for j in range(n)]
    M = sp.Matrix([[rows(u, N, m)[r] for u in us] for r in range(n)])
    expected_abs = sp.Rational(1)
    for j in range(1, n - 1):
        expected_abs *= sp.factorial(j) ** 2
    expected_abs /= sp.factorial(n - 1) ** (n - 2)
    assert abs(M.det()) == expected_abs


def inverse_log_cost(n):
    return (n - 2) * math.lgamma(n) - 2 * sum(math.lgamma(j + 1) for j in range(1, n - 1))


for n in (200, 500, 1000, 2000):
    ratio = inverse_log_cost(n) / (n * n)
    assert abs(ratio - 0.5) < 0.04

airy_coefficient = math.log(7) / 2
assert airy_coefficient > 0.5

print("full Pade staircase costs n^2/2, below the p=7 Airy constant: passed")
