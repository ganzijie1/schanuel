#!/usr/bin/env python3
"""Finite checks for Note 1584's CM-packet combinatorics."""

from __future__ import annotations

import cmath
import math


def prime_divisors(n: int) -> list[int]:
    out: list[int] = []
    q = 2
    while q * q <= n:
        if n % q == 0:
            out.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        out.append(n)
    return out


def cyclic_lemma_c(n: int) -> None:
    """Check (1-c) product construction on the cyclic quotient C_n."""
    assert n % 2 == 0
    c = n // 2
    coeff = {0: 1}
    factors = [c] + [n // q for q in prime_divisors(n) if q != 2]
    for h in factors:
        nxt: dict[int, int] = {}
        for a, value in coeff.items():
            nxt[a] = nxt.get(a, 0) + value
            nxt[(a + h) % n] = nxt.get((a + h) % n, 0) - value
        coeff = {a: value for a, value in nxt.items() if value}

    assert coeff
    assert set(coeff.values()) <= {-1, 1}
    for k in range(n):
        fourier = sum(value * cmath.exp(2j * math.pi * k * a / n)
                      for a, value in coeff.items())
        supported = abs(fourier) > 1e-7
        assert supported == (math.gcd(k, n) == 1), (n, k, fourier)


def c2_squared_weight_directions() -> None:
    # Two c-pairs give sign choices (+/-1,+/-1).  Pairwise differences have
    # precisely the following projective directions.
    types = [(a, b) for a in (-1, 1) for b in (-1, 1)]
    directions: set[tuple[int, int]] = set()
    for u in types:
        for v in types:
            x, y = u[0] - v[0], u[1] - v[1]
            if (x, y) == (0, 0):
                continue
            g = math.gcd(abs(x), abs(y))
            x, y = x // g, y // g
            if x < 0 or (x == 0 and y < 0):
                x, y = -x, -y
            directions.add((x, y))
    assert directions == {(1, 0), (0, 1), (1, 1), (1, -1)}
    assert (1, 2) not in directions


def main() -> None:
    for n in range(2, 82, 2):
        cyclic_lemma_c(n)
    c2_squared_weight_directions()
    print("Lemma C: cyclic quotient construction verified for even n <= 80")
    print("Remark 6.2: C2^2 has four weight-difference directions")
    print("Remark 6.2: the rational line Q(1,2) avoids all four")
    print("PASS: finite CM packet combinatorics checked; anchor descent remains structural")


if __name__ == "__main__":
    main()
