#!/usr/bin/env python3
"""Residual/Schur--Bockstein recurrence audits for Note 1838."""

import importlib.util
from math import factorial
from pathlib import Path

from flint import fmpz_mat


TOOLS = Path(__file__).resolve().parent


def load_module(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, TOOLS / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


NOTE1828 = load_module("check-note1828-smith-stirling-affine.py", "note1828")
NOTE1831 = load_module("check-note1831-local-bockstein-affine.py", "note1831")


def valuation(value: int, prime: int) -> int:
    value = abs(value)
    answer = 0
    while value and value % prime == 0:
        answer += 1
        value //= prime
    return answer


def normalized_endpoint(d: int, length: int) -> list[list[int]]:
    return [
        [
            NOTE1828.endpoint_entry(n, i, j) // (factorial(i) * factorial(j))
            for i in range(d + 1)
            for j in range(d + 1)
        ]
        for n in range(length)
    ]


def residual_step(
    rows: list[list[int]],
    target: list[int] | None,
    prime: int,
    precision: int,
    reverse_pivots: bool = False,
) -> tuple[int, list[list[int]], list[int] | None, bool]:
    """Split off all unit pivots, then divide the residual block by p.

    The calculation is over Z/p^precision.  It returns the unit rank,
    the residual matrix over Z/p^(precision-1), the residual target when
    it exists, and whether the target survived this lift.
    """
    assert precision >= 1
    modulus = prime**precision
    matrix = [[entry % modulus for entry in row] for row in rows]
    rhs = None if target is None else [entry % modulus for entry in target]
    row_count = len(matrix)
    column_count = len(matrix[0])
    rank = 0

    while True:
        candidates = [
            (i, j)
            for i in range(rank, row_count)
            for j in range(rank, column_count)
            if matrix[i][j] % prime
        ]
        if not candidates:
            break
        pivot_i, pivot_j = candidates[-1] if reverse_pivots else candidates[0]
        matrix[rank], matrix[pivot_i] = matrix[pivot_i], matrix[rank]
        if rhs is not None:
            rhs[rank], rhs[pivot_i] = rhs[pivot_i], rhs[rank]
        if pivot_j != rank:
            for row in matrix:
                row[rank], row[pivot_j] = row[pivot_j], row[rank]

        inverse = pow(matrix[rank][rank], -1, modulus)
        matrix[rank] = [(entry * inverse) % modulus for entry in matrix[rank]]
        if rhs is not None:
            rhs[rank] = rhs[rank] * inverse % modulus

        for i in range(row_count):
            if i == rank:
                continue
            multiplier = matrix[i][rank]
            matrix[i] = [
                (matrix[i][j] - multiplier * matrix[rank][j]) % modulus
                for j in range(column_count)
            ]
            if rhs is not None:
                rhs[i] = (rhs[i] - multiplier * rhs[rank]) % modulus

        for j in range(column_count):
            if j == rank:
                continue
            multiplier = matrix[rank][j]
            for i in range(row_count):
                matrix[i][j] = (
                    matrix[i][j] - multiplier * matrix[i][rank]
                ) % modulus
        rank += 1

    next_modulus = prime ** (precision - 1)
    residual = [
        [
            (matrix[i][j] // prime) % next_modulus
            for j in range(rank, column_count)
        ]
        for i in range(rank, row_count)
    ]
    if rhs is None:
        return rank, residual, None, True

    tail = rhs[rank:]
    survives = all(entry % prime == 0 for entry in tail)
    residual_rhs = (
        [entry // prime % next_modulus for entry in tail] if survives else None
    )
    return rank, residual, residual_rhs, survives


def residual_profile(
    rows: list[list[int]], prime: int, precision: int
) -> list[int]:
    profile = []
    current = rows
    for remaining_precision in range(precision, 0, -1):
        if not current:
            break
        rank, current, _, _ = residual_step(
            current, None, prime, remaining_precision
        )
        profile.append(rank)
    return profile


def affine_failure_layer(
    rows: list[list[int]], target: list[int], prime: int, precision: int
) -> int | None:
    current_rows = rows
    current_target = target
    for layer, remaining_precision in enumerate(range(precision, 0, -1), 1):
        if not current_rows:
            return None
        _, current_rows, next_target, survives = residual_step(
            current_rows, current_target, prime, remaining_precision
        )
        if not survives:
            return layer
        assert next_target is not None
        current_target = next_target
    return None


def smith_profile(rows: list[list[int]], prime: int) -> list[int]:
    smith = fmpz_mat(rows).snf()
    exponents = [valuation(int(smith[i, i]), prime) for i in range(len(rows))]
    top = max(exponents, default=0)
    return [sum(exponent == layer for exponent in exponents) for layer in range(top + 1)]


def audit_scalar_cancellation() -> None:
    # The cancelling p=5 minor of Note 1837 has Smith exponents 0,0,0,1.
    columns = ((0, 0), (0, 1), (1, 0), (1, 1))
    rows = [
        [
            NOTE1828.endpoint_entry(n, i, j) // (factorial(i) * factorial(j))
            for i, j in columns
        ]
        for n in range(4)
    ]
    assert int(fmpz_mat(rows).det()) == 20
    assert residual_profile(rows, 5, 3)[:2] == [3, 1]
    rank, residual, _, _ = residual_step(rows, None, 5, 3)
    assert rank == 3
    assert len(residual) == len(residual[0]) == 1
    assert residual[0][0] % 5 != 0


def audit_smith_recurrence() -> None:
    for d, length, prime, precision in ((3, 14, 3, 4), (5, 31, 3, 4)):
        rows = normalized_endpoint(d, length)
        assert residual_profile(rows, prime, precision)[:2] == smith_profile(
            rows, prime
        )


def audit_nonclosure_and_pivot_dependence() -> None:
    rows = normalized_endpoint(3, 14)
    lex_rank, lex, _, _ = residual_step(rows, None, 3, 4)
    rev_rank, rev, _, _ = residual_step(rows, None, 3, 4, reverse_pivots=True)
    assert lex_rank == rev_rank == 13
    assert [[entry % 3 for entry in row] for row in lex] == [[1, 2, 1]]
    assert [[entry % 3 for entry in row] for row in rev] == [[0, 2, 0]]

    # A standard endpoint jet beginning in derivative order zero has just
    # one nonzero entry in its zero-th row.  The lexicographic residual has
    # three, so literal Ferrers/Stirling closure fails.  The second result
    # also records that a residual representative is not pivot canonical.
    assert sum(entry % 3 != 0 for entry in lex[0]) == 3
    assert sum(entry % 3 != 0 for entry in rev[0]) == 1


def audit_affine_target() -> None:
    for d, length, prime, precision, expected in (
        (4, 21, 3, 6, 2),
        (8, 66, 5, 4, 2),
    ):
        rows, target, _ = NOTE1831.endpoint_system(
            d, length, prime, precision
        )
        assert affine_failure_layer(rows, target, prime, precision) == expected


def main() -> None:
    audit_scalar_cancellation()
    audit_smith_recurrence()
    audit_nonclosure_and_pivot_dependence()
    audit_affine_target()
    print(
        "PASS: Schur--Bockstein residual ranks reproduce Smith layers and "
        "affine failures; literal endpoint closure is pivot-dependent and false"
    )


if __name__ == "__main__":
    main()
