"""Select one A=2 Plucker basis and audit it across spectral ratios.

This is stronger than recomputing the span independently at each ratio: the
same 211 maximal minors must remain a basis.
"""

from __future__ import annotations

from itertools import combinations
from time import perf_counter

import numpy as np
import sympy as sp
from flint import nmod_mat

from adjacent_ideal_modular_a2_scan import MODULUS, exponent_vectors
from degree_filtration_rank_scan import symbolic_matrix


A = 2
R = 2 * A + 2
VARIABLE_COUNT = R
TARGET_RANK = 211


def allowed(exponents: tuple[int, ...]) -> bool:
    width = A + 1
    for degree in range(A):
        tail = sum(exponents[degree + 1 : width]) + sum(
            exponents[width + degree + 1 :]
        )
        if tail < 2 * (A - degree):
            return False
    return True


class MinorEvaluator:
    def __init__(self, ratio: int):
        matrix, _, variables = symbolic_matrix(
            A,
            node_count=3,
            jet_count=3,
            spectral_bound=1,
            spectral_base=1,
            spectral_ratio=ratio,
        )
        self.column_count = matrix.cols
        self.levels = [
            exponent_vectors(VARIABLE_COUNT, degree) for degree in range(R + 1)
        ]
        indices = [
            {exponents: index for index, exponents in enumerate(level)}
            for level in self.levels
        ]
        self.transitions = []
        for degree in range(R):
            table = np.empty(
                (len(self.levels[degree]), VARIABLE_COUNT), dtype=np.int64
            )
            for index, exponents in enumerate(self.levels[degree]):
                for variable in range(VARIABLE_COUNT):
                    target = list(exponents)
                    target[variable] += 1
                    table[index, variable] = indices[degree + 1][tuple(target)]
            self.transitions.append(table)
        self.allowed_indices = np.array(
            [i for i, exponents in enumerate(self.levels[R]) if allowed(exponents)],
            dtype=np.int64,
        )
        assert len(self.allowed_indices) == TARGET_RANK
        self.linear = np.array(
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

    def multiply_linear(
        self, polynomial: np.ndarray, linear_form: np.ndarray, degree: int
    ) -> np.ndarray:
        result = np.zeros(len(self.levels[degree + 1]), dtype=np.int64)
        for variable, coefficient in enumerate(linear_form):
            if coefficient:
                np.add.at(
                    result,
                    self.transitions[degree][:, variable],
                    polynomial * coefficient,
                )
        return result % MODULUS

    def minor(self, columns: tuple[int, ...]) -> np.ndarray:
        partial = {0: np.array([1], dtype=np.int64)}
        for row in range(R):
            following: dict[int, np.ndarray] = {}
            for mask, polynomial in partial.items():
                for position, column in enumerate(columns):
                    if mask >> position & 1:
                        continue
                    term = self.multiply_linear(
                        polynomial, self.linear[row, column], row
                    )
                    if (mask >> (position + 1)).bit_count() & 1:
                        term = (-term) % MODULUS
                    new_mask = mask | 1 << position
                    following[new_mask] = (
                        following.get(new_mask, 0) + term
                    ) % MODULUS
            partial = following
        return partial[(1 << R) - 1][self.allowed_indices]


def select_basis(ratio: int = 2) -> list[tuple[int, ...]]:
    evaluator = MinorEvaluator(ratio)
    rows: list[np.ndarray] = []
    pivots: list[int] = []
    selected: list[tuple[int, ...]] = []
    for checked, columns in enumerate(
        combinations(range(evaluator.column_count), R), start=1
    ):
        row = evaluator.minor(columns)
        for pivot, basis_row in zip(pivots, rows):
            coefficient = int(row[pivot])
            if coefficient:
                row = (row - coefficient * basis_row) % MODULUS
        nonzero = np.flatnonzero(row)
        if len(nonzero) == 0:
            continue
        pivot = int(nonzero[0])
        row = row * pow(int(row[pivot]), -1, MODULUS) % MODULUS
        pivots.append(pivot)
        rows.append(row)
        selected.append(columns)
        if len(selected) == TARGET_RANK:
            print(f"selected {TARGET_RANK} minors after checking {checked}")
            return selected
    raise RuntimeError(f"only selected {len(selected)} independent minors")


def coefficient_matrix(
    evaluator: MinorEvaluator, selected: list[tuple[int, ...]]
) -> list[list[int]]:
    return [list(map(int, evaluator.minor(columns))) for columns in selected]


def audit(ratios: tuple[int, ...] = tuple(range(-12, 13))) -> None:
    started = perf_counter()
    selected = select_basis()
    print(f"selection_seconds={perf_counter() - started:.2f}")
    for ratio in ratios:
        started = perf_counter()
        matrix = coefficient_matrix(MinorEvaluator(ratio), selected)
        modular = nmod_mat(matrix, MODULUS)
        rank = modular.rank()
        determinant = int(modular.det()) if rank == TARGET_RANK else 0
        print(
            f"q={ratio:3d} rank={rank:3d} det={determinant:7d} "
            f"seconds={perf_counter() - started:.2f}"
        )


if __name__ == "__main__":
    audit()
