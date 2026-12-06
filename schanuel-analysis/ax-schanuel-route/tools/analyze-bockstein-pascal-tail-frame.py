#!/usr/bin/env python3
"""Test a prime-independent Pascal frame on each high Ferrers K-tail."""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from math import comb
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


bock = load("bock", "check-periodic-hermite-first-bockstein-rank.py")
an = bock.analyzer


def select(matrix, columns):
    return nmod_mat(
        [[int(matrix[i, j]) for j in columns]
         for i in range(matrix.nrows())],
        matrix.modulus(),
    )


def pascal_tail_frame(high, p: int):
    """Block diagonal inverse Hasse-evaluation frame at K=1."""
    size = len(high)
    frame = [[0] * size for _ in range(size)]
    by_v = {}
    for index, (q, v) in enumerate(high):
        by_v.setdefault(v, []).append((q, index))
    for entries in by_v.values():
        entries.sort()
        qs = [q for q, _ in entries]
        indices = [index for _, index in entries]
        assert qs == list(range(qs[0], qs[0] + len(qs)))
        evaluation = nmod_mat(
            [[comb(q, derivative) % p for q in qs]
             for derivative in range(len(qs))],
            p,
        )
        assert int(evaluation.det()) % p in (1, p - 1)
        inverse = evaluation.inv()
        for a, row in enumerate(indices):
            for b, column in enumerate(indices):
                frame[row][column] = int(inverse[a, b])
    return nmod_mat(frame, p)


def first_common_minor(matrices):
    if not matrices:
        return (), 0
    sample = next(iter(matrices.values()))
    checked = 0
    for columns in combinations(range(sample.ncols()), sample.nrows()):
        checked += 1
        if all(select(matrix, columns).rank() == matrix.nrows()
               for matrix in matrices.values()):
            return columns, checked
    return (), checked


def common_greedy(matrices, order):
    if not matrices:
        return ()
    target = next(iter(matrices.values())).nrows()
    chosen = []
    old_ranks = {p: 0 for p in matrices}
    for column in order:
        new_ranks = {
            p: select(matrix, chosen + [column]).rank()
            for p, matrix in matrices.items()
        }
        if all(new_ranks[p] > old_ranks[p] for p in matrices):
            chosen.append(column)
            old_ranks = new_ranks
        if len(chosen) == target:
            break
    return tuple(chosen)


def audit(through_D: int, exhaustive_through: int) -> None:
    records = []
    for D in range(5, through_D + 1):
        h = bock.ceil_two_thirds(D) + 1
        T = an.tau(D) - h
        matrices = {}
        labels = None
        for p in bock.primes_between(D, T):
            high, matrix, _ = bock.saturated_matrix(D, h, p)
            labels = high
            matrices[p] = matrix * pascal_tail_frame(high, p)
            assert matrices[p].rank() == matrix.nrows()
        order = list(range(len(labels))) if labels is not None else []
        greedy_columns = common_greedy(matrices, order)
        greedy = tuple(labels[j] for j in greedy_columns) if labels is not None else ()
        if D <= exhaustive_through:
            columns, checked = first_common_minor(matrices)
            chosen = tuple(labels[j] for j in columns) if labels is not None else ()
        else:
            chosen, checked = (), 0
        record = (D, len(matrices), greedy, chosen, checked)
        records.append(record)
        print("Pascal-tail", record)
    d14 = next(record for record in records if record[0] == 14)
    print("D=14 common Pascal-frame minor:", d14)


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=30)
    parser.add_argument("--exhaustive-through", type=int, default=18)
    args = parser.parse_args()
    audit(args.through_D, args.exhaustive_through)


if __name__ == "__main__":
    main()
