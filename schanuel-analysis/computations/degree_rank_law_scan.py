"""Exhaustive and sampled tests of the quadratic-model degree rank law."""

from __future__ import annotations

from itertools import product
from math import gcd
from random import Random

from flint import fmpz_mat

from degree_filtration_rank_scan import symbolic_matrix


def prepared(additive_bound: int):
    matrix, _, coefficients = symbolic_matrix(additive_bound)
    pieces = []
    for coefficient in coefficients:
        item = matrix.applyfunc(lambda entry: entry.coeff(coefficient))
        pieces.append(
            [[int(item[row, column]) for column in range(item.cols)]
             for row in range(item.rows)]
        )
    return matrix.rows, matrix.cols, pieces


def ranks(rows: int, columns: int, pieces, values):
    data = [
        [sum(value * pieces[k][row][column] for k, value in enumerate(values))
         for column in range(columns)]
        for row in range(rows)
    ]
    return fmpz_mat(data).rank(), fmpz_mat(data[1:]).rank()


def actual_degree(values, additive_bound: int) -> int:
    width = additive_bound + 1
    return max(
        degree
        for spectral in range(2)
        for degree in range(width)
        if values[spectral * width + degree]
    )


def exhaustive_a3() -> int:
    bound = 3
    rows, columns, pieces = prepared(bound)
    checked = 0
    for values in product((-1, 0, 1), repeat=len(pieces)):
        if not any(values) or gcd(*values) != 1:
            continue
        if next(value for value in values if value) < 0:
            continue
        degree = actual_degree(values, bound)
        assert ranks(rows, columns, pieces, values) == (
            2 * (degree + 1), 2 * degree + 1
        )
        checked += 1
    assert checked == 3280
    return checked


def sampled(bound: int, count: int = 2000) -> int:
    rows, columns, pieces = prepared(bound)
    rng = Random(20261125 + bound)
    checked = 0
    while checked < count:
        values = [rng.randrange(-3, 4) for _ in pieces]
        if not any(values):
            continue
        degree = actual_degree(values, bound)
        assert ranks(rows, columns, pieces, values) == (
            2 * (degree + 1), 2 * degree + 1
        )
        checked += 1
    return checked


if __name__ == "__main__":
    print(f"A=3 exhaustive checked={exhaustive_a3()}")
    for additive_bound in (4, 5, 6):
        print(f"A={additive_bound} sampled checked={sampled(additive_bound)}")
