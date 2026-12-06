#!/usr/bin/env python3
"""Verify the exact t=2 reduction to shifted powers of H(z)."""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "mixed", HERE / "check-d2-finite-lower-packet-counterexample.py")
assert SPEC is not None and SPEC.loader is not None
MIXED = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MIXED)


@lru_cache(None)
def stirling2(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    row = [0] * (k + 1)
    row[0] = 1
    for i in range(1, n + 1):
        nxt = [0] * (k + 1)
        for j in range(1, min(i, k) + 1):
            nxt[j] = row[j - 1] + j * row[j]
        row = nxt
    return row[k]


def original(kind, d):
    return sum(MIXED.coefficient(kind, d, q) * 2 ** q
               for q in range(d + 1))


def reduced(kind, d):
    a, r, v = kind
    # [w^d] 4^r w^(a+r)(1+w)^r(1+2w)^(-a)
    #              (exp(2*w^2)-1)^v.
    answer = Fraction(0)
    for alpha in range(r + 1):
        for beta in range(max(0, d - a - r - alpha - 2 * v) + 1):
            if a == 0 and beta:
                continue
            ell = (d - a - r - alpha - beta) // 2
            if ell < v or a + r + alpha + beta + 2 * ell != d:
                continue
            rational = Fraction(
                4 ** r * comb(r, alpha)
                * (-1) ** beta * (1 if beta == 0 else
                                  comb(a + beta - 1, beta)) *
                factorial(v) * stirling2(ell, v) * 2 ** (beta + ell),
                factorial(ell))
            answer += rational
    return answer


def audit(limit: int = 8):
    checked = 0
    for a in range(limit + 1):
        for r in range(a + 1):
            for v in range((limit - a - r) // 2 + 1):
                kind = (a, r, v)
                for d in range(limit + 8):
                    assert original(kind, d) == reduced(kind, d), (kind, d)
                    checked += 1
    print({"checked": checked, "limit": limit})
    print("PASS: t=2 symbol equals the rational-binomial/exponential coefficient formula")


if __name__ == "__main__":
    audit()
