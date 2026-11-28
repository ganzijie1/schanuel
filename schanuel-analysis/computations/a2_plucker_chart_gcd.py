"""Recover two A=2 chart determinants in F_p[q] and compute their gcd."""

from __future__ import annotations

from time import perf_counter

import numpy as np
from flint import nmod_mat, nmod_poly

from a2_fixed_plucker_basis_scan import (
    MODULUS,
    TARGET_RANK,
    MinorEvaluator,
    coefficient_matrix,
    select_basis,
)


ENTRY_DEGREE_BOUND = 12
# Each determinant column is a flag monomial.  Its q-degree is at most twice
# its number of spectral-block variables.  Symmetry gives total count
# 3*TARGET_RANK, hence this determinant bound.
DETERMINANT_DEGREE_BOUND = 6 * TARGET_RANK


def entry_polynomial_tensor(selected: list[tuple[int, ...]]) -> np.ndarray:
    points = list(range(ENTRY_DEGREE_BOUND + 1))
    values = np.array(
        [
            coefficient_matrix(MinorEvaluator(point), selected)
            for point in points
        ],
        dtype=np.int64,
    )
    vandermonde = [
        [pow(point, degree, MODULUS) for degree in points] for point in points
    ]
    inverse = np.array(
        nmod_mat(vandermonde, MODULUS).inv().tolist(), dtype=np.int64
    )
    coefficients = np.einsum(
        "kv,vij->kij", inverse, values, optimize=True
    ) % MODULUS
    return coefficients


def evaluate_tensor(coefficients: np.ndarray, point: int) -> list[list[int]]:
    value = np.zeros((TARGET_RANK, TARGET_RANK), dtype=np.int64)
    point %= MODULUS
    for coefficient in coefficients[::-1]:
        value = (value * point + coefficient) % MODULUS
    return value.tolist()


def determinant_values(coefficients: np.ndarray) -> list[int]:
    values = []
    for point in range(DETERMINANT_DEGREE_BOUND + 1):
        matrix = nmod_mat(evaluate_tensor(coefficients, point), MODULUS)
        values.append(int(matrix.det()))
        if point and point % 100 == 0:
            print(f"  determinant evaluations: {point}/{DETERMINANT_DEGREE_BOUND}")
    return values


def interpolate_consecutive(values: list[int]) -> nmod_poly:
    """Newton interpolation at 0,1,...,d over F_p."""
    differences = [value % MODULUS for value in values]
    newton = []
    while differences:
        newton.append(differences[0])
        differences = [
            (differences[i + 1] - differences[i]) % MODULUS
            for i in range(len(differences) - 1)
        ]

    result = [0] * len(values)
    basis = [1]
    for degree, coefficient in enumerate(newton):
        if coefficient:
            for index, value in enumerate(basis):
                result[index] = (result[index] + coefficient * value) % MODULUS
        if degree + 1 == len(values):
            break
        following = [0] * (len(basis) + 1)
        for index, value in enumerate(basis):
            following[index] = (following[index] - degree * value) % MODULUS
            following[index + 1] = (following[index + 1] + value) % MODULUS
        inverse = pow(degree + 1, -1, MODULUS)
        basis = [(value * inverse) % MODULUS for value in following]
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    polynomial = nmod_poly(result, MODULUS)
    checkpoints = {0, 1, 2, len(values) // 2, len(values) - 1}
    assert all(
        int(polynomial(point)) == values[point] % MODULUS
        for point in checkpoints
    )
    return polynomial


def run() -> None:
    started = perf_counter()
    chart_at_two = select_basis(2)
    chart_at_minus_one = select_basis(-1)
    print(f"basis selection seconds={perf_counter() - started:.2f}")

    started = perf_counter()
    tensor_two = entry_polynomial_tensor(chart_at_two)
    tensor_minus_one = entry_polynomial_tensor(chart_at_minus_one)
    print(f"entry interpolation seconds={perf_counter() - started:.2f}")

    started = perf_counter()
    values_two = determinant_values(tensor_two)
    print(f"first determinant seconds={perf_counter() - started:.2f}")
    started = perf_counter()
    values_minus_one = determinant_values(tensor_minus_one)
    print(f"second determinant seconds={perf_counter() - started:.2f}")

    started = perf_counter()
    determinant_two = interpolate_consecutive(values_two)
    determinant_minus_one = interpolate_consecutive(values_minus_one)
    common = determinant_two.gcd(determinant_minus_one)
    print(f"interpolation seconds={perf_counter() - started:.2f}")
    print(f"degree chart(q=2)={determinant_two.degree()}")
    print(f"degree chart(q=-1)={determinant_minus_one.degree()}")
    print(f"gcd degree={common.degree()}")
    print(f"gcd factorization={common.factor()}")


if __name__ == "__main__":
    run()
