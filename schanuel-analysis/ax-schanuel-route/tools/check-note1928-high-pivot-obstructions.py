#!/usr/bin/env python3
"""Exact checks for the high-pivot evidence and two failed shortcuts."""

import importlib.util
from math import comb, factorial
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpz_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "scan1928", HERE / "scan-note1928-high-factorial-pivots.py"
)
SCAN = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(SCAN)


def rising(start, count):
    output = 1
    for value in range(start, start + count):
        output *= value
    return output


def check_pivots():
    for prime in (1000003, 1000033, 1000037):
        result = SCAN.audit(1, prime)
        assert result["high_pivots"] == [0, 1, 2, 3]
        assert result["full_det"] != 0


def check_wronskian_sign_change():
    length, alpha, pole_count, order = 59, 8, 52, 4

    def determinant_at(x_value):
        moments = []
        for power in range(2 * order - 1):
            value = fmpq(0)
            for r in range(1, length + 1):
                value += fmpq(
                    (-1) ** r * r ** power * x_value ** r,
                    rising(r + alpha, pole_count),
                )
            moments.append(value)
        return fmpq_mat([[moments[i + j] for j in range(order)]
                         for i in range(order)]).det()

    assert determinant_at(1) > 0
    assert determinant_at(2) < 0


def check_last_configuration_failure():
    scale = 4
    g, h, length = 4 * scale, 2 * scale, 59 * scale
    alpha, pole_count = 7 * scale + 1, 52 * scale
    row_indices = list(range(59 * scale - 1, 63 * scale - 1))

    def f_moment(index):
        return sum(comb(h, ell) * factorial(index + ell)
                   for ell in range(h + 1))

    def term_data(columns):
        moment_det = abs(int(fmpz_mat([
            [f_moment(a + r) for r in columns] for a in row_indices
        ]).det()))
        vandermonde = 1
        for i in range(g):
            for j in range(i + 1, g):
                vandermonde *= columns[j] - columns[i]
        denominator = 1
        for r in columns:
            denominator *= rising(r + alpha, pole_count)
        return moment_det * vandermonde, denominator

    last = list(range(length - g + 1, length + 1))
    alternative = last.copy()
    alternative[0] -= 1
    last_num, last_den = term_data(last)
    alt_num, alt_den = term_data(alternative)
    assert alt_num * last_den > last_num * alt_den


if __name__ == "__main__":
    check_pivots()
    check_wronskian_sign_change()
    check_last_configuration_failure()
    print("Note 1928 high-pivot obstruction audit: PASS")

