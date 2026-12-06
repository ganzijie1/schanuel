"""Check the exact Krawtchouk involution on terminal jet kernels."""

from __future__ import annotations

import argparse
import importlib.util
from math import comb
from pathlib import Path

from flint import fmpq, fmpq_mat


def load_analyzer():
    path = Path(__file__).with_name("analyze-logproduct-anchor-base-locus.py")
    spec = importlib.util.spec_from_file_location("anchor_base_locus", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load_analyzer()


def involution_matrix(basis, degree: int):
    frequency_degree = 2 * degree
    index = {basis_vector: position for position, basis_vector in enumerate(basis)}
    matrix = fmpq_mat(len(basis), len(basis))
    for column, (i, j, first, second) in enumerate(basis):
        sign = -1 if (i - j + first + second) % 2 else 1
        for new_first in range(first, frequency_degree + 1):
            first_value = comb(frequency_degree - first, new_first - first)
            for new_second in range(second, frequency_degree + 1):
                second_value = comb(frequency_degree - second, new_second - second)
                row = index[(i, j, new_first, new_second)]
                matrix[row, column] = sign * first_value * second_value
    return matrix


def identity(size: int):
    matrix = fmpq_mat(size, size)
    for diagonal in range(size):
        matrix[diagonal, diagonal] = 1
    return matrix


def row_matrix(rows, full):
    return fmpq_mat([[full[row, column] for column in range(full.ncols())] for row in rows])


def check(degree: int, jets: int):
    basis, labels, full = ANALYZER.rational_matrix(degree, jets + 1)
    involution = involution_matrix(basis, degree)
    assert involution * involution == identity(len(basis))

    old_indices = [index for index, (order, _n) in enumerate(labels) if order < jets]
    new_indices = [index for index, (order, _n) in enumerate(labels) if order == jets]
    old = row_matrix(old_indices, full)
    kernel, old_rank = ANALYZER.exact_nullspace(old)
    kernel_matrix = fmpq_mat(len(basis), len(kernel))
    for column, vector in enumerate(kernel):
        for row, value in enumerate(vector):
            kernel_matrix[row, column] = value
    assert old * involution * kernel_matrix == fmpq_mat(old.nrows(), len(kernel))

    crossing = row_matrix(new_indices, full) * kernel_matrix
    reflected_crossing = row_matrix(new_indices, full) * involution * kernel_matrix
    for row, index in enumerate(new_indices):
        sign = -1 if labels[index][1] % 2 else 1
        for column in range(crossing.ncols()):
            assert reflected_crossing[row, column] == sign * crossing[row, column]

    negative_anchor = fmpq_mat(1, len(basis))
    positive_anchor = fmpq_mat(1, len(basis))
    for column, (i, j, first, second) in enumerate(basis):
        if i == 0 and j == 0:
            negative_anchor[0, column] = fmpq((-1) ** (first + second) * 2**second, 2**first * 3**second)
            positive_anchor[0, column] = fmpq(1**first * 2**second)
    scalar = fmpq(1, 6 ** (2 * degree))
    assert negative_anchor * involution == scalar * positive_anchor

    return {
        "degree": degree,
        "jets": jets,
        "source_dimension": len(basis),
        "old_rank": old_rank,
        "kernel_dimension": len(kernel),
        "involution_trace": sum(int(involution[i, i]) for i in range(len(basis))),
        "reflection_checked_rows": len(new_indices),
        "anchor_scalar": scalar,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--jets", type=int, required=True)
    args = parser.parse_args()
    for key, value in check(args.degree, args.jets).items():
        print(f"{key}: {value}", flush=True)


if __name__ == "__main__":
    main()
