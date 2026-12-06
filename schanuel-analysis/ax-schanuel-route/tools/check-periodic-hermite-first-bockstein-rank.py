#!/usr/bin/env python3
"""Hensel p^2 ranks of the Spencer-saturated periodic Hermite matrix."""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from math import isqrt
from pathlib import Path

from flint import nmod_mat


ANALYZER_PATH = Path(__file__).with_name(
    "analyze-periodic-hermite-ferrers-minors.py"
)
SPEC = spec_from_file_location("periodic_hermite_analyzer", ANALYZER_PATH)
analyzer = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(analyzer)


def primes_between(low: int, high: int) -> list[int]:
    if high <= 2:
        return []
    sieve = bytearray(b"\x01") * high
    sieve[:2] = b"\x00\x00"
    for q in range(2, isqrt(high - 1) + 1):
        if sieve[q]:
            sieve[q * q:high:q] = b"\x00" * (((high - 1 - q * q) // q) + 1)
    return [q for q in range(max(2, low + 1), high) if sieve[q]]


def ceil_two_thirds(D: int) -> int:
    h = 0
    while h**3 < D**2:
        h += 1
    return h


def saturated_matrix(D: int, h: int, p: int):
    T = analyzer.tau(D) - h
    high, matrix_p2 = analyzer.top_matrix(D, h, p * p)
    rows = []
    forced = []
    for r in range(1, matrix_p2.nrows() + 1):
        divide = p * r < T
        forced.append(divide)
        row = []
        for j in range(matrix_p2.ncols()):
            value = int(matrix_p2[r - 1, j])
            if divide:
                assert value % p == 0, (D, h, p, r, high[j], value)
                value //= p
            row.append(value % p)
        rows.append(row)
    return high, nmod_mat(rows, p), forced


def audit(through_D: int, strategy: str) -> None:
    records = []
    for D in range(4, through_D + 1):
        if strategy == "capacity-plus-one":
            h = analyzer.minimum_capacity_depth(D) + 1
        else:
            h = ceil_two_thirds(D) + 1
        T = analyzer.tau(D) - h
        R = analyzer.target_rank(D, h)
        if R == 0:
            continue
        bad = []
        tested = 0
        for p in primes_between(D, T):
            _, saturated, forced = saturated_matrix(D, h, p)
            rank = saturated.rank()
            tested += 1
            if rank != R:
                bad.append((p, rank, sum(forced)))
        records.append((D, h, T, R, tested, bad))
        print("first-Bockstein", records[-1])
    if strategy == "two-thirds-plus-one":
        assert all(not record[-1] for record in records), records
        print(
            "PASS: p^2 row quotients have full F_p rank for every tested D<p<T",
            strategy,
        )
    else:
        print("capacity-plus-one residual Bockstein failures:",
              [record for record in records if record[-1]])


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=12)
    parser.add_argument(
        "--strategy",
        choices=("capacity-plus-one", "two-thirds-plus-one"),
        default="two-thirds-plus-one",
    )
    args = parser.parse_args()
    audit(args.through_D, args.strategy)


if __name__ == "__main__":
    main()
