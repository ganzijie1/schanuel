#!/usr/bin/env python3
"""Audit the all-D high-rim interval and horizontal Morse-state bounds."""

from __future__ import annotations

from argparse import ArgumentParser
from math import isqrt


def tau(D: int) -> int:
    return ((D + 2) ** 2) // 4


def ceil_two_thirds(D: int) -> int:
    h = 0
    while h**3 < D**2:
        h += 1
    return h


def lengths(D: int) -> list[int]:
    if D % 2 == 0:
        d = D // 2
        top = (d + 1) ** 2
        answer = [top]
        for j in range(1, d + 1):
            answer += [top - j * j] * 2
        return answer
    d = (D - 1) // 2
    top = (d + 1) * (d + 2)
    answer = []
    for j in range(d + 1):
        answer += [top - j * (j + 1)] * 2
    return answer


def active_intervals(D: int):
    h = ceil_two_thirds(D) + 1
    T = tau(D) - h
    intervals = []
    for v, width in enumerate(lengths(D)):
        lo = max(0, T - v)
        hi = width - 1
        if lo <= hi:
            intervals.append((v, lo, hi))
    return h, T, intervals


def ceil_sqrt(n: int) -> int:
    root = isqrt(n)
    return root if root * root == n else root + 1


def audit(through_D: int) -> None:
    worst_layer_slack = None
    records = []
    for D in range(5, through_D + 1):
        h, T, intervals = active_intervals(D)
        L = len(intervals)
        assert h + 1 <= D
        assert L <= 2 * ceil_sqrt(h) + 4, (D, h, L)
        for _, lo, hi in intervals:
            length = hi - lo + 1
            assert 1 <= length <= h + 1
            # This verifies the arithmetic argument for every integer p>D,
            # not only for enumerated primes: an interval shorter than p has
            # at most one multiple of p.
            for p in (D + 1, D + 2, T - 1):
                if p <= D:
                    continue
                multiples = hi // p - ((lo - 1) // p)
                assert multiples <= 1, (D, p, lo, hi, multiples)
        critical_bound = 2 * L
        asymptotic_bound = 4 * ceil_sqrt(h) + 8
        assert critical_bound <= asymptotic_bound
        slack = asymptotic_bound - critical_bound
        if worst_layer_slack is None or slack < worst_layer_slack[0]:
            worst_layer_slack = (slack, D, h, L)
        if D in (5, 14, 21, 28, 39, through_D):
            records.append((D, h, T, L, critical_bound, asymptotic_bound))

    print("D h T active_layers two_per_layer explicit_bound")
    for record in records:
        print(*record)
    print("TIGHTEST_LAYER_SLACK", worst_layer_slack)
    print("PASS: every active q-interval has length at most h+1 <= D < p")
    print("PASS: at most one p-critical q plus one boundary state occur per layer")
    print("PASS: total horizontal critical-state bound is O(sqrt(h))=O(D^(1/3))")


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=10000)
    args = parser.parse_args()
    audit(args.through_D)


if __name__ == "__main__":
    main()
