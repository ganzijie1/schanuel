#!/usr/bin/env python3
"""Dimension reduction and finite defect spectra for Note 1563."""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from math import comb, isqrt
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


NF = load("full_newton_nf_1563", "check-full-newton-difference-normal-form.py")
FM = load("frobenius_nf_1563", "check-frobenius-powers-after-full-newton-reduction.py")
RIM = load("high_rim_1563", "check-high-rim-horizontal-morse-compression.py")


def primes_between(low: int, high: int) -> list[int]:
    if high <= 2:
        return []
    sieve = bytearray(b"\x01") * high
    sieve[:2] = b"\x00\x00"
    for q in range(2, isqrt(high - 1) + 1):
        if sieve[q]:
            sieve[q * q:high:q] = b"\x00" * (((high - 1 - q * q) // q) + 1)
    return [q for q in range(low + 1, high) if sieve[q]]


def rank_mod(matrix: list[list[int]], p: int, columns=None) -> int:
    if columns is None:
        columns = range(len(matrix[0]) if matrix else 0)
    A = [[row[j] % p for j in columns] for row in matrix]
    rows = len(A)
    cols = len(A[0]) if rows else 0
    rank = 0
    for col in range(cols):
        pivot = next((i for i in range(rank, rows) if A[i][col]), None)
        if pivot is None:
            continue
        A[rank], A[pivot] = A[pivot], A[rank]
        inverse = pow(A[rank][col], -1, p)
        A[rank] = [(inverse * x) % p for x in A[rank]]
        for i in range(rank + 1, rows):
            if A[i][col]:
                scalar = A[i][col]
                A[i] = [
                    (x - scalar * y) % p for x, y in zip(A[i], A[rank])
                ]
        rank += 1
        if rank == rows:
            break
    return rank


def forward_difference(q: int, p: int) -> list[int]:
    return [comb(q, j) % p for j in range(q)] or [0]


def source_to_target_newton(D: int, p: int) -> list[list[int]]:
    """Expansion of N_v^D in the shifted target Newton basis."""
    source_nodes = NF.central_order(D)
    target_nodes = [x + 1 for x in NF.central_order(D - 1)]
    answer = []
    for v in range(D + 1):
        values = []
        for x in target_nodes:
            value = 1
            for root in source_nodes[:v]:
                value = value * (x - root) % p
            values.append(value)
        coefficients = []
        divided = values
        for order in range(len(target_nodes)):
            coefficients.append(divided[0])
            divided = [
                (divided[i + 1] - divided[i])
                * pow((target_nodes[i + order + 1] - target_nodes[i]) % p, -1, p)
                % p
                for i in range(len(divided) - 1)
            ]
        answer.append(coefficients)
    return answer


def moving_matrix(D: int, p: int):
    source = NF.high_monomials(D)
    target = NF.high_monomials(D - 1)
    target_index = {cell: i for i, cell in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    relations = FM.groebner_relations(D - 1, p)
    expansions = source_to_target_newton(D, p)
    differences = {q: forward_difference(q, p) for q, _ in source}
    for column, (q, v) in enumerate(source):
        layers = {
            w: [(coefficient * x) % p for x in differences[q]]
            for w, coefficient in enumerate(expansions[v])
            if coefficient
        }
        for w in range(D):
            relation = relations[w]
            quotient, remainder = FM.divmod_monic(
                layers.get(w, [0]), relation[0], p
            )
            layers[w] = remainder
            if any(quotient):
                for u in range(w + 1, D):
                    layers[u] = FM.add(
                        layers.get(u, [0]),
                        FM.mul(quotient, relation[u - w], p), p, -1
                    )
        for w, polynomial in layers.items():
            for k, coefficient in enumerate(polynomial):
                row = target_index.get((k, w))
                if row is not None:
                    matrix[row][column] = coefficient
    return source, target, matrix


def noncritical_columns(source: list[tuple[int, int]], p: int) -> list[int]:
    lower = {}
    for q, v in source:
        lower[v] = min(lower.get(v, q), q)
    return [
        j for j, (q, v) in enumerate(source)
        if q != lower[v] and q % p != 0
    ]


def active_size(D: int) -> tuple[int, int]:
    _, _, intervals = RIM.active_intervals(D)
    return sum(hi - lo + 1 for _, lo, hi in intervals), len(intervals)


def audit_window_bound(through_D: int) -> None:
    worst = (0.0, None)
    for D in range(5, through_D + 1):
        source, layers = active_size(D)
        target, _ = active_size(D - 1)
        assert max(0, source - target) <= 2 * layers
        ratio = max(0, source - target) / layers
        if ratio > worst[0]:
            worst = (ratio, (D, source, target, layers))
    print("window-bound worst ratio and witness:", worst)


def audit_pair_graded_obstruction() -> None:
    D, p = 12, 13
    source, target, matrix = moving_matrix(D, p)
    observed = []
    for v in (0, 2, 4, 6):
        columns = [j for j, (_, layer) in enumerate(source) if layer in (v, v + 1)]
        rows = [i for i, (_, layer) in enumerate(target) if layer in (v - 1, v)]
        block = [[matrix[i][j] for j in columns] for i in rows]
        rank = rank_mod(block, p)
        observed.append((v, len(columns) - rank, len(rows) - rank))
    assert observed == [(0, 8, 0), (2, 6, 5), (4, 4, 5), (6, 1, 2)]
    print("D=12,p=13 pair-graded (v,nullity,cokernel):", observed)


def audit_spectra(through_D: int) -> None:
    print("D L source target max-null max-coker max-epsilon worst-suffix-coker max-prefix-increment")
    for D in range(5, through_D + 1):
        _, T = NF.cutoff(D)
        records = []
        maximum_suffix_cokernel = 0
        maximum_prefix_increment = 0
        for p in primes_between(D, T):
            source, target, matrix = moving_matrix(D, p)
            rank = rank_mod(matrix, p)
            matched = noncritical_columns(source, p)
            matched_rank = rank_mod(matrix, p, matched)
            nullity = len(source) - rank
            cokernel = len(target) - rank
            epsilon = len(matched) - matched_rank
            assert epsilon <= nullity
            assert nullity == len(source) - len(target) + cokernel
            records.append((nullity, cokernel, epsilon))

            active = sorted(set(v for _, v in source) | set(v for _, v in target))
            for v in active:
                columns = [j for j, (_, layer) in enumerate(source) if layer >= v]
                rows = [i for i, (_, layer) in enumerate(target)
                        if layer >= max(0, v - 1)]
                block = [[matrix[i][j] for j in columns] for i in rows]
                block_rank = rank_mod(block, p)
                maximum_suffix_cokernel = max(
                    maximum_suffix_cokernel, len(rows) - block_rank
                )

            previous_cokernel = 0
            for w in sorted(set(v for _, v in target)):
                columns = [j for j, (_, layer) in enumerate(source)
                           if layer <= w + 1]
                rows = [i for i, (_, layer) in enumerate(target) if layer <= w]
                block = [[matrix[i][j] for j in columns] for i in rows]
                current_cokernel = len(rows) - rank_mod(block, p)
                assert current_cokernel >= previous_cokernel
                maximum_prefix_increment = max(
                    maximum_prefix_increment,
                    current_cokernel - previous_cokernel,
                )
                previous_cokernel = current_cokernel
        size, layers = active_size(D)
        target_size, _ = active_size(D - 1)
        assert size == len(source) and target_size == len(target)
        assert max(x[2] for x in records) <= layers  # finite audit only
        print(D, layers, size, target_size,
              max(x[0] for x in records), max(x[1] for x in records),
              max(x[2] for x in records), maximum_suffix_cokernel,
              maximum_prefix_increment)
        assert maximum_prefix_increment <= 3  # finite audit only


def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--through-D", type=int, default=20)
    parser.add_argument("--window-through-D", type=int, default=10000)
    args = parser.parse_args()
    audit_window_bound(args.window_through_D)
    audit_pair_graded_obstruction()
    audit_spectra(args.through_D)
    print("PASS: epsilon <= full nullity and rank-nullity identities hold exactly")
    print("PASS (finite only): epsilon <= active layers through the scanned degree")


if __name__ == "__main__":
    main()
