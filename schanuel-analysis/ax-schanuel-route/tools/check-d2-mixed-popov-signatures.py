#!/usr/bin/env python3
"""Exact mixed Hermite--Pade kernel counts and leading signatures."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

import sympy as sp
from flint import fmpq_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "d2_counterexample", HERE / "check-d2-finite-lower-packet-counterexample.py")
assert SPEC is not None and SPEC.loader is not None
COEFFICIENTS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(COEFFICIENTS)


def active_chart(s: int):
    answer = []
    for v in range(s + 1):
        q = s - v
        n = 2 * q + 1
        block = [(a, 0, v) for a in range(n + 1)]
        for r in range(1, q + 1):
            block.extend(((n - r, r, v), (n - r - 1, r, v)))
        answer.extend(block)
    return [c for c in answer if c not in ((0, 0, 0), (1, 0, 0))]


def exact_matrix(s: int):
    B = s * s + 3 * s + 1
    chart = active_chart(s)
    labels = [(u,) + c for u in range(B) for c in chart]
    rows = [(q, d) for q in range(B) for d in range(2, len(chart) + 2)]
    matrix = fmpq_mat(len(rows), len(labels))
    for i, (q, d) in enumerate(rows):
        for j, (u, a, r, v) in enumerate(labels):
            value = COEFFICIENTS.coefficient((a, r, v), d, q - u)
            matrix[i, j] = str(value)
    return B, chart, labels, rows, matrix


def subrank(matrix, indices):
    if not indices:
        return 0
    sub = fmpq_mat(matrix.nrows(), len(indices))
    for i in range(matrix.nrows()):
        for k, j in enumerate(indices):
            sub[i, k] = matrix[i, j]
    return sub.rank()


def diagonal_formula(s: int, v: int) -> int:
    if v == 0:
        return 3 * s * (s + 1)
    q = s - v
    return 2 * (2 * q + 1) * s - q * (q - 1)


def filtration_signature(s, labels, matrix, max_v):
    slopes = [u - a - v for u, a, _r, v in labels]
    answer = []
    previous = 0
    for slope in range(min(slopes), max(slopes) + 1):
        indices = [i for i, value in enumerate(slopes)
                   if value <= slope and labels[i][3] <= max_v]
        full = len(indices) - subrank(matrix, indices)
        pure = 0
        for v in range(max_v + 1):
            block = [i for i in indices if labels[i][3] == v]
            pure += len(block) - subrank(matrix, block)
        mixed = full - pure
        if mixed != previous:
            answer.append((slope, mixed - previous))
        previous = mixed
    return answer, previous


S1_MIXED = [
    {
        (0, 1, 1, 0): 3, (1, 2, 0, 0): -6,
        (1, 2, 1, 0): -4, (1, 1, 1, 0): 2,
        (2, 2, 0, 0): -4, (2, 3, 0, 0): -1,
        (2, 2, 1, 0): -4, (2, 1, 0, 1): 2,
    },
    {
        (1, 1, 1, 0): 6, (2, 2, 0, 0): -12,
        (2, 2, 1, 0): -9, (2, 1, 1, 0): -4,
        (2, 0, 0, 1): 6, (3, 2, 0, 0): 2,
    },
    {
        (3, 1, 1, 0): -1, (3, 0, 0, 1): 2,
    },
    {
        (1, 1, 1, 0): -2, (2, 2, 0, 0): 4,
        (2, 2, 1, 0): 3, (2, 1, 1, 0): 1,
        (2, 0, 0, 1): -2, (3, 1, 0, 1): 1,
    },
]


def audit_s1_generators(labels, rows, matrix):
    vectors = []
    wall_leads = []
    for generator in S1_MIXED:
        vector = fmpq_mat(len(labels), 1)
        for label, value in generator.items():
            vector[labels.index(label), 0] = value
        assert matrix * vector == fmpq_mat(matrix.nrows(), 1)
        vectors.append(vector)

        outputs = []
        for q in range(5, 10):
            for d in range(2, 12):
                value = sum(
                    coefficient * COEFFICIENTS.coefficient(label[1:], d,
                                                             q - label[0])
                    for label, coefficient in generator.items()
                )
                if value:
                    outputs.append((q, d, value))
        wall_leads.append(outputs[0])
    assert wall_leads == [(5, 6, 2), (5, 4, 2),
                          (5, 3, 1), (5, 5, sp.Rational(-3, 2))]

    # Independence modulo the direct sum of the pure-v kernels.
    pure_columns = []
    sympy_matrix = sp.Matrix([[sp.Rational(str(matrix[i, j]))
                               for j in range(matrix.ncols())]
                              for i in range(matrix.nrows())])
    for v in (0, 1):
        indices = [i for i, label in enumerate(labels) if label[3] == v]
        block = sympy_matrix[:, indices]
        for kernel_vector in block.nullspace():
            lifted = sp.zeros(len(labels), 1)
            for k, index in enumerate(indices):
                lifted[index] = kernel_vector[k]
            pure_columns.append(lifted)
    mixed_columns = [sp.Matrix([sp.Rational(str(vector[i, 0]))
                                for i in range(len(labels))])
                     for vector in vectors]
    pure = sp.Matrix.hstack(*pure_columns)
    assert sp.Matrix.hstack(pure, *mixed_columns).rank() == pure.rank() + 4
    return wall_leads


def audit(s: int):
    _B, _chart, labels, rows, matrix = exact_matrix(s)
    full = len(labels) - matrix.rank()
    expected_full = s * (s + 1) * (3 * s * s + 8 * s + 7) // 3
    assert full == expected_full

    pure = 0
    for v in range(s + 1):
        indices = [i for i, label in enumerate(labels) if label[3] == v]
        nullity = len(indices) - subrank(matrix, indices)
        assert nullity == diagonal_formula(s, v), (s, v, nullity)
        pure += nullity
    expected_pure = s * (s + 1) * (5 * s + 7) // 3
    expected_mixed = s * s * (s + 1) * (s + 1)
    assert pure == expected_pure
    assert full - pure == expected_mixed

    signature, mixed = filtration_signature(s, labels, matrix, s)
    assert mixed == expected_mixed
    height_signatures = {}
    for height in range(1, s + 1):
        height_signatures[height] = filtration_signature(
            s, labels, matrix, height)[0]

    report = {
        "s": s,
        "full": full,
        "pure_diagonal": pure,
        "mixed": mixed,
        "slope_signature": signature,
        "Hermite_height_signatures": height_signatures,
    }
    if s == 1:
        report["mixed_wall_leads"] = audit_s1_generators(labels, rows, matrix)
    print(report)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2])
    args = parser.parse_args()
    for page in args.pages:
        audit(page)
    print("PASS over Q: mixed counts, filtrations, and page-one generators")
