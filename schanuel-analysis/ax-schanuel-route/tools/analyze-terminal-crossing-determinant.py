"""Compute exact minors of the terminal-kernel crossing map."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

import sympy as sp
from flint import fmpq_mat


def load_anchor_analyzer():
    path = Path(__file__).with_name("analyze-logproduct-anchor-base-locus.py")
    spec = importlib.util.spec_from_file_location("anchor_base_locus", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load_anchor_analyzer()


def to_sympy(value):
    return sp.Rational(int(value.p), int(value.q))


def crossing_minor(
    degree: int,
    jets: int,
    factor_integer: bool = False,
    scan_windows: bool = False,
):
    _basis, labels, full = ANALYZER.rational_matrix(degree, jets + 1)
    old_indices = [index for index, (order, _n) in enumerate(labels) if order < jets]
    new_indices = [index for index, (order, _n) in enumerate(labels) if order == jets]
    old = fmpq_mat([[full[row, column] for column in range(full.ncols())] for row in old_indices])
    kernel, old_rank = ANALYZER.exact_nullspace(old)
    kernel_dimension = len(kernel)
    kernel_matrix = fmpq_mat(full.ncols(), kernel_dimension)
    for column, vector in enumerate(kernel):
        for row, value in enumerate(vector):
            kernel_matrix[row, column] = value
    new = fmpq_mat([[full[row, column] for column in range(full.ncols())] for row in new_indices])
    crossing = new * kernel_matrix
    sympy_crossing = sp.Matrix([
        [to_sympy(crossing[row, column]) for column in range(crossing.ncols())]
        for row in range(crossing.nrows())
    ])
    _reduced, pivot_rows = sympy_crossing.T.rref()
    selected_rows = list(pivot_rows[:kernel_dimension])
    square = sympy_crossing[selected_rows, :]
    determinant = square.det(method="domain-ge") if len(selected_rows) == kernel_dimension else 0
    numerator, denominator = sp.fraction(determinant)
    result = {
        "degree": degree,
        "last_nonsaturated_jets": jets,
        "old_rank": old_rank,
        "kernel_dimension": kernel_dimension,
        "new_row_count": len(new_indices),
        "crossing_rank": crossing.rank(),
        "selected_angular_exponents": [labels[new_indices[row]][1] for row in selected_rows],
        "determinant_nonzero": determinant != 0,
        "numerator_digits": len(str(abs(int(numerator)))) if numerator else 1,
        "denominator_digits": len(str(abs(int(denominator)))) if denominator else 1,
    }
    parity_ranks = {}
    for parity in (0, 1):
        parity_rows = [
            row for row, matrix_row in enumerate(new_indices)
            if labels[matrix_row][1] % 2 == parity
        ]
        parity_matrix = fmpq_mat([
            [crossing[row, column] for column in range(crossing.ncols())]
            for row in parity_rows
        ])
        parity_ranks["even" if parity == 0 else "odd"] = parity_matrix.rank()
    result["parity_row_ranks"] = parity_ranks
    if scan_windows:
        window_results = []
        for start in range(crossing.nrows() - kernel_dimension + 1):
            window = fmpq_mat([
                [crossing[row, column] for column in range(crossing.ncols())]
                for row in range(start, start + kernel_dimension)
            ])
            left = labels[new_indices[start]][1]
            right = labels[new_indices[start + kernel_dimension - 1]][1]
            window_results.append((left, right, window.rank() == kernel_dimension))
        result["consecutive_window_count"] = len(window_results)
        result["singular_consecutive_windows"] = [
            (left, right) for left, right, nonsingular in window_results if not nonsingular
        ]
    if factor_integer:
        result["numerator_factorization"] = sp.factorint(abs(int(numerator))) if numerator else {}
        result["denominator_factorization"] = sp.factorint(abs(int(denominator))) if denominator else {}
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--jets", type=int, required=True)
    parser.add_argument("--factor", action="store_true")
    parser.add_argument("--scan-windows", action="store_true")
    args = parser.parse_args()
    result = crossing_minor(args.degree, args.jets, args.factor, args.scan_windows)
    for key, value in result.items():
        print(f"{key}: {value}", flush=True)


if __name__ == "__main__":
    main()
