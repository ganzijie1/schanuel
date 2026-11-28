"""Tropical slope scans for the first-prolongation Plucker quotient."""

from __future__ import annotations

from itertools import combinations, product
from math import log
from random import Random

import sympy as sp

from differential_subresultant_quotient import (
    W,
    Z,
    fixed_node_data,
    invariant_derivatives,
    macaulay,
    quotient_data,
)


def quotient_log_from_rows(rows: list[list[int]], M: int, weights: list[list[int]]) -> float:
    """Control experiment with arbitrary coefficient rows instead of D-jets."""
    scaled = sp.Matrix(
        [
            [entry * M ** weight for entry, weight in zip(row, weight_row)]
            for row, weight_row in zip(rows, weights)
        ]
    )
    zero = sp.zeros(1, scaled.cols)
    block_rows = [scaled[0, :].row_join(zero)]
    for index in range(1, scaled.rows):
        block_rows.append(scaled[index, :].row_join(scaled[index - 1, :]))
    block_rows.append(zero.row_join(scaled[-1, :]))
    matrix = sp.Matrix.vstack(*block_rows)
    data = quotient_data(matrix, 0)
    assert data is not None
    return data["log_covolume"]


def prolongation_matrix_from_rows(rows: sp.Matrix) -> sp.Matrix:
    zero = sp.zeros(1, rows.cols)
    block_rows = [rows[0, :].row_join(zero)]
    for index in range(1, rows.rows):
        block_rows.append(rows[index, :].row_join(rows[index - 1, :]))
    block_rows.append(zero.row_join(rows[-1, :]))
    return sp.Matrix.vstack(*block_rows)


def primitive_plucker_profile(matrix: sp.Matrix, parameter: sp.Symbol) -> dict[str, int]:
    """Degree and content profile of maximal minors over QQ[parameter]."""
    rank = matrix.rank()
    minors = []
    for columns in combinations(range(matrix.cols), rank):
        value = sp.Poly(sp.expand(matrix[:, columns].det()), parameter)
        if not value.is_zero:
            minors.append(value)
    assert minors
    common = minors[0]
    for value in minors[1:]:
        common = sp.gcd(common, value)
        if common.degree() == 0:
            break
    maximum_degree = max(value.degree() for value in minors)
    parameter_order = min(
        min(monomial[0] for monomial, _ in value.terms()) for value in minors
    )
    return {
        "max_degree": maximum_degree,
        "gcd_degree": common.degree(),
        "parameter_order": parameter_order,
        "primitive_degree": maximum_degree - common.degree(),
    }


def primitive_plucker_degree(matrix: sp.Matrix, parameter: sp.Symbol) -> int:
    return primitive_plucker_profile(matrix, parameter)["primitive_degree"]


def exact_arbitrary_extremal(rows: list[list[int]], weights: list[list[int]]) -> int:
    parameter = sp.symbols("T")
    scaled = sp.Matrix(
        [
            [entry * parameter**weight for entry, weight in zip(row, weight_row)]
            for row, weight_row in zip(rows, weights)
        ]
    )
    full = prolongation_matrix_from_rows(scaled)
    nonconstant = full[1:, :]
    return primitive_plucker_degree(nonconstant, parameter) - primitive_plucker_degree(
        full, parameter
    )


def exact_arbitrary_profiles(
    rows: list[list[int]], weights: list[list[int]]
) -> tuple[dict[str, int], dict[str, int]]:
    parameter = sp.symbols("T")
    scaled = sp.Matrix(
        [
            [entry * parameter**weight for entry, weight in zip(row, weight_row)]
            for row, weight_row in zip(rows, weights)
        ]
    )
    full = prolongation_matrix_from_rows(scaled)
    return (
        primitive_plucker_profile(full[1:, :], parameter),
        primitive_plucker_profile(full, parameter),
    )


