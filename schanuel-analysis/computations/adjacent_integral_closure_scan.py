"""Signed valuation-arc tests for adjacent determinantal integral closure."""

from __future__ import annotations

from itertools import product
from random import Random
import sys

from degree_filtration_rank_scan import symbolic_matrix
from degree_stratum_dvr_orders import (
    add_scaled,
    coefficient_matrix,
    determinantal_order,
    zero_like,
)


def prepared(additive_bound: int):
    matrix, _, coefficients = symbolic_matrix(additive_bound)
    return matrix, [
        coefficient_matrix(matrix, coefficient) for coefficient in coefficients
    ]


def adjacent_order(matrix, pieces, weights, units):
    polynomial_matrix = [zero_like(matrix) for _ in range(max(weights) + 1)]
    for weight, unit, piece in zip(weights, units, pieces):
        add_scaled(polynomial_matrix[weight], piece, unit)
    full = determinantal_order(polynomial_matrix)
    boundary = determinantal_order(
        [coefficient[1:] for coefficient in polynomial_matrix]
    )
    return full - boundary, full, boundary


def exhaustive_a2() -> dict[int, int]:
    matrix, pieces = prepared(2)
    histogram: dict[int, int] = {}
    for states in product(range(4), repeat=len(pieces)):
        weights = [state // 2 for state in states]
        if min(weights) != 0 or max(weights) == 0:
            continue
        units = [-1 if state % 2 else 1 for state in states]
        defect, _, _ = adjacent_order(matrix, pieces, weights, units)
        histogram[defect] = histogram.get(defect, 0) + 1
    assert histogram == {0: 3968}
    return histogram


def sampled_a3(sample_count: int = 5000) -> dict[int, int]:
    matrix, pieces = prepared(3)
    rng = Random(20261125)
    histogram: dict[int, int] = {}
    for _ in range(sample_count):
        weights = [rng.randrange(2) for _ in pieces]
        if min(weights) != 0 or max(weights) == 0:
            continue
        units = [rng.choice((-2, -1, 1, 2)) for _ in pieces]
        defect, _, _ = adjacent_order(matrix, pieces, weights, units)
        histogram[defect] = histogram.get(defect, 0) + 1
    assert set(histogram) == {0}
    return histogram


def exhaustive_a3() -> dict[int, int]:
    matrix, pieces = prepared(3)
    histogram: dict[int, int] = {}
    for states in product(range(4), repeat=len(pieces)):
        weights = [state // 2 for state in states]
        if min(weights) != 0 or max(weights) == 0:
            continue
        units = [-1 if state % 2 else 1 for state in states]
        defect, _, _ = adjacent_order(matrix, pieces, weights, units)
        histogram[defect] = histogram.get(defect, 0) + 1
    assert histogram == {0: 65024}
    return histogram


if __name__ == "__main__":
    print(f"A=2 exhaustive signed-binary histogram={exhaustive_a2()}")
    if len(sys.argv) > 1 and sys.argv[1] == "exhaustive":
        print(f"A=3 exhaustive signed-binary histogram={exhaustive_a3()}")
    else:
        print(f"A=3 sampled signed-binary histogram={sampled_a3()}")
