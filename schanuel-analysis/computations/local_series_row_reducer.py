"""Memory-bounded weak-Popov reduction over F_p[[q]]/(q^precision)."""

from __future__ import annotations

import numpy as np


class LocalSeriesRowReducer:
    def __init__(self, column_count: int, precision: int, modulus: int):
        self.column_count = column_count
        self.precision = precision
        self.modulus = modulus
        self.basis: dict[int, np.ndarray] = {}
        self.valuations: dict[int, int] = {}

    def leading_term(self, row: np.ndarray) -> tuple[int, int] | None:
        for degree in range(self.precision):
            columns = np.flatnonzero(row[:, degree])
            if len(columns):
                return degree, int(columns[0])
        return None

    def add(self, input_row: np.ndarray) -> bool:
        row = np.array(input_row, dtype=np.int64, copy=True) % self.modulus
        assert row.shape == (self.column_count, self.precision)
        changed = False
        while True:
            leading = self.leading_term(row)
            if leading is None:
                return changed
            degree, pivot = leading
            if pivot not in self.basis:
                inverse = pow(int(row[pivot, degree]), -1, self.modulus)
                self.basis[pivot] = row * inverse % self.modulus
                self.valuations[pivot] = degree
                return True

            basis_degree = self.valuations[pivot]
            if degree < basis_degree:
                old_row = self.basis[pivot]
                old_degree = basis_degree
                inverse = pow(int(row[pivot, degree]), -1, self.modulus)
                self.basis[pivot] = row * inverse % self.modulus
                self.valuations[pivot] = degree
                row = old_row
                degree = old_degree
                changed = True

            shift = degree - self.valuations[pivot]
            coefficient = int(row[pivot, degree])
            basis_row = self.basis[pivot]
            if shift == 0:
                row = (row - coefficient * basis_row) % self.modulus
            else:
                row[:, shift:] = (
                    row[:, shift:]
                    - coefficient * basis_row[:, : self.precision - shift]
                ) % self.modulus

    @property
    def rank(self) -> int:
        return len(self.basis)

    @property
    def determinant_valuation(self) -> int | None:
        if self.rank != self.column_count:
            return None
        return sum(self.valuations.values())

    def valuation_histogram(self) -> dict[int, int]:
        return {
            value: list(self.valuations.values()).count(value)
            for value in sorted(set(self.valuations.values()))
        }
