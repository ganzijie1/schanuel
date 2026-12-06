#!/usr/bin/env python3
"""Verify the deterministic Cartier recursion for H(U)^k modulo 3."""

from __future__ import annotations

import argparse


def automaton_coefficient(k: int, a: int):
    sign = 1
    while a:
        q, r = divmod(k, 3)
        b, d = divmod(a, 3)
        if d == 0:
            k = q
        elif r == 1 and d == 1:
            sign = -sign
            k = q + 1
        elif r == 2 and d == 1:
            k = q + 1
        elif r == 2 and d == 2:
            k = q + 2
        else:
            return 0
        a = b
    return sign % 3


def multiply(first, second, maximum: int):
    result = [0] * (maximum + 1)
    for i, x in enumerate(first):
        if not x:
            continue
        for j, y in enumerate(second[: maximum - i + 1]):
            if y:
                result[i + j] = (result[i + j] + x * y) % 3
    return result


def direct_table(maximum_k: int, maximum_a: int):
    # H=sum_j (-1)^j U^((3^j-1)/2).
    h = [0] * (maximum_a + 1)
    exponent = 0
    sign = 1
    while exponent <= maximum_a:
        h[exponent] = sign % 3
        exponent = 3 * exponent + 1
        sign = -sign
    powers = [[0] * (maximum_a + 1) for _ in range(maximum_k + 1)]
    powers[0][0] = 1
    for k in range(maximum_k):
        powers[k + 1] = multiply(powers[k], h, maximum_a)
    return powers


def verify(maximum_k: int, maximum_a: int):
    direct = direct_table(maximum_k, maximum_a)
    counts = {0: 0, 1: 0, -1: 0}
    for k in range(maximum_k + 1):
        for a in range(maximum_a + 1):
            automatic = automaton_coefficient(k, a)
            assert automatic == direct[k][a], (k, a, automatic, direct[k][a])
            signed = automatic if automatic != 2 else -1
            counts[signed] += 1
    return {
        "maximum_k": maximum_k,
        "maximum_a": maximum_a,
        "entries_checked": (maximum_k + 1) * (maximum_a + 1),
        "value_counts": counts,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-k", type=int, default=200)
    parser.add_argument("--maximum-a", type=int, default=500)
    args = parser.parse_args()
    print(verify(args.maximum_k, args.maximum_a))

