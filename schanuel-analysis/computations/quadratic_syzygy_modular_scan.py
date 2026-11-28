"""Rigorous modular rank screen for coefficient-degree-r boundary syzygies."""

from __future__ import annotations

import sys
import gc
from collections import defaultdict

import sympy as sp
from flint import fmpz_mat, nmod_mat

from structured_curve_bezout_experiment import (
    U,
    V,
    W,
    Z,
    invariant_derivative,
    reduce_curve,
)


def compositions(total: int, slots: int):
    if slots == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for tail in compositions(total - first, slots - 1):
            yield (first,) + tail


def macaulay_matrix(additive_degree: int):
    width = additive_degree + 1
    coefficients = sp.symbols(f"a0:{2 * width}")
    polynomial = sum(
        coefficients[j * width + i] * Z**i * W**j
        for j in range(2)
        for i in range(width)
    )
    derivatives = [polynomial]
    for _ in range(additive_degree):
        derivatives.append(sp.expand(invariant_derivative(derivatives[-1])))
    generators = [
        reduce_curve(
            derivatives[order].subs({Z: node * U + V, W: 3 * 2**node})
        )
        for node in range(3)
        for order in range(width)
    ]
    columns = []
    monomials = set()
    for generator in generators:
        for multiplier in (1, V):
            data = dict(reduce_curve(generator.as_expr() * multiplier).terms())
            columns.append(data)
            monomials.update(data)
    ordered = sorted(monomials, key=lambda item: (sum(item), item[1], item[0]))
    matrix = sp.Matrix(
        [[column.get(monomial, 0) for column in columns] for monomial in ordered]
    )
    return coefficients, ordered, matrix


def linear_coefficients(expression, coefficients):
    result = []
    for monomial, value in sp.Poly(expression, *coefficients).terms():
        if sum(monomial) == 1:
            result.append((monomial.index(1), int(value)))
    return result


def add_entry(rows, row_key, column, value, prime):
    current = rows[row_key].get(column, 0)
    rows[row_key][column] = current + value


def to_modular_matrix(rows, columns: int, prime: int):
    ordered = sorted(rows)
    matrix = nmod_mat(len(ordered), columns, prime)
    for row_index, key in enumerate(ordered):
        for column, value in rows[key].items():
            matrix[row_index, column] = value
    return matrix


def to_integer_matrix(rows, columns: int):
    ordered = sorted(rows)
    matrix = fmpz_mat(len(ordered), columns)
    for row_index, key in enumerate(ordered):
        for column, value in rows[key].items():
            matrix[row_index, column] = value
    return matrix


def run(
    additive_degree: int, certificate_degree: int, exact_constraint_rank: bool = False
) -> None:
    prime = 1000003
    coefficients, monomials, matrix = macaulay_matrix(additive_degree)
    constant_row = monomials.index((0, 0))
    nonconstant_rows = [row for row in range(matrix.rows) if row != constant_row]
    input_monomials = list(compositions(certificate_degree, len(coefficients)))
    output_monomials = list(compositions(certificate_degree + 1, len(coefficients)))
    output_index = {monomial: index for index, monomial in enumerate(output_monomials)}
    unknown_count = matrix.cols * len(input_monomials)

    constraint_rows = defaultdict(dict)
    constant_rows = defaultdict(dict)
    for column in range(matrix.cols):
        column_offset = column * len(input_monomials)
        for alpha_index, alpha in enumerate(input_monomials):
            unknown = column_offset + alpha_index
            for row_slot, row in enumerate(nonconstant_rows):
                for variable, value in linear_coefficients(
                    matrix[row, column], coefficients
                ):
                    beta = list(alpha)
                    beta[variable] += 1
                    add_entry(
                        constraint_rows,
                        (row_slot, output_index[tuple(beta)]),
                        unknown,
                        value,
                        prime,
                    )
            for variable, value in linear_coefficients(
                matrix[constant_row, column], coefficients
            ):
                beta = list(alpha)
                beta[variable] += 1
                add_entry(
                    constant_rows,
                    output_index[tuple(beta)],
                    unknown,
                    value,
                    prime,
                )

    constraints = to_modular_matrix(constraint_rows, unknown_count, prime)
    constraint_row_count = constraints.nrows()
    constraint_rank = constraints.rank()
    del constraints
    gc.collect()
    combined_rows = dict(constraint_rows)
    offset = len(constraint_rows)
    for index, values in constant_rows.items():
        combined_rows[(matrix.rows, offset + index)] = values
    combined = to_modular_matrix(combined_rows, unknown_count, prime)
    combined_rank = combined.rank()
    print(
        f"A={additive_degree} coefficient-degree={certificate_degree} "
        f"unknowns={unknown_count} constraint-rows={constraint_row_count} "
        f"constant-rows={len(constant_rows)}"
    )
    print(
        f"rank-mod-{prime}: constraints={constraint_rank} "
        f"combined={combined_rank} active-difference={combined_rank-constraint_rank}"
    )
    print(f"constraint-full-row-rank={constraint_rank == constraint_row_count}")
    print(
        "rigorous-active-rational-lower-bound="
        f"{max(0, combined_rank - constraint_row_count)}"
    )
    if exact_constraint_rank:
        integer_constraints = to_integer_matrix(constraint_rows, unknown_count)
        rational_constraint_rank = integer_constraints.rank()
        print(f"exact-rational-constraint-rank={rational_constraint_rank}")
        print(
            "exact-active-lower-bound-from-combined-mod-rank="
            f"{max(0, combined_rank-rational_constraint_rank)}"
        )


if __name__ == "__main__":
    run(
        int(sys.argv[1]),
        int(sys.argv[2]),
        exact_constraint_rank=len(sys.argv) > 3 and sys.argv[3] == "exact",
    )
