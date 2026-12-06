#!/usr/bin/env python3
"""Check the first obstruction to iterating the Newton apex descent."""

import argparse
import importlib.util
from functools import lru_cache
from math import factorial
from pathlib import Path


def load_ledger():
    path = Path(__file__).with_name("check-cross-depth-lift-ledger.py")
    spec = importlib.util.spec_from_file_location("cross_depth_ledger", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


LEDGER = load_ledger()


def audit(s, prime):
    D = 2 * s + 1
    B = s * s + 3 * s + 1
    types = tuple(
        (a, r, v)
        for a in range(D + 1)
        for r in range(a + 1)
        for v in range((D - a - r) // 2 + 1)
    )
    type_index = {kind: i for i, kind in enumerate(types)}
    width = B * len(types)

    @lru_cache(None)
    def newton(kind_index, deficit, degree):
        answer = 0
        for k in range(degree + 1):
            value = LEDGER.coefficient(types[kind_index], deficit, k, prime)
            answer += (
                value
                * factorial(k)
                * LEDGER.stirling1(degree, k)
                * pow(factorial(degree), -1, prime)
            )
        return answer % prime

    def row(q, d):
        values = [0] * width
        for u in range(min(B - 1, q) + 1):
            offset = u * len(types)
            for c in range(len(types)):
                values[offset + c] = newton(c, d, q - u)
        return values

    checked = []
    inv2 = pow(2, -1, prime)
    for m in range(1, D + 1):
        scalar = (m + 1) * inv2 % prime
        residual = [
            (x + scalar * y) % prime
            for x, y in zip(row(2, m + 2), row(1, m + 1))
        ]
        low_support = []
        for u in range(B):
            for c, kind in enumerate(types):
                a, r, v = kind
                if a + r + 2 * v <= m:
                    value = residual[u * len(types) + c]
                    if value:
                        low_support.append((u,) + kind + (value,))
        expected = []
        if m >= 2:
            expected = [(0, m - 2, 0, 1, inv2)]
        assert low_support == expected, (s, m, low_support, expected)
        checked.append((m, low_support))
    return {
        "s": s,
        "prime": prime,
        "D": D,
        "identities_checked": len(checked),
        "first_nonzero_low_cap_obstruction": checked[1] if D >= 2 else None,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=list(range(1, 11)))
    parser.add_argument(
        "--primes", nargs="*", type=int, default=[1_000_003, 1_000_033]
    )
    args = parser.parse_args()
    for prime in args.primes:
        for page in args.pages:
            print(audit(page, prime), flush=True)
    print("PASS: exact second-step low-cap obstruction")
