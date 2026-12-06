#!/usr/bin/env python3
"""Exact checks for the signed-grid coefficient formula in note 103."""

from __future__ import annotations

import argparse
import math
from fractions import Fraction


def parity_sign(n: int) -> int:
    return -1 if n % 2 else 1


def direct_coefficient(q: int, n: int, e: int, d: int, a: int, b: int, epsilon: int) -> Fraction:
    """Expand the two exponentials directly, without the parity reduction."""
    answer = Fraction(0)
    for h in range(min(d, q) + 1):
        m = q - h
        r_num = e + m - n
        if r_num % 2:
            continue
        r = r_num // 2
        if not 0 <= r <= m:
            continue
        monomial = Fraction(a ** (m - r) * b**r, math.factorial(m - r) * math.factorial(r))
        answer += math.comb(d, h) * monomial * (1 + epsilon * parity_sign(e + m))
    return answer


def signed_grid_coefficient(q: int, n: int, e: int, d: int, a: int, b: int, epsilon: int) -> Fraction:
    """Formula (2.1)--(2.3) of note 103."""
    if parity_sign(n) != epsilon:
        return Fraction(0)
    answer = Fraction(0)
    for h in range(min(d, q) + 1):
        m = q - h
        r_num = e + m - n
        if r_num % 2:
            continue
        r = r_num // 2
        if 0 <= r <= m:
            answer += 2 * math.comb(d, h) * Fraction(
                a ** (m - r) * b**r,
                math.factorial(m - r) * math.factorial(r),
            )
    return answer


def run(max_l: int) -> None:
    checks = 0
    for L in range(1, max_l + 1):
        for i in range(L + 1):
            for j in range(L + 1):
                e, d = i - j, i + j
                for a in range(-L, L + 1):
                    for b in range(-L, L + 1):
                        if (a, b) == (0, 0) or (a, b) < (-a, -b):
                            continue
                        for epsilon in (-1, 1):
                            for q in range(0, 3 * L + 4):
                                for n in range(e - q, e + q + 1):
                                    direct = direct_coefficient(q, n, e, d, a, b, epsilon)
                                    formula = signed_grid_coefficient(q, n, e, d, a, b, epsilon)
                                    if direct != formula:
                                        raise AssertionError(
                                            (L, i, j, a, b, epsilon, q, n, direct, formula)
                                        )
                                    checks += 1
    print(f"verified {checks} exact coefficients through L={max_l}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-l", type=int, default=3)
    run(parser.parse_args().max_l)
