#!/usr/bin/env python3
"""Check the exact Newton apex-descent identity on honest endpoint fans."""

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
    for m in range(1, D + 1):
        residual = [
            (x + m * y) % prime
            for x, y in zip(row(1, m + 1), row(0, m))
        ]
        expected = [0] * width
        terms = (
            (1, (m + 1, 0, 0), 1),
            (0, (m, 1, 0), 2),
            (0, (m - 1, 0, 1), 1),
        )
        support = []
        for u, kind, scalar in terms:
            index = type_index.get(kind)
            if index is not None and u < B:
                expected[u * len(types) + index] = scalar
                support.append((u,) + kind + (scalar,))
        assert residual == expected
        checked.append({"m": m, "support": support})
    assert checked[-1]["support"] == []
    return {
        "s": s,
        "prime": prime,
        "D": D,
        "identities_checked": len(checked),
        "apex_identity": f"H_(0,{D}) = -1/{D} H_(1,{D+1})",
        "apex_residual_support": checked[-1]["support"],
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
    print("PASS: Newton apex-descent identity and honest-cap vanishing")
