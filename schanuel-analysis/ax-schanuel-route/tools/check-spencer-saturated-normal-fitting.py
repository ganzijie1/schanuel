#!/usr/bin/env python3
"""Exact finite checks for the Spencer-saturated normal Fitting conjecture."""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


EXACT_PATH = Path(__file__).with_name("exact-normal-symbol-fitting-gcd.py")
SPEC = spec_from_file_location("exact_normal_symbol_fitting", EXACT_PATH)
exact = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(exact)
scan = exact.scan


def primes_upto(n: int) -> list[int]:
    return scan.primes_upto(n)


def forced_large_part(D: int, T: int, R: int) -> int:
    value = 1
    for r in range(1, R + 1):
        for p in primes_upto(T - 1):
            if p > D and p * r < T:
                value *= p
    return value


def main() -> None:
    records = []
    for D in range(4, 11):
        h = scan.ceil_two_thirds(D)
        T = scan.tau(D) - h
        R = scan.packet_size(D, h)
        M = exact.reduced_matrix(D, h)
        denominator, delta, large_part, factors, smith = exact.fitting_data(M, D)
        forced = forced_large_part(D, T, R)
        assert large_part == forced
        diagonal = [abs(int(smith[i, i])) for i in range(M.nrows())]
        assert delta == __import__("math").prod(diagonal)
        records.append((D, h, T, R, denominator, large_part, factors))
    for record in records:
        print("Spencer-saturated Fitting equality", record)
    print("PASS: exact forced large-prime Fitting part for D=4..10")


if __name__ == "__main__":
    main()
