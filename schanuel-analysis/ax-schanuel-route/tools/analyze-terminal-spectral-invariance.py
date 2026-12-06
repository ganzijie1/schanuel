#!/usr/bin/env python3
"""Test which natural frequency operators preserve the preterminal kernel."""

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


def difference_conjugate(size: int, prime: int):
    """C^-1 diag(0,...,size-1) C for forward-difference columns."""
    change = nmod_mat(size, size, prime)
    for node in range(size):
        for order in range(node, size):
            change[node, order] = (
                (-1 if (order - node) % 2 else 1) * math.comb(order, node)
            ) % prime
    diagonal = nmod_mat(size, size, prime)
    for node in range(size):
        diagonal[node, node] = node
    return change.inv() * diagonal * change


def transform_kernel(kernel, basis, small, axis: int, prime: int):
    index = {label: position for position, label in enumerate(basis)}
    transformed = nmod_mat(kernel.nrows(), kernel.ncols(), prime)
    for target, (i, j, first, second) in enumerate(basis):
        target_order = first if axis == 0 else second
        for source_order in range(small.ncols()):
            coefficient = int(small[target_order, source_order])
            if not coefficient:
                continue
            label = (
                (i, j, source_order, second)
                if axis == 0
                else (i, j, first, source_order)
            )
            source = index[label]
            for column in range(kernel.ncols()):
                transformed[target, column] += coefficient * kernel[source, column]
    return transformed


def analyze(degree: int, jets: int, prime: int):
    basis, labels, rows = ANALYZER.labeled_rows(degree, jets + 1, prime)
    old_rows = [row for label, row in zip(labels, rows) if label[0] < jets]
    old = sparse_matrix(old_rows, len(basis), prime)
    full_kernel, nullity = old.nullspace()
    kernel = nmod_mat(full_kernel.nrows(), nullity, prime)
    for row in range(full_kernel.nrows()):
        for column in range(nullity):
            kernel[row, column] = full_kernel[row, column]

    spectral = difference_conjugate(2 * degree + 1, prime)
    first = transform_kernel(kernel, basis, spectral, 0, prime)
    second = transform_kernel(kernel, basis, spectral, 1, prime)

    candidates = {
        "first": first,
        "second": second,
        "sum": first + second,
        "difference": first - second,
    }
    leakage = {name: (old * image).rank() for name, image in candidates.items()}
    return nullity, spectral, leakage


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--jets", type=int, required=True)
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    nullity, spectral, leakage = analyze(args.degree, args.jets, args.prime)
    print(f"L={args.degree} Q={args.jets} kernel={nullity}")
    print("frequency operator in forward-difference coordinates:")
    print(spectral)
    for name, rank in leakage.items():
        print(f"{name}: leakage_rank={rank}")
