#!/usr/bin/env python3
"""Exact finite checks for Note 1505."""

from __future__ import annotations

import math
from functools import reduce
from math import gcd


def primes_upto(n: int) -> list[int]:
    sieve = bytearray(b"\x01") * (n + 1)
    if n >= 0:
        sieve[0] = 0
    if n >= 1:
        sieve[1] = 0
    for a in range(2, math.isqrt(n) + 1):
        if sieve[a]:
            sieve[a * a : n + 1 : a] = b"\x00" * (((n - a * a) // a) + 1)
    return [a for a in range(2, n + 1) if sieve[a]]


def vp_factorial(n: int, p: int) -> int:
    out = 0
    q = n
    while q:
        q //= p
        out += q
    return out


def audit(n: int) -> tuple[float, float, float]:
    ps = primes_upto(n)
    first = sum((n // p) * math.log(p) for p in ps)
    legendre = sum(vp_factorial(n, p) * math.log(p) for p in ps)
    lgamma = math.lgamma(n + 1)
    assert abs(legendre - lgamma) < 2e-10 * max(1.0, lgamma)
    separated = [p ** max(1, n // p) for p in ps[: min(8, len(ps))]]
    if len(separated) >= 2:
        assert reduce(gcd, separated) == 1
    deficit = legendre - first
    assert deficit >= -1e-10
    return first, legendre, deficit


def main() -> None:
    for n in [10, 30, 100, 300, 1000, 3000, 10000]:
        first, fact, deficit = audit(n)
        scale = n * math.log(n)
        assert deficit < 1.0 * n
        print(
            f"T={n:5d} A/(TlogT)={first/scale:.6f} "
            f"log(T!)/(TlogT)={fact/scale:.6f} deficit/T={deficit/n:.6f}"
        )
    print("PASS: primewise mass, Legendre comparison, and separated Fitting gcd")


if __name__ == "__main__":
    main()

