#!/usr/bin/env python3
"""Test reversed even-jet total positivity for arbitrary Jacobi weights."""

from __future__ import annotations

import argparse
import itertools
import math
import random

import sympy as sp


def jet_matrix(betas: list[int]) -> sp.Matrix:
    degree = len(betas)
    maximum_power = 3 * degree
    powers = [[sp.Integer(0)] * (degree + 1) for _ in range(maximum_power + 1)]
    powers[0][0] = sp.Integer(1)
    for power in range(maximum_power):
        for state, value in enumerate(powers[power]):
            if state < degree:
                powers[power + 1][state + 1] += value
            if state:
                powers[power + 1][state - 1] += value * betas[state - 1]

    matrix = sp.zeros(degree + 1, degree + 1)
    for jet in range(degree + 1):
        for state in range(degree + 1):
            matrix[jet, degree - state] = sp.Rational(
                math.factorial(state) * powers[state + 2 * jet][state],
                math.factorial(state + 2 * jet),
            )
    return matrix


def first_exception(matrix: sp.Matrix):
    dimension = matrix.rows
    for size in range(1, dimension + 1):
        for rows in itertools.combinations(range(dimension), size):
            for columns in itertools.combinations(range(dimension), size):
                determinant = matrix[list(rows), list(columns)].det(method="domain-ge")
                if determinant <= 0:
                    return rows, columns, determinant
    return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, default=4)
    parser.add_argument("--samples", type=int, default=20)
    parser.add_argument("--maximum-weight", type=int, default=20)
    parser.add_argument("--seed", type=int, default=20261129)
    args = parser.parse_args()
    generator = random.Random(args.seed)
    for sample in range(args.samples):
        betas = [generator.randint(1, args.maximum_weight) for _ in range(args.degree)]
        exception = first_exception(jet_matrix(betas))
        print(f"sample={sample} betas={betas} exception={exception}", flush=True)
        if exception is not None:
            break

