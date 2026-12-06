#!/usr/bin/env python3
"""Modulo-p^2 scan of the rowwise Spencer-saturated normal matrix."""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from flint import nmod_mat


BASE_PATH = Path(__file__).with_name("check-normal-symbol-periodic-hermite-reduction.py")
SPEC = spec_from_file_location("normal_symbol_reduction", BASE_PATH)
base = module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(base)


def ceil_two_thirds(D: int) -> int:
    h = 0
    while h**3 < D**2:
        h += 1
    return h


def primes_upto(n: int) -> list[int]:
    return [
        q for q in range(2, n + 1)
        if all(q % d for d in range(2, int(q**0.5) + 1))
    ]


def hensel_inverse(raw: list[list[int]], p: int):
    modulus = p * p
    n = len(raw)
    inverse_p = nmod_mat([[x % p for x in row] for row in raw], p).inv()
    matrix = nmod_mat(raw, modulus)
    lift = nmod_mat(
        [[int(inverse_p[i, j]) for j in range(n)] for i in range(n)], modulus
    )
    identity = nmod_mat(
        [[1 if i == j else 0 for j in range(n)] for i in range(n)], modulus
    )
    lift = lift * (2 * identity - matrix * lift)
    assert matrix * lift == identity
    return lift


def saturated_rank(D: int, h: int, p: int) -> tuple[int, int]:
    T = base.tau(D) - h
    R = (T - 1) // (D + 1)
    modulus = p * p
    cols = base.columns(D)
    mons = [
        (q, v) for v, width in enumerate(base.lengths(D)) for q in range(width)
    ]
    raw = [
        [
            base.falling(q, i)
            * pow(k, q - i, modulus)
            * pow(s, v, modulus)
            % modulus
            if q >= i
            else 0
            for s, k, i in cols
        ]
        for q, v in mons
    ]
    inverse = hensel_inverse(raw, p)
    symbols = nmod_mat(
        [[1 if i == r else 0 for s, k, i in cols] for r in range(1, R + 1)],
        modulus,
    )
    coefficients = symbols * inverse
    high = [j for j, (q, v) in enumerate(mons) if q + v >= T]
    rows = []
    for row_index in range(R):
        values = [int(coefficients[row_index, j]) for j in high]
        if p * (row_index + 1) < T:
            assert all(value % p == 0 for value in values)
            values = [(value // p) % p for value in values]
        else:
            values = [value % p for value in values]
        rows.append(values)
    return nmod_mat(rows, p).rank(), R


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--from-D", type=int, default=9)
    parser.add_argument("--through-D", type=int, default=12)
    args = parser.parse_args()
    for D in range(args.from_D, args.through_D + 1):
        h = ceil_two_thirds(D)
        T = base.tau(D) - h
        failures = []
        for p in primes_upto(T - 1):
            if p <= D:
                continue
            rank, R = saturated_rank(D, h, p)
            if rank != R:
                failures.append((p, rank, R))
        assert not failures, (D, failures)
        print(f"D={D} h={h} T={T}: all D<p<T saturated Bockstein ranks pass")
    print("PASS: rowwise p-division restores full rank in the tested factorial range")


if __name__ == "__main__":
    main()
