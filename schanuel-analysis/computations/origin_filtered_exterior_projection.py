"""Fast projected-Pluecker certificates for origin-filtered Roy packets."""

from __future__ import annotations

import numpy as np
from numba import njit

from adjacent_ideal_modular_a2_scan import exponent_vectors
from origin_filtered_minor_span import filtered_pieces


@njit(cache=True)
def inverse_mod(value: int, modulus: int) -> int:
    exponent = modulus - 2
    result = 1
    base = value % modulus
    while exponent:
        if exponent & 1:
            result = result * base % modulus
        base = base * base % modulus
        exponent >>= 1
    return result


@njit(cache=True)
def determinant_mod(matrix: np.ndarray, modulus: int) -> int:
    work = matrix.copy() % modulus
    size = work.shape[0]
    determinant = 1
    for column in range(size):
        pivot = column
        while pivot < size and work[pivot, column] == 0:
            pivot += 1
        if pivot == size:
            return 0
        if pivot != column:
            temporary = work[pivot].copy()
            work[pivot] = work[column]
            work[column] = temporary
            determinant = -determinant
        pivot_value = int(work[column, column])
        determinant = determinant * pivot_value % modulus
        inverse = inverse_mod(pivot_value, modulus)
        work[column] = work[column] * inverse % modulus
        for row in range(column + 1, size):
            if work[row, column]:
                factor = int(work[row, column])
                work[row] = (work[row] - factor * work[column]) % modulus
    return determinant % modulus


@njit(cache=True)
def projected_minor_matrix(
    pieces: np.ndarray,
    points: np.ndarray,
    projections: np.ndarray,
    modulus: int,
) -> np.ndarray:
    row_count, width, variable_count = pieces.shape
    sample_count = points.shape[0]
    projection_count = projections.shape[0]
    result = np.zeros((sample_count, projection_count), dtype=np.int64)
    compressed = np.zeros(
        (projection_count, variable_count, row_count, row_count), dtype=np.int64
    )
    for projection in range(projection_count):
        for variable in range(variable_count):
            for row in range(row_count):
                for inner in range(width):
                    value = pieces[row, inner, variable]
                    if value == 0:
                        continue
                    for column in range(row_count):
                        compressed[projection, variable, row, column] = (
                            compressed[projection, variable, row, column]
                            + value * projections[projection, inner, column]
                        ) % modulus
    for sample in range(sample_count):
        for projection in range(projection_count):
            square = np.zeros((row_count, row_count), dtype=np.int64)
            for variable in range(variable_count):
                if points[sample, variable]:
                    square = (
                        square
                        + points[sample, variable]
                        * compressed[projection, variable]
                    ) % modulus
            result[sample, projection] = determinant_mod(square, modulus)
    return result


@njit(cache=True)
def matrix_rank_mod(matrix: np.ndarray, modulus: int) -> int:
    work = matrix.copy() % modulus
    rows, columns = work.shape
    rank = 0
    for column in range(columns):
        pivot = rank
        while pivot < rows and work[pivot, column] == 0:
            pivot += 1
        if pivot == rows:
            continue
        if pivot != rank:
            temporary = work[pivot].copy()
            work[pivot] = work[rank]
            work[rank] = temporary
        inverse = inverse_mod(int(work[rank, column]), modulus)
        work[rank] = work[rank] * inverse % modulus
        for row in range(rows):
            if row != rank and work[row, column]:
                factor = int(work[row, column])
                work[row] = (work[row] - factor * work[rank]) % modulus
        rank += 1
        if rank == rows:
            break
    return rank


def flag_target_dimension(additive_degree: int, spectral_degree: int, order: int):
    ambient_dimension = max(
        0, (additive_degree + 1) * (spectral_degree + 1) - order
    )
    determinant_degree = 2 * (additive_degree + 1)
    dimensions = [
        max(0, (level + 1) * (spectral_degree + 1) - order)
        for level in range(additive_degree + 1)
    ]
    count = 0
    for exponents in exponent_vectors(ambient_dimension, determinant_degree):
        if all(
            sum(exponents[dimensions[level] :])
            >= 2 * (additive_degree - level)
            for level in range(additive_degree)
        ):
            count += 1
    return count, ambient_dimension


def certificate(
    additive_degree: int,
    spectral_degree: int,
    origin_order: int,
    nodes: list[tuple[int, int]],
    jet_count: int,
    modulus: int = 1_000_003,
    seed: int = 20261125,
):
    target_dimension, variable_count = flag_target_dimension(
        additive_degree, spectral_degree, origin_order
    )
    pieces, kernel = filtered_pieces(
        additive_degree,
        spectral_degree,
        origin_order,
        nodes,
        jet_count,
        modulus,
    )
    assert kernel.shape[1] == variable_count
    row_count, width, _ = pieces.shape
    rng = np.random.default_rng(seed)
    points = rng.integers(
        0, modulus, size=(target_dimension, variable_count), dtype=np.int64
    )
    projections = rng.integers(
        0,
        modulus,
        size=(target_dimension, width, row_count),
        dtype=np.int64,
    )
    matrix = projected_minor_matrix(pieces, points, projections, modulus)
    rank = matrix_rank_mod(matrix, modulus)
    result = {
        "A": additive_degree,
        "B": spectral_degree,
        "origin_order": origin_order,
        "nodes": nodes,
        "jet_count": jet_count,
        "target_dimension": target_dimension,
        "projected_minor_rank": rank,
        "modulus": modulus,
        "seed": seed,
    }
    print(result, flush=True)
    return result


if __name__ == "__main__":
    certificate(3, 1, 4, [(1, 1), (2, 1)], 8)
