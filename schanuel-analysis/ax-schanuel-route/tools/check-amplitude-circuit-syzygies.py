#!/usr/bin/env python3
"""Verify the exact sparse circuit syzygies of the amplitude faces."""

from __future__ import annotations

import argparse
from math import comb

from sympy import Poly, symbols


X, Y = symbols("X Y")


def generator(L: int, i: int, j: int):
    """Return (XY)^L times the even/odd Laurent amplitude symbol."""
    m = i + j
    even = sum(
        comb(m, 2 * h) * X ** (L + i - h) * Y ** (L + j - h)
        for h in range(m // 2 + 1)
    )
    odd = sum(
        comb(m, 2 * h + 1) * X ** (L + i - h) * Y ** (L + j - h)
        for h in range((m - 1) // 2 + 1)
    ) if m else 0
    return Poly(even, X, Y), Poly(odd, X, Y)


def add(*vectors):
    return tuple(sum(vector[channel] for vector in vectors)
                 for channel in range(2))


def scale(scalar, vector):
    return tuple(Poly(scalar * entry.as_expr(), X, Y) for entry in vector)


def is_zero(vector):
    return all(entry.is_zero for entry in vector)


def audit(maximum: int):
    cross = vertical = horizontal = 0
    for L in range(1, maximum + 1):
        cache = {
            (i, j): generator(L, i, j)
            for i in range(L + 1)
            for j in range(L + 1)
        }
        for i in range(L):
            for j in range(L):
                assert is_zero(add(
                    scale(Y, cache[i + 1, j]),
                    scale(-X, cache[i, j + 1]),
                ))
                cross += 1
        for i in range(1, L + 1):
            for j in range(L - 1):
                assert is_zero(add(
                    cache[i, j + 2],
                    scale(-2 * Y, cache[i, j + 1]),
                    scale(Y ** 2, cache[i, j]),
                    scale(-1, cache[i - 1, j + 1]),
                ))
                vertical += 1
        for i in range(L - 1):
            for j in range(1, L + 1):
                assert is_zero(add(
                    cache[i + 2, j],
                    scale(-2 * X, cache[i + 1, j]),
                    scale(X ** 2, cache[i, j]),
                    scale(-1, cache[i + 1, j - 1]),
                ))
                horizontal += 1
    return {
        "degrees": maximum,
        "cross_relations": cross,
        "vertical_relations": vertical,
        "horizontal_relations": horizontal,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=12)
    args = parser.parse_args()
    print(audit(args.maximum))
    print("PASS: sparse amplitude circuit syzygies")
