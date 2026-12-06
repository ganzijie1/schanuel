#!/usr/bin/env python3
"""Test polynomial finite-difference structure of the terminal residual rows."""

from __future__ import annotations

import argparse
import importlib.util
import math
from pathlib import Path

from flint import nmod_mat


def load_analyzer():
    path = Path(__file__).with_name("analyze-logproduct-stirling-hilbert.py")
    spec = importlib.util.spec_from_file_location("stirling_hilbert", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load_analyzer()


def sparse_matrix(rows, columns: int, prime: int):
    matrix = nmod_mat(len(rows), columns, prime)
    for row_index, row in enumerate(rows):
        for column, value in row.items():
            matrix[row_index, column] = value
    return matrix


def differences(matrix: nmod_mat, prime: int):
    current = matrix
    profile = [(0, current.nrows(), current.rank())]
    order = 0
    while current.nrows() > 1:
        following = nmod_mat(current.nrows() - 1, current.ncols(), prime)
        for row in range(following.nrows()):
            for column in range(following.ncols()):
                following[row, column] = current[row + 1, column] - current[row, column]
        current = following
        order += 1
        profile.append((order, current.nrows(), current.rank()))
        if current.rank() == 0:
            break
    return profile


def constant_recurrence(matrix: nmod_mat, order: int, prime: int):
    equation_count = max(0, matrix.nrows() - order) * matrix.ncols()
    equations = nmod_mat(equation_count, order + 1, prime)
    equation = 0
    for start in range(matrix.nrows() - order):
        for column in range(matrix.ncols()):
            for shift in range(order + 1):
                equations[equation, shift] = matrix[start + shift, column]
            equation += 1
    kernel, nullity = equations.nullspace()
    coefficients = None
    if nullity:
        coefficients = [int(kernel[row, 0]) for row in range(order + 1)]
        if coefficients[-1]:
            inverse = pow(coefficients[-1], -1, prime)
            coefficients = [(value * inverse) % prime for value in coefficients]
    return nullity, coefficients


def polynomializing_weights(matrix: nmod_mat, degree_bound: int, prime: int):
    weights = [None] * matrix.nrows()
    for start in range(matrix.nrows() - degree_bound):
        window = nmod_mat([
            [int(matrix[start + row, column]) for column in range(matrix.ncols())]
            for row in range(degree_bound + 1)
        ], prime)
        relation, nullity = window.transpose().nullspace()
        if nullity != 1:
            return None
        local = []
        for shift in range(degree_bound + 1):
            denominator = (
                (-1 if (degree_bound - shift) % 2 else 1)
                * math.comb(degree_bound, shift)
            ) % prime
            local.append(int(relation[shift, 0]) * pow(denominator, -1, prime) % prime)
        if start == 0:
            if not local[0]:
                return None
            scale = pow(local[0], -1, prime)
            for shift, value in enumerate(local):
                weights[shift] = value * scale % prime
        else:
            scale = None
            for shift in range(degree_bound):
                known = weights[start + shift]
                if local[shift]:
                    candidate = known * pow(local[shift], -1, prime) % prime
                    if scale is None:
                        scale = candidate
                    elif scale != candidate:
                        return None
                elif known:
                    return None
            if scale is None:
                return None
            value = local[-1] * scale % prime
            if weights[start + degree_bound] not in (None, value):
                return None
            weights[start + degree_bound] = value
    return weights


def singular_maximal_windows(matrix: nmod_mat, width: int, prime: int):
    singular = []
    for start in range(matrix.nrows() - width + 1):
        window = nmod_mat([
            [int(matrix[start + row, column]) for column in range(matrix.ncols())]
            for row in range(width)
        ], prime)
        if window.rank() != width:
            singular.append(start)
    return singular


def analyze(L: int, Q: int, prime: int):
    basis, labels, rows = ANALYZER.labeled_rows(L, Q + 1, prime)
    old_indices = [index for index, (q, _n) in enumerate(labels) if q < Q]
    new_indices = [index for index, (q, _n) in enumerate(labels) if q == Q]
    old = sparse_matrix([rows[index] for index in old_indices], len(basis), prime)
    kernel, nullity = old.nullspace()
    new = sparse_matrix([rows[index] for index in new_indices], len(basis), prime)
    crossing = new * kernel
    result = {"L": L, "Q": Q, "nullity": nullity, "slices": {}}
    for parity in (0, 1):
        selected = [
            row for row, index in enumerate(new_indices)
            if labels[index][1] % 2 == parity
        ]
        block = nmod_mat([
            [int(crossing[row, column]) for column in range(crossing.ncols())]
            for row in selected
        ], prime)
        profile = differences(block, prime)
        recurrence_nullity, recurrence = constant_recurrence(
            block, block.rank(), prime
        )
        weights = polynomializing_weights(block, block.rank(), prime)
        weight_ratios = None
        if weights is not None and all(weights):
            weight_ratios = [
                weights[index + 1] * pow(weights[index], -1, prime) % prime
                for index in range(len(weights) - 1)
            ]
        singular_windows = singular_maximal_windows(block, block.rank(), prime)
        result["slices"]["even" if parity == 0 else "odd"] = {
            "exponent_range": (
                labels[new_indices[selected[0]]][1],
                labels[new_indices[selected[-1]]][1],
            ),
            "row_count": block.nrows(),
            "rank": block.rank(),
            "difference_profile": profile,
            "recurrence_nullity": recurrence_nullity,
            "recurrence": recurrence,
            "polynomializing_weights": weights,
            "weight_ratios": weight_ratios,
            "singular_maximal_windows": singular_windows,
        }
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--jets", type=int, required=True)
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    result = analyze(args.degree, args.jets, args.prime)
    print(f"L={result['L']} Q={result['Q']} nullity={result['nullity']}")
    for name, data in result["slices"].items():
        print(
            f"{name}: range={data['exponent_range']} rows={data['row_count']} "
            f"rank={data['rank']} recurrence_nullity={data['recurrence_nullity']} "
            f"singular_maximal_windows={data['singular_maximal_windows']}"
        )
