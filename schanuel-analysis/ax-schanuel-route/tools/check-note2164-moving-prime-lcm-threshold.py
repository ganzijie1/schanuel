#!/usr/bin/env python3
"""Exact/numerical ledger checks for the moving-prime lcm threshold."""

from __future__ import annotations

from fractions import Fraction
from math import gcd, log


def odd_lcm(M: int) -> int:
    answer = 1
    for value in range(1, M + 1, 2):
        answer = answer * value // gcd(answer, value)
    return answer


def threshold(rho: float, degree: int, mu: float = 2.0) -> float:
    return 1.0 - (mu - 1.0) * log(1.0 / rho) / (mu * degree)


assert abs(threshold(0.5, 1) - (1 - log(2) / 2)) < 1e-15
assert abs(threshold(0.5, 2) - (1 - log(2) / 4)) < 1e-15
assert abs(threshold(1 / 3, 1) - (1 - log(3) / 2)) < 1e-15

# The odd lcm has linear logarithmic size; finite samples approach slope one.
samples = []
for M in (31, 63, 127, 255, 511, 1023):
    value = log(odd_lcm(M)) / M
    samples.append(value)
assert samples[-1] > 0.9
assert all(value > 0 for value in samples)

# Algebraic rearrangement of the general necessary inequality:
# tail: a*M >= mu*w; residual lcm: d*(1-chi)*M;
# tangent gain: (mu-1)*w.  At the smallest admissible M this requires
# chi > 1-(mu-1)*a/(mu*d).
for rho in (0.5, 1 / 3, 0.2):
    a = log(1 / rho)
    for degree in range(1, 6):
        for mu in (2.0, 2.5, 3.0):
            chi = threshold(rho, degree, mu)
            left = degree * (1 - chi) * (mu / a)
            right = mu - 1
            assert abs(left - right) < 1e-12

print("PASS: Note 2164 odd-lcm growth and recovery thresholds")
print("rho=1/2,d=1 threshold", threshold(0.5, 1))
print("rho=1/2,d=2 threshold", threshold(0.5, 2))
print("rho=1/3,d=1 threshold", threshold(1 / 3, 1))
print("odd-lcm slopes", samples)
