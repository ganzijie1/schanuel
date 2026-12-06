#!/usr/bin/env python3
"""Check the odd-residue obstruction to half-Ferrers successor closure."""

from __future__ import annotations

import argparse
import importlib.util
from math import factorial
from pathlib import Path

import sympy as sp
from flint import nmod_mat


y = sp.symbols("y")
HERE = Path(__file__).resolve().parent


def coefficient(power: int, depth: int):
    return sp.Rational(
        factorial(power)
        * int(sp.functions.combinatorial.numbers.stirling(power + depth, power)),
        factorial(power + depth),
    )


def half_depths(n: int, b: int):
    half_count = (n + 1) // 2
    assert 0 <= b < half_count
    H = half_count - 1 - b
    return tuple(2 * j for j in range(H + 1))


def residual(n: int, b: int, values):
    depths = half_depths(n, b)
    H = (len(depths) - 1)
    assert len(values) == H + 1
    power = 2 * b - 1
    answer = []
    for k in range(H):
        value = sum(
            coefficient(power, 2 * (k - j) + 1) * values[j]
            for j in range(k + 1)
        )
        answer.append(sp.simplify(value))
    return tuple(answer)


def audit_closed_form(max_n: int):
    failures = []
    for n in range(1, max_n + 1):
        half_count = (n + 1) // 2
        for b in range(1, half_count):
            depths = half_depths(n, b)
            H = len(depths) - 1
            completed = tuple(range(2 * H + 1))
            assert all(depth in completed for depth in depths)
            if H == 0:
                continue
            first_spill = coefficient(2 * b - 1, 1)
            assert first_spill == sp.Rational(2 * b - 1, 2)
            assert 1 not in depths and first_spill != 0
            anchor_residual = residual(n, b, [1] + [0] * H)
            odd_part = tuple(coefficient(2 * b - 1, 2 * k + 1)
                             for k in range(H))
            assert anchor_residual == odd_part

            # The completed prefix carries an upper-unitriangular
            # Toeplitz convolution matrix.
            size = 2 * H + 1
            toeplitz = sp.Matrix(
                size,
                size,
                lambda i, j: coefficient(2 * b - 1, j - i)
                if j >= i else 0,
            )
            assert toeplitz.det() == 1
            failures.append((n, b, depths, first_spill))

    assert failures and failures[0][:3] == (5, 1, (0, 2))
    return failures


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def audit_actual_first_failure(prime: int = 1_000_003):
    pcl = load("check-pascal-component-modp.py", "successor_pcl")
    s = n = 5
    level = 0
    matrices = []
    row_labels = None
    for current_level in (level, level + 1):
        matrix, row_labels, _ = pcl.SHELL.page_data(s, current_level, prime)
        matrices.append(matrix)
    assert row_labels is not None
    B = s * s + 3 * s + 1
    R = 2 * (s + 1) ** 2
    lower_count = B * R
    boundary_labels = row_labels[lower_count:]
    kernels = [
        pcl.SHELL.residual_boundary_kernel(matrix, lower_count, prime)
        for matrix in matrices
    ]
    shell = pcl.SHELL.quotient_basis(kernels[0], kernels[1], prime)
    assert shell.nrows() == 8

    order = sorted(
        range(len(boundary_labels)),
        key=lambda j: (boundary_labels[j][1] - boundary_labels[j][0], j),
    )
    ordered = nmod_mat(
        [[shell[i, j] for j in order] for i in range(shell.nrows())], prime
    )
    reduced, rank = ordered.rref()
    counts = {}
    pivot_labels = []
    for i in range(rank):
        pivot = next(j for j in range(ordered.ncols()) if reduced[i, j])
        label = boundary_labels[order[pivot]]
        grade = label[1] - label[0]
        counts[grade] = counts.get(grade, 0) + 1
        pivot_labels.append(label)
    assert counts == {-40: 1, -39: 3, -38: 3, -37: 1}
    assert (42, 5, "old") in pivot_labels
    return {"grade_dimensions": counts, "pivot_labels": pivot_labels}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=20)
    parser.add_argument("--actual", action="store_true")
    args = parser.parse_args()
    assert args.max_n >= 5
    failures = audit_closed_form(args.max_n)
    print("PASS: naive half-Ferrers successor closure first fails at n=5,b=1")
    print("first failures:", failures[:8])
    if args.actual:
        print("actual n=5 shell:", audit_actual_first_failure())


if __name__ == "__main__":
    main()
