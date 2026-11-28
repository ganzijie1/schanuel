"""Computes the full A=2 local Fitting valuation with bounded memory."""

from __future__ import annotations

from itertools import combinations
from time import perf_counter

import numpy as np
import sympy as sp

from adjacent_ideal_modular_a2_scan import MODULUS, exponent_vectors
from a2_fixed_plucker_basis_scan import A, R, TARGET_RANK, allowed
from degree_filtration_rank_scan import symbolic_matrix
from local_series_row_reducer import LocalSeriesRowReducer


ENTRY_DEGREE_BOUND = 12
PRECISION = 32


class SeriesMinorEvaluator:
    def __init__(self, center: int, width: int = ENTRY_DEGREE_BOUND + 1):
        q = sp.symbols("q")
        local = sp.symbols("e")
        matrix, _, variables = symbolic_matrix(
            A,
            node_count=3,
            jet_count=3,
            spectral_bound=1,
            spectral_base=1,
            spectral_ratio=q,
        )
        self.column_count = matrix.cols
        self.variable_count = len(variables)
        self.width = width
        self.levels = [
            exponent_vectors(self.variable_count, degree)
            for degree in range(R + 1)
        ]
        indices = [
            {exponents: index for index, exponents in enumerate(level)}
            for level in self.levels
        ]
        self.transitions = []
        for degree in range(R):
            table = np.empty(
                (len(self.levels[degree]), self.variable_count), dtype=np.int64
            )
            for index, exponents in enumerate(self.levels[degree]):
                for variable in range(self.variable_count):
                    target = list(exponents)
                    target[variable] += 1
                    table[index, variable] = indices[degree + 1][tuple(target)]
            self.transitions.append(table)
        self.allowed_indices = np.array(
            [i for i, exponents in enumerate(self.levels[R]) if allowed(exponents)],
            dtype=np.int64,
        )

        self.linear = np.zeros(
            (
                matrix.rows,
                matrix.cols,
                self.variable_count,
                3,
            ),
            dtype=np.int64,
        )
        for row in range(matrix.rows):
            for column in range(matrix.cols):
                for variable, symbol in enumerate(variables):
                    expression = sp.expand(matrix[row, column]).coeff(symbol)
                    polynomial = sp.Poly(
                        sp.expand(expression.subs(q, center + local)),
                        local,
                        modulus=MODULUS,
                    )
                    for (degree,), coefficient in polynomial.terms():
                        self.linear[row, column, variable, degree] = (
                            int(coefficient) % MODULUS
                        )

    def multiply_linear(
        self, polynomial: np.ndarray, linear_form: np.ndarray, degree: int
    ) -> np.ndarray:
        result = np.zeros(
            (len(self.levels[degree + 1]), self.width),
            dtype=np.int64,
        )
        for variable in range(self.variable_count):
            targets = self.transitions[degree][:, variable]
            for q_degree, coefficient in enumerate(linear_form[variable]):
                if not coefficient:
                    continue
                width = self.width - q_degree
                if width <= 0:
                    continue
                # For a fixed variable, exponent -> exponent+e_variable is
                # injective, so indexed addition has no repeated targets.
                result[targets, q_degree:] += (
                    polynomial[:, :width] * coefficient
                )
        return result % MODULUS

    def minor(self, columns: tuple[int, ...]) -> np.ndarray:
        partial = {
            0: np.pad(
                np.array([[1]], dtype=np.int64),
                ((0, 0), (0, self.width - 1)),
            )
        }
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


def run(center: int = 0) -> dict[str, int | float | dict[int, int]]:
    evaluator = SeriesMinorEvaluator(center)
    reducer = LocalSeriesRowReducer(TARGET_RANK, PRECISION, MODULUS)
    subsets = combinations(range(evaluator.column_count), R)
    total = 18_564
    started = perf_counter()

    for checked, columns in enumerate(subsets, start=1):
        coefficients = evaluator.minor(columns)
        row = np.zeros((TARGET_RANK, PRECISION), dtype=np.int64)
        row[:, : ENTRY_DEGREE_BOUND + 1] = coefficients
        reducer.add(row)
        if checked % 1024 == 0:
            print(
                f"checked={checked}/{total} rank={reducer.rank} "
                f"valuation={reducer.determinant_valuation} "
                f"seconds={perf_counter() - started:.1f}",
                flush=True,
            )

    return {
        "center": center,
        "rank": reducer.rank,
        "valuation": reducer.determinant_valuation or 0,
        "histogram": reducer.valuation_histogram(),
        "precision": PRECISION,
        "checked_minors": total,
        "seconds": round(perf_counter() - started, 2),
    }


if __name__ == "__main__":
    print(run(0))
