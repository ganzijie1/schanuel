"""Finite-field anchor ranks for radial jets on the log-product curve."""

from __future__ import annotations

from math import comb

import numpy as np
from flint import nmod_mat


def monomials(degree: int):
    return [
        (i, j, u, v)
        for i in range(degree + 1)
        for j in range(degree + 1)
        for u in range(-degree, degree + 1)
        for v in range(-degree, degree + 1)
    ]


def radial_iterates(i: int, j: int, u: int, v: int, jets: int, prime: int):
    """Return coefficient dictionaries for R^q(x1^i x2^j y1^u y2^v)."""
    terms = {(i, j): 1}
    yield terms
    for _order in range(1, jets):
        updated: dict[tuple[int, int], int] = {}
        for (a, b), coefficient in terms.items():
            contributions = (
                ((a, b), coefficient * (a + b)),
                ((a + 1, b), coefficient * u),
                ((a, b + 1), coefficient * v),
            )
            for exponent, value in contributions:
                value %= prime
                if value:
                    updated[exponent] = (updated.get(exponent, 0) + value) % prime
        terms = {key: value for key, value in updated.items() if value}
        yield terms


def radial_rows(
    degree: int,
    centers: int,
    jets: int,
    prime: int,
    a_value: int = 1,
):
    basis = monomials(degree)
    rows: dict[tuple[int, int, int], dict[int, int]] = {}
    for column, (i, j, u, v) in enumerate(basis):
        iterates = list(radial_iterates(i, j, u, v, jets, prime))
        for k in range(1, centers + 1):
            torus_value = pow(2, k * u, prime) * pow(3, k * v, prime) % prime
            for order, terms in enumerate(iterates):
                for (a, b), coefficient in terms.items():
                    exponent = a - b
                    value = (
                        coefficient
                        * pow(k, a + b, prime)
                        * pow(a_value, b, prime)
                        * torus_value
                    ) % prime
                    if not value:
                        continue
                    row = rows.setdefault((k, order, exponent), {})
                    new_value = (row.get(column, 0) + value) % prime
                    if new_value:
                        row[column] = new_value
                    elif column in row:
                        del row[column]
    return basis, [row for row in rows.values() if row]


def anchor_row(basis):
    return {
        column: 1
        for column, (i, j, _u, _v) in enumerate(basis)
        if i == 0 and j == 0
    }


def dense_rank(rows: list[dict[int, int]], columns: int, prime: int) -> int:
    matrix = np.zeros((len(rows), columns), dtype=np.int64)
    for row_index, row in enumerate(rows):
        if row:
            indices = np.fromiter(row.keys(), dtype=np.int64)
            values = np.fromiter(row.values(), dtype=np.int64)
            matrix[row_index, indices] = values

    rank = 0
    for column in range(columns):
        candidates = np.flatnonzero(matrix[rank:, column])
        if not len(candidates):
            continue
        pivot = rank + int(candidates[0])
        if pivot != rank:
            matrix[[rank, pivot]] = matrix[[pivot, rank]]
        matrix[rank] = (
            matrix[rank] * pow(int(matrix[rank, column]), -1, prime) % prime
        )
        factors = matrix[rank + 1 :, column].copy()
        nonzero = np.flatnonzero(factors)
        if len(nonzero):
            target = rank + 1 + nonzero
            matrix[target] = (
                matrix[target] - factors[nonzero, None] * matrix[rank]
            ) % prime
        rank += 1
        if rank == len(rows):
            break
    return rank


def flint_rank(rows: list[dict[int, int]], columns: int, prime: int) -> int:
    """C-backed rank for the larger terminal regressions."""
    matrix = nmod_mat(len(rows), columns, prime)
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            matrix[row_index, column] = value
    return matrix.rank()


def check_top_face_case(
    degree: int, prime: int = 1_000_003, a_value: int = 1
) -> dict[str, object]:
    jets = (8 * degree * degree + 11 * degree + 4) // 4
    basis, rows = radial_rows(degree, 1, jets, prime, a_value)
    columns = len(basis)
    rank = flint_rank(rows, columns, prime)
    non_top = [index for index, (i, j, _u, _v) in enumerate(basis)
               if (i, j) != (degree, degree)]
    reindex = {column: index for index, column in enumerate(non_top)}
    restricted_rows = [
        {reindex[column]: value for column, value in row.items()
         if column in reindex}
        for row in rows
    ]
    non_top_rank = flint_rank(restricted_rows, len(non_top), prime)
    augmented = flint_rank(rows + [anchor_row(basis)], columns, prime)
    return {
        "degree": degree,
        "jets": jets,
        "columns": columns,
        "rank": rank,
        "kernel": columns - rank,
        "anchor_gain": augmented - rank,
        "non_top_columns": len(non_top),
        "non_top_rank": non_top_rank,
        "top_face_kernel_injective": non_top_rank == len(non_top),
    }


