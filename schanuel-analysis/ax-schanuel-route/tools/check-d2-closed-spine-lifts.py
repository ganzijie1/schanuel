#!/usr/bin/env python3
"""Verify H_s=H_1 H_{s-1} spine lifts below the finite wall."""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import factorial
def H_coeff(power: int, degree: int) -> Fraction:
    if degree < 0:
        return Fraction(0)
    values = [Fraction(1)] + [Fraction(1, factorial(n + 1))
                              for n in range(1, degree + 1)]
    result = [Fraction(1)] + [Fraction(0)] * degree
    for _ in range(power):
        product = [Fraction(0)] * (degree + 1)
        for i in range(degree + 1):
            for j in range(degree - i + 1):
                product[i + j] += result[i] * values[j]
        result = product
    return result[degree]


def spine(a: int, v: int, d: int, k: int) -> Fraction:
    # [t^k w^d] (1+t)^(-a) H_v(tw), truncated by the direct convolution.
    answer = Fraction(0)
    for j in range(k + 1):
        if a == 0:
            inv = 1 if j == 0 else 0
        else:
            inv = (-1) ** j
        ell = k - j
        if d == 2 * ell:
            answer += inv * H_coeff(v, ell)
    return answer


def audit(s: int):
    B = s * s + 3 * s + 1
    for a in (0, 1):
        for q in range(B):
            for d in range(2, 2 * s + 8):
                left = spine(a, s, d, q)
                right = sum(H_coeff(1, r) * spine(a, s - 1, d - 2 * r,
                                                   q - r)
                             for r in range(q + 1))
                assert left == right, (s, a, q, d, left, right)
    print({"s": s, "B": B, "spines": 2,
           "identity": "Pi_B H_1(J) H_{s-1}=Pi_B H_s",
           "rows_checked": 2 * B * (2 * s + 6)})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3, 4, 5])
    args = parser.parse_args()
    for s in args.pages:
        audit(s)
    print("PASS over Q: closed spine lifts below the wall")
