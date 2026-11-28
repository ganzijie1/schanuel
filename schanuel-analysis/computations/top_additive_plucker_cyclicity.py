"""Exact finite audits of the top-additive Plucker curve."""

from __future__ import annotations

import random

from flint import fmpz_mat, nmod_mat

from common_spectral_pascal_operator import additive_matrices, right_operators


MODULUS = 1_000_003


def balanced_top_chart(n: int) -> tuple[int, ...]:
    columns = []
    for jet in range(n):
        if n % 2 and jet == n - 1:
            node = 0
        else:
            node = 1 + jet % 2
        columns.extend((node * n + jet) * 2 + epsilon for epsilon in range(2))
    return tuple(columns)


def modular_evaluation_row(additive, additive_b, columns, degree: int) -> list[int]:
    row_count = additive.rows
    values = []
    for value in range(degree + 1):
        matrix = [
            [
                int(additive[row, column] + value * additive_b[row, column])
                % MODULUS
                for column in columns
            ]
            for row in range(row_count)
        ]
        values.append(int(nmod_mat(matrix, MODULUS).det()))
    return values


def select_charts(n: int, ratio: int, sample_limit: int = 30_000):
    additive = additive_matrices(n)[-1]
    _, _, spectral = right_operators(n, ratio)
    additive_b = additive * spectral
    row_count = 2 * n
    column_count = 6 * n
    rng = random.Random(10_000 * n + ratio)
    candidates = [
        tuple(range(start, start + row_count))
        for start in range(column_count - row_count + 1)
    ]
    candidates.extend(
        tuple(sorted(rng.sample(range(column_count), row_count)))
        for _ in range(sample_limit)
    )

    selected = []
    evaluation_rows = []
    rank = 0
    for checked, columns in enumerate(candidates, start=1):
        values = modular_evaluation_row(
            additive, additive_b, columns, row_count
        )
        new_rank = nmod_mat(evaluation_rows + [values], MODULUS).rank()
        if new_rank == rank:
            continue
        selected.append(columns)
        evaluation_rows.append(values)
        rank = new_rank
        if rank == row_count + 1:
            return additive, additive_b, selected, checked
    return additive, additive_b, selected, len(candidates)


def exact_evaluation_determinant(additive, additive_b, selected) -> int:
    degree = additive.rows
    rows = []
    for columns in selected:
        values = []
        for value in range(degree + 1):
            matrix = fmpz_mat(
                [
                    [
                        int(
                            additive[row, column]
                            + value * additive_b[row, column]
                        )
                        for column in columns
                    ]
                    for row in range(degree)
                ]
            )
            values.append(int(matrix.det()))
        rows.append(values)
    return int(fmpz_mat(rows).det()) if len(rows) == degree + 1 else 0


def verify(max_n: int = 8) -> None:
    for n in range(1, max_n + 1):
        if n >= 2:
            additive = additive_matrices(n)[-1]
            chart = balanced_top_chart(n)
            assert additive[:, chart].det(method="domain-ge") != 0
            occupancies = {}
            for column in chart:
                block = (column // (2 * n), column % 2)
                occupancies[block] = occupancies.get(block, 0) + 1
            assert max(occupancies.values()) <= n // 2
        for ratio in (1, 2):
            additive, additive_b, selected, checked = select_charts(n, ratio)
            exact = exact_evaluation_determinant(
                additive, additive_b, selected
            )
            expected_full = ratio != 1 or n >= 2
            assert (len(selected) == 2 * n + 1) == expected_full
            assert (exact != 0) == expected_full
            print(
                f"n={n} q={ratio}: rank={len(selected)}/{2*n+1} "
                f"checked={checked} exact_nonzero={exact != 0}"
            )


if __name__ == "__main__":
    verify()
