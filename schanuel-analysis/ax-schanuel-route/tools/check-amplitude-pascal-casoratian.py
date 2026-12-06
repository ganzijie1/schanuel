#!/usr/bin/env python3
"""Audit the adjacent-amplitude two-channel Casoratian identity."""

from __future__ import annotations

import argparse
from math import comb


def add(left, right):
    result = [0] * max(len(left), len(right))
    for index, value in enumerate(left):
        result[index] += value
    for index, value in enumerate(right):
        result[index] += value
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def subtract(left, right):
    return add(left, [-value for value in right])


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def shift(poly):
    return [0] + poly


def even_symbol(m):
    return [comb(m, 2 * h) for h in range(m // 2 + 1)]


def odd_symbol(m):
    return [comb(m, 2 * h + 1) for h in range((m - 1) // 2 + 1)] \
        if m else [0]


def one_minus_w_power(m):
    return [(-1) ** h * comb(m, h) for h in range(m + 1)]


def audit(maximum: int):
    for m in range(maximum + 1):
        even = even_symbol(m)
        odd = odd_symbol(m)
        next_even = even_symbol(m + 1)
        next_odd = odd_symbol(m + 1)
        assert next_even == add(even, shift(odd))
        assert next_odd == add(odd, even)

        casoratian = subtract(
            multiply(even, next_odd),
            multiply(odd, next_even),
        )
        norm = subtract(multiply(even, even), shift(multiply(odd, odd)))
        expected = one_minus_w_power(m)
        assert casoratian == norm == expected
    return {
        "degrees": maximum + 1,
        "largest_degree": maximum,
        "identity": "E_m O_(m+1)-O_m E_(m+1)=(1-W)^m",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=200)
    args = parser.parse_args()
    print(audit(args.maximum))
    print("PASS: adjacent-amplitude Casoratian is the exact higher difference")
