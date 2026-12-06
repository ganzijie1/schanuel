"""Compute exact lowest-weight base loci of small terminal jet kernels."""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from math import comb, factorial

import sympy as sp
from flint import fmpq, fmpq_mat


def stirling_second(maximum: int):
    values = [[0] * (maximum + 1) for _ in range(maximum + 1)]
    values[0][0] = 1
    for n in range(1, maximum + 1):
        for k in range(1, n + 1):
            values[n][k] = values[n - 1][k - 1] + k * values[n - 1][k]
    return values


def rational_matrix(degree: int, jets: int):
    basis = [
        (i, j, first_order, second_order)
        for i in range(degree + 1)
        for j in range(degree + 1)
        for first_order in range(2 * degree + 1)
        for second_order in range(2 * degree + 1)
    ]
    stirling = stirling_second(jets)
    rows = defaultdict(lambda: [Fraction(0) for _ in basis])
    for column, (i, j, first_order, second_order) in enumerate(basis):
        additive_degree = i + j
        for order in range(jets):
            for first_power in range(first_order, order + 1):
                first_value = Fraction(
                    factorial(first_order) * stirling[first_power][first_order],
                    factorial(first_power),
                )
                if not first_value:
                    continue
                for second_power in range(
                    second_order, order - first_power + 1
                ):
                    polynomial_power = order - first_power - second_power
                    if polynomial_power > additive_degree:
                        continue
                    second_value = Fraction(
                        factorial(second_order)
                        * stirling[second_power][second_order],
                        factorial(second_power),
                    )
                    exponent = i - j + first_power - second_power
                    rows[(order, exponent)][column] += (
                        comb(additive_degree, polynomial_power)
                        * first_value
                        * second_value
                    )
    labels = sorted(label for label, row in rows.items() if any(row))
    matrix = fmpq_mat([[fmpq(x.numerator, x.denominator) for x in rows[label]] for label in labels])
    return basis, labels, matrix


def exact_nullspace(matrix):
    reduced, rank = matrix.rref()
    columns = matrix.ncols()
    pivots = []
    for row in range(rank):
        pivot = next(column for column in range(columns) if reduced[row, column])
        pivots.append(pivot)
    free_columns = [column for column in range(columns) if column not in pivots]
    kernel = []
    for free in free_columns:
        vector = [fmpq(0) for _ in range(columns)]
        vector[free] = fmpq(1)
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row, free]
        kernel.append(vector)
    return kernel, rank


def analyze(degree: int, jets: int):
    basis, labels, matrix = rational_matrix(degree, jets)
    kernel, matrix_rank = exact_nullspace(matrix)
    x, y = sp.symbols("x y")
    projected = []
    for vector in kernel:
        polynomial = 0
        for column, (i, j, first_order, second_order) in enumerate(basis):
            if i == 0 and j == 0 and vector[column]:
                coefficient = sp.Rational(int(vector[column].p), int(vector[column].q))
                polynomial += coefficient * x**first_order * y**second_order
        if polynomial:
            projected.append(sp.factor(polynomial))

    coefficient_rows = []
    frequency_degree = 2 * degree
    for polynomial in projected:
        coefficient_rows.append([
            sp.expand(polynomial).coeff(x, u).coeff(y, v)
            for u in range(frequency_degree + 1)
            for v in range(frequency_degree + 1)
        ])
    if coefficient_rows:
        coefficient_matrix = sp.Matrix(coefficient_rows)
        reduced_projection, projection_pivots = coefficient_matrix.rref()
        projection_rank = len(projection_pivots)
        projected = []
        for row in range(projection_rank):
            polynomial = 0
            for index, coefficient in enumerate(reduced_projection.row(row)):
                if coefficient:
                    u, v = divmod(index, frequency_degree + 1)
                    polynomial += coefficient * x**u * y**v
            projected.append(sp.factor(polynomial))
    else:
        projection_rank = 0
    groebner = sp.groebner(projected, x, y, order="lex") if projected else None
    return {
        "degree": degree,
        "jets": jets,
        "rows": len(labels),
        "columns": len(basis),
        "rank": matrix_rank,
        "kernel_dimension": len(kernel),
        "lowest_weight_projection_rank": projection_rank,
        "projected_generators": projected,
        "groebner_basis": list(groebner.polys) if groebner is not None else [],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, default=1)
    parser.add_argument("--jets", type=int, default=5)
    parser.add_argument("--show-generators", action="store_true")
    args = parser.parse_args()
    result = analyze(args.degree, args.jets)
    for key, value in result.items():
        if key == "projected_generators" and not args.show_generators:
            print(f"{key}: {len(value)} generators (use --show-generators)", flush=True)
        else:
            print(f"{key}: {value}", flush=True)


if __name__ == "__main__":
    main()
