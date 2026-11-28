"""Audit the full A=2 minor span over F_p[q]/(q^2+1)."""

from __future__ import annotations

from itertools import combinations
from time import perf_counter

import numpy as np
import sympy as sp
from flint import nmod_mat

from adjacent_ideal_modular_a2_scan import BATCH_SIZE, MODULUS, exponent_vectors
from a2_fixed_plucker_basis_scan import A, R, TARGET_RANK, allowed
from degree_filtration_rank_scan import symbolic_matrix


def q_pair(expression: sp.Expr, q: sp.Symbol) -> tuple[int, int]:
    real = 0
    imaginary = 0
    for (power,), coefficient in sp.Poly(expression, q).terms():
        value = int(coefficient) % MODULUS
        residue = power % 4
        if residue == 0:
            real += value
        elif residue == 1:
            imaginary += value
        elif residue == 2:
            real -= value
        else:
            imaginary -= value
    return real % MODULUS, imaginary % MODULUS


def run() -> dict[str, int | float | bool]:
    q = sp.symbols("q")
    matrix, _, variables = symbolic_matrix(
        A,
        node_count=3,
        jet_count=3,
        spectral_bound=1,
        spectral_base=1,
        spectral_ratio=q,
    )
    variable_count = len(variables)
    levels = [exponent_vectors(variable_count, degree) for degree in range(R + 1)]
    indices = [
        {exponents: index for index, exponents in enumerate(level)}
        for level in levels
    ]
    transitions = []
    for degree in range(R):
        table = np.empty((len(levels[degree]), variable_count), dtype=np.int64)
        for index, exponents in enumerate(levels[degree]):
            for variable in range(variable_count):
                target = list(exponents)
                target[variable] += 1
                table[index, variable] = indices[degree + 1][tuple(target)]
        transitions.append(table)
    allowed_indices = np.array(
        [i for i, exponents in enumerate(levels[R]) if allowed(exponents)],
        dtype=np.int64,
    )

    linear = np.empty(
        (matrix.rows, matrix.cols, variable_count, 2), dtype=np.int64
    )
    for row in range(matrix.rows):
        for column in range(matrix.cols):
            for variable, symbol in enumerate(variables):
                expression = sp.expand(matrix[row, column]).coeff(symbol)
                linear[row, column, variable] = q_pair(expression, q)

    def multiply(
        polynomial: np.ndarray, linear_form: np.ndarray, degree: int
    ) -> np.ndarray:
        result = np.zeros((2, len(levels[degree + 1])), dtype=np.int64)
        for variable, (real, imaginary) in enumerate(linear_form):
            if not real and not imaginary:
                continue
            targets = transitions[degree][:, variable]
            np.add.at(
                result[0],
                targets,
                polynomial[0] * real - polynomial[1] * imaginary,
            )
            np.add.at(
                result[1],
                targets,
                polynomial[0] * imaginary + polynomial[1] * real,
            )
        return result % MODULUS

    def minor(columns: tuple[int, ...]) -> np.ndarray:
        partial = {0: np.array([[1], [0]], dtype=np.int64)}
        for row in range(R):
            following: dict[int, np.ndarray] = {}
            for mask, polynomial in partial.items():
                for position, column in enumerate(columns):
                    if mask >> position & 1:
                        continue
                    term = multiply(polynomial, linear[row, column], row)
                    if (mask >> (position + 1)).bit_count() & 1:
                        term = (-term) % MODULUS
                    new_mask = mask | 1 << position
                    following[new_mask] = (
                        following.get(new_mask, 0) + term
                    ) % MODULUS
            partial = following
        return partial[(1 << R) - 1][:, allowed_indices]

    def merge(basis: list[list[int]], rows: list[list[int]]) -> list[list[int]]:
        reduced, rank = nmod_mat(basis + rows, MODULUS).rref()
        return reduced.tolist()[:rank]

    started = perf_counter()
    basis: list[list[int]] = []
    batch: list[list[int]] = []
    checked = 0
    target_base_rank = 2 * TARGET_RANK
    for columns in combinations(range(matrix.cols), R):
        checked += 1
        vector = minor(columns)
        if not np.any(vector):
            continue
        real = vector[0]
        imaginary = vector[1]
        batch.append(list(map(int, np.concatenate((real, imaginary)))))
        batch.append(list(map(int, np.concatenate((-imaginary % MODULUS, real)))))
        if len(batch) >= 2 * BATCH_SIZE:
            basis = merge(basis, batch)
            batch = []
            if len(basis) == target_base_rank:
                break
    basis = merge(basis, batch)
    assert len(basis) % 2 == 0
    return {
        "modulus": MODULUS,
        "quadratic_relation": "q^2+1",
        "checked_minors": checked,
        "base_field_rank": len(basis),
        "extension_field_rank": len(basis) // 2,
        "flag_rank": TARGET_RANK,
        "full_rank": len(basis) == target_base_rank,
        "seconds": round(perf_counter() - started, 2),
    }


if __name__ == "__main__":
    print(run())
