#!/usr/bin/env python3
"""Verify the four explicit lower/upper boundary recurrence columns."""

from __future__ import annotations

import importlib.util
from math import factorial
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load_analyzer():
    path = HERE / "analyze-logproduct-stirling-hilbert.py"
    spec = importlib.util.spec_from_file_location("centered_rows", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load_analyzer()


def root_polynomial(size: int, scale: int, prime: int):
    """Ascending coefficients of product_(v=0)^(size-1)(X-scale*v)."""
    coefficients = [1]
    for root in range(size):
        updated = [0] * (len(coefficients) + 1)
        for degree, value in enumerate(coefficients):
            updated[degree] = (
                updated[degree] - scale * root * value
            ) % prime
            updated[degree + 1] = (updated[degree + 1] + value) % prime
        coefficients = updated
    return coefficients


def add_label(column, label, value, prime):
    if label[0] < 0:
        return
    column[label] = (column.get(label, 0) + value) % prime
    if not column[label]:
        del column[label]


def recurrence_column(
    degree: int,
    base: int,
    layer: int,
    side: int,
    a_value: int,
    prime: int,
):
    """Return one ordinary-coefficient column as a sparse row-label vector."""
    width = 2 * degree + 1
    scale = a_value if side < 0 else 1
    coefficients = root_polynomial(width, scale, prime)
    inverse_base_factorial = pow(factorial(base), -1, prime)
    result = {}
    for shift, polynomial_coefficient in enumerate(coefficients):
        radial = base + shift
        coefficient = (
            polynomial_coefficient
            * factorial(radial)
            * inverse_base_factorial
        ) % prime
        if layer == 0:
            angular = side * (degree + radial)
            add_label(result, (radial, angular), coefficient, prime)
        else:
            angular = side * (degree + radial - 1)
            add_label(result, (radial, angular), coefficient, prime)
            add_label(
                result,
                (radial - 1, angular),
                -degree * coefficient,
                prime,
            )
    return result


def divided_column_to_ordinary(
    degree: int,
    base: int,
    layer: int,
    side: int,
    a_value: int,
    prime: int,
):
    """Build in divided rows, then convert ell^[r,n]=r! ell_(r,n)."""
    width = 2 * degree + 1
    scale = a_value if side < 0 else 1
    coefficients = root_polynomial(width, scale, prime)
    result = {}
    inverse_base_factorial = pow(factorial(base), -1, prime)
    for shift, polynomial_coefficient in enumerate(coefficients):
        radial = base + shift
        if layer == 0:
            angular = side * (degree + radial)
            value = polynomial_coefficient * factorial(radial)
            add_label(result, (radial, angular), value * inverse_base_factorial, prime)
        else:
            angular = side * (degree + radial - 1)
            value = polynomial_coefficient * factorial(radial)
            add_label(result, (radial, angular), value * inverse_base_factorial, prime)
            # -L*r ell^[r-1] converts to -L*r*(r-1)! ell_(r-1)
            # =-L*r! ell_(r-1).
            add_label(
                result,
                (radial - 1, angular),
                -degree * value * inverse_base_factorial,
                prime,
            )
    return result


def verify(degree: int, cutoff: int, a_value: int, prime: int):
    width = 2 * degree + 1
    assert width < cutoff <= 2 * width
    basis, labels, rows = ANALYZER.labeled_rows(
        degree, cutoff, prime, a_value
    )
    actual_rows = {label: row for label, row in zip(labels, rows)}
    columns = []
    for base in range(cutoff - width):
        for side, layer in ((-1, 0), (-1, 1), (1, 0), (1, 1)):
            column = recurrence_column(
                degree, base, layer, side, a_value, prime
            )
            assert column == divided_column_to_ordinary(
                degree, base, layer, side, a_value, prime
            )
            source_relation = [0] * len(basis)
            for label, coefficient in column.items():
                for source, value in actual_rows.get(label, {}).items():
                    source_relation[source] = (
                        source_relation[source] + coefficient * value
                    ) % prime
            assert not any(source_relation)
            columns.append(column)

    row_labels = sorted({label for column in columns for label in column})
    row_index = {label: index for index, label in enumerate(row_labels)}
    matrix = nmod_mat(len(row_labels), len(columns), prime)
    for column_index, column in enumerate(columns):
        for label, value in column.items():
            matrix[row_index[label], column_index] = value
    expected = 4 * (cutoff - width)
    assert matrix.rank() == expected
    return expected


if __name__ == "__main__":
    primes = (1_000_003, 1_000_033)
    for prime in primes:
        for degree in range(1, 6):
            width = 2 * degree + 1
            for cutoff in range(width + 1, 2 * width + 1):
                rank = verify(degree, cutoff, a_value=2 + degree, prime=prime)
            print(
                f"p={prime} L={degree} all second-block cutoffs pass; "
                f"terminal chart rank={rank}"
            )
    print("PASS: four reflected recurrence columns, signs, and factorials agree")
