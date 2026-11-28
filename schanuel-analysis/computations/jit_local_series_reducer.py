"""Numba weak-Popov reducer over truncated F_p power series."""

from __future__ import annotations

import numpy as np
from numba import njit


@njit(cache=True)
def inverse_mod(value: int, modulus: int) -> int:
    exponent = modulus - 2
    result = 1
    base = value % modulus
    while exponent:
        if exponent & 1:
            result = (result * base) % modulus
        base = (base * base) % modulus
        exponent >>= 1
    return result


@njit(cache=True)
def leading_term(row: np.ndarray) -> tuple[int, int]:
    columns, precision = row.shape
    for degree in range(precision):
        for column in range(columns):
            if row[column, degree]:
                return degree, column
    return -1, -1


@njit(cache=True)
def normalize(row: np.ndarray, column: int, degree: int, modulus: int) -> None:
    inverse = inverse_mod(int(row[column, degree]), modulus)
    columns, precision = row.shape
    for target in range(columns):
        for order in range(precision):
            row[target, order] = row[target, order] * inverse % modulus


@njit(cache=True)
def add_row(
    input_row: np.ndarray,
    basis: np.ndarray,
    valuations: np.ndarray,
    modulus: int,
) -> None:
    row = input_row.copy()
    columns, precision = row.shape
    while True:
        degree, pivot = leading_term(row)
        if pivot < 0:
            return
        if valuations[pivot] < 0:
            normalize(row, pivot, degree, modulus)
            basis[pivot, :, :] = row
            valuations[pivot] = degree
            return

        if degree < valuations[pivot]:
            old = basis[pivot, :, :].copy()
            old_degree = valuations[pivot]
            normalize(row, pivot, degree, modulus)
            basis[pivot, :, :] = row
            valuations[pivot] = degree
            row = old
            degree = old_degree

        shift = degree - valuations[pivot]
        coefficient = int(row[pivot, degree])
        for target in range(columns):
            for order in range(shift, precision):
                row[target, order] = (
                    row[target, order]
                    - coefficient * basis[pivot, target, order - shift]
                ) % modulus


def new_state(column_count: int, precision: int) -> tuple[np.ndarray, np.ndarray]:
    return (
        np.zeros((column_count, column_count, precision), dtype=np.int64),
        np.full(column_count, -1, dtype=np.int64),
    )
