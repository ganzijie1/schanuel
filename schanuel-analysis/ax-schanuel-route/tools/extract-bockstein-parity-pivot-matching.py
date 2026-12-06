#!/usr/bin/env python3
"""Extract canonical odd/even pivot matchings in the first Bockstein block.

The labels are Ferrers boundary coordinates (v, e), where
e=lambda_v-1-q is the distance from the right endpoint of row v.  We use
the first prime D<p<T and the genuine p^2 divided matrix, not a support
surrogate.
"""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from math import isqrt
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


analyzer = load("periodic_hermite_analyzer", "analyze-periodic-hermite-ferrers-minors.py")
bockstein = load("periodic_hermite_bockstein", "check-periodic-hermite-first-bockstein-rank.py")


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % q for q in range(2, isqrt(n) + 1))


def first_prime_between(low: int, high: int) -> int | None:
    return next((p for p in range(low + 1, high) if is_prime(p)), None)


def row_submatrix(matrix: nmod_mat, rows: list[int]) -> nmod_mat:
    return nmod_mat(
        [[matrix[i, j] for j in range(matrix.ncols())] for i in rows],
        matrix.modulus(),
    )


def canonical_pivots(matrix: nmod_mat) -> list[int]:
    pivots: list[int] = []
    rank = 0
    for column in range(matrix.ncols()):
        candidate = nmod_mat(
            [[matrix[i, j] for j in pivots + [column]]
             for i in range(matrix.nrows())],
            matrix.modulus(),
        )
        following = candidate.rank()
        if following > rank:
            pivots.append(column)
            rank = following
        if rank == matrix.nrows():
            break
    return pivots


def audit(start_D: int, through_D: int) -> None:
    for D in range(start_D, through_D + 1):
        h = bockstein.ceil_two_thirds(D) + 1
        T = analyzer.tau(D) - h
        R = analyzer.target_rank(D, h)
        p = first_prime_between(D, T)
        if p is None or R == 0:
            continue
        high, matrix, forced = bockstein.saturated_matrix(D, h, p)
        m_p = sum(forced)
        assert forced == [True] * m_p + [False] * (R - m_p)
        widths = analyzer.lengths(D)
        labels = [(v, widths[v] - 1 - q) for q, v in high]
        record = []
        for parity in (1, 0):
            rows = [r - 1 for r in range(1, m_p + 1) if r % 2 == parity]
            block = row_submatrix(matrix, rows)
            pivots = canonical_pivots(block)
            assert len(pivots) == len(rows), (D, p, parity, block.rank())
            record.append(("odd" if parity else "even",
                           [r + 1 for r in rows],
                           [labels[j] for j in pivots]))
        print((D, h, T, R, p, m_p, record), flush=True)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--start-D", type=int, default=5)
    parser.add_argument("--through-D", type=int, default=30)
    args = parser.parse_args()
    audit(args.start_D, args.through_D)


if __name__ == "__main__":
    main()
