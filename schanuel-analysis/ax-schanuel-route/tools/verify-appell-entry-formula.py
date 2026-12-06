#!/usr/bin/env python3
"""Verify the closed Appell coefficient formula by direct finite expansion."""

from __future__ import annotations

import argparse
import math
from fractions import Fraction


def closed(i: int, j: int, k: int, ell: int, q: int, n: int) -> Fraction:
    value = Fraction(0)
    for h in range(i + j + 1):
        a_num = q - h + n - i + j
        b_num = q - h - n + i - j
        if a_num % 2 or b_num % 2:
            continue
        a, b = a_num // 2, b_num // 2
        if a < 0 or b < 0:
            continue
        value += Fraction(
            math.comb(i + j, h) * k**a * ell**b,
            math.factorial(a) * math.factorial(b),
        )
    return value


def direct(i: int, j: int, k: int, ell: int, q_max: int):
    series = {}
    for h in range(i + j + 1):
        for a in range(q_max - h + 1):
            for b in range(q_max - h - a + 1):
                q = h + a + b
                n = i - j + a - b
                coefficient = Fraction(
                    math.comb(i + j, h) * k**a * ell**b,
                    math.factorial(a) * math.factorial(b),
                )
                series[q, n] = series.get((q, n), Fraction(0)) + coefficient
    return series


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=5)
    parser.add_argument("--order", type=int, default=12)
    args = parser.parse_args()
    checks = 0
    for i in range(args.maximum + 1):
        for j in range(args.maximum + 1):
            for k in range(args.maximum + 1):
                for ell in range(args.maximum + 1):
                    expansion = direct(i, j, k, ell, args.order)
                    for q in range(args.order + 1):
                        for n in range(-args.order - args.maximum, args.order + args.maximum + 1):
                            assert closed(i, j, k, ell, q, n) == expansion.get(
                                (q, n), Fraction(0)
                            )
                            checks += 1
    print(f"verified {checks} exact Appell coefficients")
