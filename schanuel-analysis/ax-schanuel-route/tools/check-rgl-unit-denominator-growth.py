#!/usr/bin/env python3
"""Exact denominator audit for the unit series in the RGL contraction."""

from __future__ import annotations

import argparse
import math
from functools import reduce

from sympy import bernoulli, primerange


def lcm(a: int, b: int) -> int:
    return abs(a // math.gcd(a, b) * b)


def audit(maximum: int) -> None:
    common = 1
    factorial = 1
    rows = []
    for n in range(maximum + 1):
        if n:
            factorial *= n
        coefficient = bernoulli(n) / factorial
        denominator = int(coefficient.q)
        common = lcm(common, denominator)
        primorial = reduce(
            lambda x, p: x * p, primerange(2, n + 2), 1
        )
        bound = factorial * primorial
        assert bound % common == 0, (n, common, bound)
        if n in {0, 1, 2, 4, 8, 16, 32, maximum}:
            rows.append((n, common.bit_length(), bound.bit_length()))

    print("M  bits(lcm denominators)  bits(M!*primorial(M+1))")
    for n, actual, bound in rows:
        print(f"{n:>3} {actual:>23} {bound:>26}")
    print(f"PASS through M={maximum}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("maximum", nargs="?", type=int, default=80)
    args = parser.parse_args()
    audit(args.maximum)


if __name__ == "__main__":
    main()