def exact_differential_defect(
    A: int, B: int, K: int, weights: dict[tuple[int, int], int]
) -> int:
    parameter = sp.symbols("T")
    poly = sum(
        (-1) ** (i + 2 * j)
        * (1 + i + j)
        * parameter ** weights[i, j]
        * Z**i
        * W**j
        for j in range(B + 1)
        for i in range(A + 1)
    )
    derivatives = invariant_derivatives(poly, K - 1)
    specialized = [sp.Poly(item.subs(W, 2), Z) for item in derivatives]
    max_degree = max(item.degree() for item in specialized) + 1
    columns = []
    for item in specialized:
        for exponent in range(2):
            product_poly = sp.Poly(Z**exponent * item.as_expr(), Z)
            columns.append(
                sp.Matrix(
                    [
                        product_poly.coeff_monomial(Z**degree)
                        for degree in range(max_degree + 1)
                    ]
                )
            )
    matrix = sp.Matrix.hstack(*columns)
    return primitive_plucker_degree(matrix[1:, :], parameter) - primitive_plucker_degree(
        matrix, parameter
    )


def arbitrary_row_control() -> None:
    """Test whether first prolongation alone implies the Lipschitz bound."""
    row_count = column_count = 3
    rows = [
        [1 + ((5 * i + 7 * j) % 11) for j in range(column_count)]
        for i in range(row_count)
    ]
    best = (-float("inf"), None)
    binary_patterns = product(range(2), repeat=row_count * column_count)
    for pattern in binary_patterns:
        weights = [
            list(pattern[i * column_count : (i + 1) * column_count])
            for i in range(row_count)
        ]
        flat = [entry for row in weights for entry in row]
        width = max(flat) - min(flat)
        if width == 0:
            continue
        low = quotient_log_from_rows(rows, 10**2, weights)
        high = quotient_log_from_rows(rows, 10**4, weights)
        normalized = (high - low) / (2 * log(10) * width)
        if normalized > best[0]:
            best = (normalized, weights)
    print(f"arbitrary-row exhaustive binary: largest normalized slope={best[0]:.7f}")
    print(f"  extremal weights={best[1]}")
    exact = exact_arbitrary_extremal(rows, best[1])
    print(f"  exact primitive-Plucker degree defect={exact}")
    nonconstant_profile, full_profile = exact_arbitrary_profiles(rows, best[1])
    print(f"  exact profiles B={nonconstant_profile} A={full_profile}")
    assert exact <= 1


def quotient_log(A: int, B: int, K: int, weights: dict[tuple[int, int], int], M: int) -> float:
    poly = sum(
        (-1) ** (i + 2 * j) * (1 + i + j) * M ** weights[i, j] * Z**i * W**j
        for j in range(B + 1)
        for i in range(A + 1)
    )
    derivatives = invariant_derivatives(poly, K - 1)
    specialized = [sp.Poly(item.subs(W, 2), Z) for item in derivatives]
    matrix, constant_row = macaulay(specialized, 1)
    data = quotient_data(matrix, constant_row)
    assert data is not None
    return data["log_covolume"]


def slope(A: int, B: int, K: int, weights: dict[tuple[int, int], int]) -> float:
    low = quotient_log(A, B, K, weights, 10**2)
    high = quotient_log(A, B, K, weights, 10**4)
    return (high - low) / (2 * log(10))


def exhaustive_small() -> None:
    A, B, K = 1, 1, 2
    indices = [(i, j) for j in range(B + 1) for i in range(A + 1)]
    best = (-float("inf"), None, None)
    for values in product(range(4), repeat=len(indices)):
        width = max(values) - min(values)
        if width == 0:
            continue
        weights = dict(zip(indices, values))
        current = slope(A, B, K, weights)
        normalized = current / width
        if normalized > best[0]:
            best = (normalized, values, current)
    assert best[0] < 1.01
    print(f"exhaustive A=1 B=1: normalized={best[0]:.7f} weights={best[1]} slope={best[2]:.7f}")
    exact_weights = dict(zip(indices, best[1]))
    exact = exact_differential_defect(A, B, K, exact_weights)
    print(f"  exact primitive-Plucker degree defect={exact}")
    assert exact <= max(best[1]) - min(best[1])


def random_medium() -> None:
    A, B, K = 3, 2, 4
    indices = [(i, j) for j in range(B + 1) for i in range(A + 1)]
    rng = Random(20261125)
    best = -float("inf")
    for _ in range(40):
        weights = {index: rng.randrange(5) for index in indices}
        width = max(weights.values()) - min(weights.values())
        if width == 0:
            continue
        best = max(best, slope(A, B, K, weights) / width)
    assert best < 1.01
    print(f"random A=3 B=2: largest normalized slope={best:.7f}")


if __name__ == "__main__":
    exhaustive_small()
    random_medium()
    arbitrary_row_control()
