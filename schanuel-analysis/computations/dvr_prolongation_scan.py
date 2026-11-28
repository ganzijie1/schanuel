"""Exact DVR tests for the first-prolongation determinantal-divisor target."""

from __future__ import annotations

from itertools import combinations, product

import sympy as sp


T = sp.symbols("T")


def prolongation(rows: sp.Matrix) -> sp.Matrix:
    zero = sp.zeros(1, rows.cols)
    blocks = [rows[0, :].row_join(zero)]
    for index in range(1, rows.rows):
        blocks.append(rows[index, :].row_join(rows[index - 1, :]))
    blocks.append(zero.row_join(rows[-1, :]))
    return sp.Matrix.vstack(*blocks)


def determinantal_order(matrix: sp.Matrix) -> int:
    rank = matrix.rows
    orders = []
    for selected in combinations(range(matrix.cols), rank):
        determinant = sp.Poly(sp.expand(matrix[:, selected].det()), T)
        if determinant.is_zero:
            continue
        orders.append(min(monomial[0] for monomial, _ in determinant.terms()))
    if not orders:
        raise ValueError("matrix does not have full row rank over Q(T)")
    return min(orders)


def exhaustive_binary() -> None:
    row_count = column_count = 3
    coefficients = [
        [1 + ((5 * i + 7 * j) % 11) for j in range(column_count)]
        for i in range(row_count)
    ]
    smallest = (10**9, None)
    largest = (-10**9, None)
    histogram: dict[int, int] = {}
    for pattern in product(range(2), repeat=row_count * column_count):
        if min(pattern) == max(pattern):
            continue
        rows = sp.Matrix(
            [
                [
                    coefficients[i][j] * T ** pattern[i * column_count + j]
                    for j in range(column_count)
                ]
                for i in range(row_count)
            ]
        )
        full = prolongation(rows)
        order_b = determinantal_order(full[1:, :])
        order_a = determinantal_order(full)
        defect = order_a - order_b
        histogram[defect] = histogram.get(defect, 0) + 1
        if defect < smallest[0]:
            smallest = (defect, pattern)
        if defect > largest[0]:
            largest = (defect, pattern)
    print(f"DVR defects histogram={histogram}")
    print(f"smallest={smallest[0]} pattern={smallest[1]}")
    print(f"largest={largest[0]} pattern={largest[1]}")
    assert smallest[0] >= 0
    assert largest[0] <= 1


def cancellation_counterexample() -> None:
    """Entrywise valuation width cannot control residue-field cancellation."""
    for order in (1, 2, 5):
        rows = sp.Matrix([[1, 1], [1, 1 + T**order]])
        full = prolongation(rows)
        order_b = determinantal_order(full[1:, :])
        order_a = determinantal_order(full)
        defect = order_a - order_b
        print(
            f"cancellation n={order}: d(B)={order_b} d(A)={order_a} "
            f"defect={defect} entry-width=0"
        )
        assert defect == order


if __name__ == "__main__":
    exhaustive_binary()
    cancellation_counterexample()
