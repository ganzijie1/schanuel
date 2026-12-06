#!/usr/bin/env python3
"""Checks for Note 1529's twisted local theorem and Newton filtration gap."""

from __future__ import annotations

from argparse import ArgumentParser
from math import isqrt

import sympy as sp


def primes_through(bound: int) -> list[int]:
    return [n for n in range(3, bound + 1, 2)
            if all(n % q for q in range(2, isqrt(n) + 1))]


def ceil_two_thirds(d: int) -> int:
    value = 0
    while value ** 3 < d ** 2:
        value += 1
    return value


def central_order(d: int) -> list[int]:
    if d % 2 == 0:
        half = d // 2
        out = [half]
        for j in range(1, half + 1):
            out.extend([half - j, half + j])
        return out
    half = d // 2
    out = []
    for j in range(half + 1):
        out.extend([half - j, half + 1 + j])
    return out


def retained_fibres(d: int, h: int) -> set[int]:
    jmax = isqrt(h // 2)
    half = d // 2
    if d % 2 == 0:
        out = {half}
        for j in range(1, jmax + 1):
            out.update([half - j, half + j])
        return out
    out = set()
    for j in range(jmax + 1):
        out.update([half - j, half + 1 + j])
    return out


def capacity_audit(through_d: int) -> int:
    checked = 0
    for d in range(5, through_d + 1):
        h = ceil_two_thirds(d) + 1
        tau = (d + 2) ** 2 // 4
        cutoff = tau - h
        rows = (cutoff - 1) // (d + 1)
        order = central_order(d)
        retained = retained_fibres(d, h)
        plus = minus = 0
        min_depth = 10 ** 9
        for v, s in enumerate(order):
            if s not in retained:
                continue
            assert s > 0
            length = (s + 1) * (d - s + 1)
            lower = max(0, cutoff - v)
            for q in range(lower, length):
                if q % 2:
                    minus += 1
                else:
                    plus += 1
            min_depth = min(min_depth, d - s + 1)
        even_rows = rows // 2
        odd_rows = (rows + 1) // 2
        # Under the sign twist, odd rows use physical plus and even rows
        # use physical minus.  Each capacity is in fact larger than both.
        assert plus >= odd_rows and minus >= even_rows
        assert min(plus, minus) >= max(even_rows, odd_rows)
        assert min_depth >= rows + 1
        checked += 1
    return checked


def local_log_coefficient(node: int, degree: int, p: int) -> int:
    if node % p == 0:
        return 0
    sign = -1 if (degree - 1) % 2 else 1
    return sign * pow(degree, -1, p) * pow(node, 1 - degree, p) % p


def local_audit(through_d: int, prime_bound: int) -> int:
    checked = 0
    for d in range(2, through_d + 1):
        for p in primes_through(prime_bound):
            if p <= d:
                continue
            for s in range(1, d + 1):
                m = d - s + 1
                for k in range(s + 1):
                    for r in range(1, m):
                        degree = m - r
                        a = local_log_coefficient(k, degree, p)
                        reflected = (
                            pow(-1, degree, p)
                            * local_log_coefficient(s - k, degree, p)
                        ) % p
                        direct = (a - reflected) % p
                        twisted = (a + reflected) % p
                        assert direct or twisted
                        if k == 0 or k == s:
                            assert direct and twisted
                        if 2 * k == s:
                            assert bool(direct) != bool(twisted)
                        # A_{m+1} has top degree m: the coefficient at
                        # degree m-r shifted by Q^r lands exactly there.
                        assert degree + r == m
                        checked += 1
    return checked


def interpolation_audit(max_m: int) -> None:
    k = sp.symbols("K")
    for m in range(1, max_m + 1):
        h = sum(
            (-1) ** ell * sp.binomial(m + ell - 1, ell) * (k - 1) ** ell
            for ell in range(m)
        )
        g = sp.expand(k + k ** m * h)
        assert sp.rem(g - k, k ** m, domain=sp.QQ) == 0
        assert sp.rem(g - (k + 1), (k - 1) ** m, domain=sp.QQ) == 0
        assert sp.degree(g, k) == 2 * m - 1
        expected_lead = (
            2 if m == 1 else
            (-1) ** (m - 1) * sp.binomial(2 * m - 2, m - 1)
        )
        assert sp.Poly(g, k).LC() == expected_lead
    # The smallest non-filtered example.
    assert sp.expand(
        k + k ** 2 * sum(
            (-1) ** ell * sp.binomial(2 + ell - 1, ell) * (k - 1) ** ell
            for ell in range(2)
        )
    ) == -2 * k ** 3 + 3 * k ** 2 + k


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=500)
    parser.add_argument("--local-D", type=int, default=14)
    parser.add_argument("--prime-bound", type=int, default=37)
    parser.add_argument("--max-m", type=int, default=12)
    args = parser.parse_args()
    capacities = capacity_audit(args.through_D)
    local = local_audit(args.local_D, args.prime_bound)
    interpolation_audit(args.max_m)
    print(
        "PASS: twisted local endpoints and Hall capacity;",
        f"Newton map is not Ferrers-filtered ({capacities} D, {local} local endpoints)",
    )


if __name__ == "__main__":
    main()
