"""Memory-bounded complete modular span scan for the A=2 adjacent ideals."""

from __future__ import annotations

from itertools import combinations
from time import perf_counter

import numpy as np
import sympy as sp
from flint import nmod_mat

from degree_filtration_rank_scan import symbolic_matrix


MODULUS = 1_000_003
BATCH_SIZE = 256


def exponent_vectors(variable_count: int, degree: int) -> list[tuple[int, ...]]:
    if variable_count == 1:
        return [(degree,)]
    return [
        (power,) + tail
        for power in range(degree + 1)
        for tail in exponent_vectors(variable_count - 1, degree - power)
    ]


def run(
    additive_bound: int = 2,
    spectral_bound: int = 1,
    node_count: int = 3,
    jet_count: int | None = None,
    spectral_base: int = 3,
    spectral_ratio: int = 2,
    full_only: bool = False,
    stop_at_flag_rank: bool = False,
) -> dict[str, int | bool | float]:
    full, boundary, variables = symbolic_matrix(
        additive_bound,
        node_count=node_count,
        jet_count=jet_count,
        spectral_bound=spectral_bound,
        spectral_base=spectral_base,
        spectral_ratio=spectral_ratio,
    )
    variable_count = len(variables)
    exponent_levels = [
        exponent_vectors(variable_count, degree) for degree in range(full.rows + 1)
    ]
    indices = [
        {exponents: index for index, exponents in enumerate(level)}
        for level in exponent_levels
    ]
    transitions = []
    for degree in range(full.rows):
        table = np.empty(
            (len(exponent_levels[degree]), variable_count), dtype=np.int64
        )
        for index, exponents in enumerate(exponent_levels[degree]):
            for variable in range(variable_count):
                target = list(exponents)
                target[variable] += 1
                table[index, variable] = indices[degree + 1][tuple(target)]
        transitions.append(table)

    width = additive_bound + 1

    def flag_dimension() -> int:
        count = 0
        for exponents in exponent_levels[full.rows]:
            allowed = True
            for degree in range(additive_bound):
                tail = sum(
                    exponents[spectral * width + additive]
                    for spectral in range(spectral_bound + 1)
                    for additive in range(degree + 1, width)
                )
                if tail < 2 * (additive_bound - degree):
                    allowed = False
                    break
            count += int(allowed)
        return count

    target_rank = flag_dimension()

    def linear_matrix(matrix: sp.Matrix) -> np.ndarray:
        return np.array(
            [
                [
                    [
                        int(sp.expand(matrix[row, column]).coeff(variable))
                        % MODULUS
                        for variable in variables
                    ]
                    for column in range(matrix.cols)
                ]
                for row in range(matrix.rows)
            ],
            dtype=np.int64,
        )

    full_linear = linear_matrix(full)
    boundary_linear = linear_matrix(boundary)

    def multiply_linear(
        polynomial: np.ndarray, linear_form: np.ndarray, degree: int
    ) -> np.ndarray:
        result = np.zeros(len(exponent_levels[degree + 1]), dtype=np.int64)
        for variable, coefficient in enumerate(linear_form):
            if coefficient:
                np.add.at(
                    result,
                    transitions[degree][:, variable],
                    polynomial * coefficient,
                )
        return result % MODULUS

    def determinant_vector(linear: np.ndarray, columns: tuple[int, ...]) -> np.ndarray:
        row_count = linear.shape[0]
        partial = {0: np.array([1], dtype=np.int64)}
        for row in range(row_count):
            following = {}
            for mask, polynomial in partial.items():
                for position, column in enumerate(columns):
                    if mask >> position & 1:
                        continue
                    term = multiply_linear(polynomial, linear[row, column], row)
                    inversions = (mask >> (position + 1)).bit_count()
                    if inversions & 1:
                        term = (-term) % MODULUS
                    new_mask = mask | 1 << position
                    following[new_mask] = (
                        following.get(new_mask, 0) + term
                    ) % MODULUS
            partial = following
        return partial[(1 << row_count) - 1]

    def merge_basis(basis: list[list[int]], rows: list[np.ndarray]) -> list[list[int]]:
        if not rows:
            return basis
        data = basis + [list(map(int, row)) for row in rows]
        reduced, rank = nmod_mat(data, MODULUS).rref()
        return reduced.tolist()[:rank]

    def full_basis() -> tuple[list[list[int]], int, int]:
        basis: list[list[int]] = []
        batch = []
        nonzero = 0
        checked = 0
        for columns in combinations(range(full.cols), full.rows):
            checked += 1
            row = determinant_vector(full_linear, columns)
            if np.any(row):
                nonzero += 1
                batch.append(row)
            if len(batch) >= BATCH_SIZE:
                basis = merge_basis(basis, batch)
                batch = []
                if stop_at_flag_rank and len(basis) == target_rank:
                    return basis, nonzero, checked
        return merge_basis(basis, batch), nonzero, checked

    def product_basis() -> tuple[list[list[int]], int]:
        basis: list[list[int]] = []
        batch = []
        nonzero = 0
        for columns in combinations(range(boundary.cols), boundary.rows):
            minor = determinant_vector(boundary_linear, columns)
            if not np.any(minor):
                continue
            nonzero += 1
            for variable in range(variable_count):
                unit = np.zeros(variable_count, dtype=np.int64)
                unit[variable] = 1
                batch.append(multiply_linear(minor, unit, boundary.rows))
            if len(batch) >= BATCH_SIZE:
                basis = merge_basis(basis, batch)
                batch = []
        return merge_basis(basis, batch), nonzero

    started = perf_counter()
    full_span, full_nonzero, full_checked = full_basis()
    full_seconds = perf_counter() - started
    if full_only:
        return {
            "modulus": MODULUS,
            "additive_bound": additive_bound,
            "spectral_bound": spectral_bound,
            "node_count": node_count,
            "jet_count": jet_count if jet_count is not None else additive_bound + 1,
            "spectral_base": spectral_base,
            "spectral_ratio": spectral_ratio,
            "flag_rank": target_rank,
            "full_checked_minors": full_checked,
            "full_nonzero_minors": full_nonzero,
            "full_span_rank": len(full_span),
            "reached_flag_rank": len(full_span) == target_rank,
            "full_seconds": round(full_seconds, 2),
        }
    started = perf_counter()
    product_span, boundary_nonzero = product_basis()
    product_seconds = perf_counter() - started
    joint_span = merge_basis(full_span, [np.array(row) for row in product_span])
    return {
        "modulus": MODULUS,
        "additive_bound": additive_bound,
        "spectral_bound": spectral_bound,
        "node_count": node_count,
        "jet_count": jet_count if jet_count is not None else additive_bound + 1,
        "spectral_base": spectral_base,
        "spectral_ratio": spectral_ratio,
        "flag_rank": target_rank,
        "full_checked_minors": full_checked,
        "full_nonzero_minors": full_nonzero,
        "boundary_nonzero_minors": boundary_nonzero,
        "full_span_rank": len(full_span),
        "maximal_ideal_times_boundary_span_rank": len(product_span),
        "joint_span_rank": len(joint_span),
        "equal_mod_prime": len(full_span) == len(product_span) == len(joint_span),
        "full_seconds": round(full_seconds, 2),
        "product_seconds": round(product_seconds, 2),
    }


if __name__ == "__main__":
    print(run())