def anchor_residual_witness(
    rows: list[dict[int, int]], basis, prime: int
) -> dict[str, object]:
    """Reduce the anchor by a row-echelon basis and expose its first free term."""
    columns = len(basis)
    matrix = np.zeros((len(rows), columns), dtype=np.int64)
    for row_index, row in enumerate(rows):
        if row:
            indices = np.fromiter(row.keys(), dtype=np.int64)
            values = np.fromiter(row.values(), dtype=np.int64)
            matrix[row_index, indices] = values

    pivot_columns: list[int] = []
    rank = 0
    for column in range(columns):
        candidates = np.flatnonzero(matrix[rank:, column])
        if not len(candidates):
            continue
        pivot = rank + int(candidates[0])
        if pivot != rank:
            matrix[[rank, pivot]] = matrix[[pivot, rank]]
        matrix[rank] = (
            matrix[rank] * pow(int(matrix[rank, column]), -1, prime) % prime
        )
        factors = matrix[rank + 1 :, column].copy()
        nonzero = np.flatnonzero(factors)
        if len(nonzero):
            target = rank + 1 + nonzero
            matrix[target] = (
                matrix[target] - factors[nonzero, None] * matrix[rank]
            ) % prime
        pivot_columns.append(column)
        rank += 1
        if rank == len(rows):
            break

    residual = np.zeros(columns, dtype=np.int64)
    for column, value in anchor_row(basis).items():
        residual[column] = value
    for row, pivot_column in enumerate(pivot_columns):
        factor = int(residual[pivot_column])
        if factor:
            residual = (residual - factor * matrix[row]) % prime
    support = np.flatnonzero(residual)
    assert len(support), "anchor unexpectedly belongs to the radial row span"
    first = int(support[0])
    depth_histogram: dict[int, int] = {}
    face_histogram: dict[tuple[int, int], int] = {}
    for index in support:
        i, j, _u, _v = basis[int(index)]
        depth_histogram[i + j] = depth_histogram.get(i + j, 0) + 1
        face_histogram[(i, j)] = face_histogram.get((i, j), 0) + 1
    pivot_set = set(pivot_columns)
    free_face_histogram: dict[tuple[int, int], int] = {}
    for index, (i, j, _u, _v) in enumerate(basis):
        if index not in pivot_set:
            free_face_histogram[(i, j)] = (
                free_face_histogram.get((i, j), 0) + 1
            )
    top_degree = max(i for i, _j, _u, _v in basis)
    top_face_residual_entries = [
        (basis[int(index)][2], basis[int(index)][3], int(residual[int(index)]))
        for index in support
        if basis[int(index)][:2] == (top_degree, top_degree)
    ]
    return {
        "first_free_column": first,
        "first_free_monomial": basis[first],
        "first_residual": int(residual[first]),
        "residual_support": len(support),
        "amplitude_depth_histogram": sorted(depth_histogram.items()),
        "amplitude_face_histogram": sorted(face_histogram.items()),
        "free_column_face_histogram": sorted(free_face_histogram.items()),
        "top_face_residual_entries": top_face_residual_entries,
    }


def check_case(
    degree: int,
    centers: int,
    jets: int,
    prime: int = 1_000_003,
    a_value: int = 1,
):
    basis, rows = radial_rows(degree, centers, jets, prime, a_value)
    rank = dense_rank(rows, len(basis), prime)
    augmented = dense_rank(rows + [anchor_row(basis)], len(basis), prime)
    witness = anchor_residual_witness(rows, basis, prime)
    non_top = [index for index, (i, j, _u, _v) in enumerate(basis)
               if (i, j) != (degree, degree)]
    reindex = {column: index for index, column in enumerate(non_top)}
    restricted_rows = [
        {reindex[column]: value for column, value in row.items()
         if column in reindex}
        for row in rows
    ]
    non_top_rank = dense_rank(restricted_rows, len(non_top), prime)
    return {
        "degree": degree,
        "centers": centers,
        "jets": jets,
        "a_value": a_value,
        "columns": len(basis),
        "rows": len(rows),
        "rank": rank,
        "kernel": len(basis) - rank,
        "anchor_independent": augmented == rank + 1,
        "non_top_columns": len(non_top),
        "non_top_rank": non_top_rank,
        "top_face_kernel_injective": non_top_rank == len(non_top),
        "anchor_residual_witness": witness,
    }


def main():
    cases = (
        (1, 1, 4),
        (2, 1, 8),
        (2, 2, 7),
        (3, 2, 12),
        (3, 3, 10),
        (3, 4, 6),
        (3, 5, 6),
        (3, 6, 5),
        (3, 8, 4),
    )
    for case in cases:
        result = check_case(*case)
        print(result, flush=True)
        assert result["kernel"] > 0, result
        assert result["anchor_independent"], result
        assert result["jets"] > result["degree"], result
        assert result["rows"] == case[1] * case[2] * (2 * case[0] + case[2])
    print("log-product radial anchor ranks passed")


if __name__ == "__main__":
    main()
