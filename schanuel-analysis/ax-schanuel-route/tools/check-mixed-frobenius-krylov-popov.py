#!/usr/bin/env python3
"""Shifted Newton-Popov audit for the mixed Frobenius/Krylov family."""

from __future__ import annotations

from argparse import ArgumentParser
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load(name: str, filename: str):
    spec = spec_from_file_location(name, HERE / filename)
    module = module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


BOCK = load("mixed_popov_bockstein", "check-periodic-hermite-first-bockstein-rank.py")
NEWTON = load("mixed_popov_newton", "check-full-newton-difference-normal-form.py")


def newton_high_rows(D: int, p: int):
    h = BOCK.ceil_two_thirds(D) + 1
    labels, matrix, forced = BOCK.saturated_matrix(D, h, p)
    index = {label: i for i, label in enumerate(labels)}
    rows = [[0] * len(labels) for _ in range(matrix.nrows())]
    for column, (q, v) in enumerate(labels):
        for w, coefficient in enumerate(NEWTON.ordinary_power_in_newton(D, 0, v)):
            target = (q, w)
            if coefficient and target in index:
                target_column = index[target]
                for row in range(matrix.nrows()):
                    rows[row][target_column] = (
                        rows[row][target_column]
                        + int(matrix[row, column]) * int(coefficient)
                    ) % p
    return labels, rows, forced


def schreyer_order(labels: list[tuple[int, int]]) -> list[int]:
    # Shift of layer v is v, so polynomial K-degree q has shifted degree q+v.
    # On ties, the higher Newton layer is the larger module position.
    return sorted(
        range(len(labels)),
        key=lambda j: (labels[j][0] + labels[j][1], labels[j][1], labels[j][0]),
        reverse=True,
    )


def raw_leading_positions(labels, rows):
    order = schreyer_order(labels)
    return [next(labels[j] for j in order if row[j]) for row in rows]


def shifted_popov(labels, rows, p: int):
    """Scalar row Popov/RREF in the shifted Newton-Schreyer order."""
    matrix = [row[:] for row in rows]
    rank = len(matrix)
    transform = [[int(i == j) for j in range(rank)] for i in range(rank)]
    pivot_row = 0
    pivots = []
    for column in schreyer_order(labels):
        selected = next(
            (i for i in range(pivot_row, rank) if matrix[i][column] % p), None
        )
        if selected is None:
            continue
        matrix[pivot_row], matrix[selected] = matrix[selected], matrix[pivot_row]
        transform[pivot_row], transform[selected] = (
            transform[selected], transform[pivot_row]
        )
        inverse = pow(matrix[pivot_row][column], -1, p)
        matrix[pivot_row] = [(inverse * x) % p for x in matrix[pivot_row]]
        transform[pivot_row] = [(inverse * x) % p for x in transform[pivot_row]]
        for i in range(rank):
            if i == pivot_row or not matrix[i][column]:
                continue
            scalar = matrix[i][column]
            matrix[i] = [
                (x - scalar * y) % p
                for x, y in zip(matrix[i], matrix[pivot_row])
            ]
            transform[i] = [
                (x - scalar * y) % p
                for x, y in zip(transform[i], transform[pivot_row])
            ]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == rank:
            break
    assert pivot_row == rank
    leading = [labels[column] for column in pivots]
    assert len(set(leading)) == rank
    # Distinct leading monomials give the scalar predictable-leading-monomial
    # property immediately.
    return leading, transform, matrix


def profile(D: int, p: int):
    labels, rows, forced = newton_high_rows(D, p)
    raw = raw_leading_positions(labels, rows)
    leading, transform, reduced = shifted_popov(labels, rows, p)
    degrees = tuple(q + v for q, v in leading)
    return forced, raw, leading, degrees, transform, reduced


def audit_minimal_failures() -> None:
    first_prime_dependent = None
    first_raw_collision = None
    for D in range(5, 13):
        h = BOCK.ceil_two_thirds(D) + 1
        T = BOCK.analyzer.tau(D) - h
        patterns = {}
        for p in BOCK.primes_between(D, T):
            forced, raw, leading, _, _, _ = profile(D, p)
            patterns.setdefault(tuple(leading), []).append(p)
            if len(set(raw)) < len(raw) and first_raw_collision is None:
                first_raw_collision = (D, p, forced, raw)
        if len(patterns) > 1 and first_prime_dependent is None:
            first_prime_dependent = (D, patterns)

    assert first_prime_dependent == (
        7,
        {((19, 1),): [11], ((16, 3),): [13]},
    )
    assert first_raw_collision == (
        12,
        13,
        [True, True, True],
        [(47, 2), (44, 4), (44, 4)],
    )


def audit_D21() -> None:
    expected_common = [(129, 3), (131, 1), (128, 3), (129, 2)]
    all_patterns = {}
    for p in BOCK.primes_between(21, 123):
        forced, raw, leading, degrees, transform, _ = profile(21, p)
        assert leading[:4] == expected_common, (p, leading)
        all_patterns[p] = (forced, leading, degrees, transform)

    forced, leading, degrees, transform = (
        all_patterns[41][0],
        all_patterns[41][1],
        all_patterns[41][2],
        all_patterns[41][3],
    )
    assert forced == [True, True, False, False, False]
    assert leading == expected_common + [(123, 0)]
    assert degrees == (132, 132, 131, 131, 123)
    # The boundary pivot is the original third row, up to normalization.
    assert transform[4] == [0, 0, 35, 0, 0]

    forced, leading, degrees, transform = (
        all_patterns[73][0],
        all_patterns[73][1],
        all_patterns[73][2],
        all_patterns[73][3],
    )
    assert forced == [True, False, False, False, False]
    assert leading == expected_common + [(125, 5)]
    assert degrees == (132, 132, 131, 131, 130)
    # This is the genuine rows 2+4 coupling from Note 1553.
    assert transform[4] == [0, 20, 0, 28, 0]

    generic = expected_common + [(130, 1)]
    exceptional = {
        31: (124, 0),
        41: (123, 0),
        43: (129, 0),
        73: (125, 5),
    }
    for p, (_, leading, _, _) in all_patterns.items():
        assert leading == (
            expected_common + [exceptional[p]] if p in exceptional else generic
        )


def main() -> None:
    parser = ArgumentParser()
    parser.parse_args()
    audit_minimal_failures()
    audit_D21()
    print("PASS: shifted Newton row reduction has distinct leading positions and scalar PLM")
    print("PASS: prime-independent leading positions first fail at D=7 (p=11 versus p=13)")
    print("PASS: raw mixed generators first fail weak Popov at D=12,p=13")
    print("PASS: D=21,p=41 boundary pivot and p=73 rows-2/4 coupling are exact")


if __name__ == "__main__":
    main()
