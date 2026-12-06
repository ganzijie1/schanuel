"""Audit the same-grade old image and endpoint block in Note 1110."""

from __future__ import annotations

import argparse
import importlib.util
from math import comb
from pathlib import Path

import sympy as sp
from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "shell_labels", HERE / "check-residual-kernel-shell-labels.py"
)
assert SPEC is not None and SPEC.loader is not None
SHELL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SHELL)


def select(matrix, columns):
    return nmod_mat(
        [[matrix[i, j] for j in columns] for i in range(matrix.nrows())],
        matrix.modulus(),
    )


def same_grade(s: int, level: int, b: int):
    B = s * s + 3 * s + 1
    R = 2 * (s + 1) ** 2
    matrix, rows, columns = SHELL.page_data(s, level)
    old_count = B * R + s * (R - 2)
    old = SHELL.row_slice(matrix, 0, old_count)
    degree = 1 + 2 * b - B
    kappas = [a + v - u for (u, a, _r, v) in columns]
    high = [j for j, value in enumerate(kappas) if value > degree]
    equal = [j for j, value in enumerate(kappas) if value == degree]
    high_rank = select(old, high).rank()
    reduced, total_rank = select(old, high + equal).rref()
    grade_rank = total_rank - high_rank
    grade = nmod_mat(grade_rank, len(equal), old.modulus())
    for i in range(grade_rank):
        for j in range(len(equal)):
            grade[i, j] = reduced[high_rank + i, len(high) + j]
    labels = [columns[j] for j in equal]
    low = [j for j, (_u, a, _r, v) in enumerate(labels) if a + v < 2 * b]
    top = [j for j, (_u, a, _r, v) in enumerate(labels) if a + v == 2 * b]
    return grade, labels, select(grade, low), select(grade, top), rows, columns, matrix


def endpoint_matrix(b: int):
    N = 2 * b
    values = []
    for j in range(N + 1):
        row = []
        for v in range(N + 1):
            a = N - v
            beta = j + 1 - v
            if beta < 0:
                value = 0
            elif a == 0:
                value = int(beta == 0)
            else:
                value = (-1) ** beta * comb(a + beta - 1, beta)
            row.append(value)
        values.append(row)
    return sp.Matrix(values)


def audit_small_pages(max_s: int):
    reports = []
    for s in range(1, max_s + 1):
        for level in range(s):
            n = s - level
            for b in range((n + 1) // 2):
                grade, labels, low, top, *_ = same_grade(s, level, b)
                assert grade.rank() == len(labels)
                assert low.rank() == low.ncols()
                assert top.rank() == top.ncols()
                reports.append((s, level, n, b, len(labels), grade.rank()))
    return reports


def audit_b1_actual():
    s, level, b = 3, 0, 1
    B = 19
    grade, _labels, _low, _top, rows, columns, matrix = same_grade(s, level, b)
    degree = -16
    old_count = B * 32 + 3 * 30
    row_indices = [
        i for i, (q, d, _layer) in enumerate(rows[:old_count]) if d - q == degree
    ]
    column_indices = [
        j for j, (u, a, _r, v) in enumerate(columns) if a + v - u == degree
    ]
    actual = sp.Matrix(
        [[int(matrix[i, j]) for j in column_indices] for i in row_indices]
    ).applyfunc(lambda value: value if value <= 500001 else value - 1000003)
    expected = sp.Matrix(
        [
            [1, 0, 0, 0, 0, 0],
            [0, 1, 0, 0, 0, 0],
            [0, -1, 1, 1, 0, 0],
            [0, 1, 0, -2, 1, 0],
            [0, -1, 0, 3, -1, 1],
            [0, 1, 0, -4, 1, 0],
        ]
    )
    assert actual == expected
    schur = actual[3:, 3:] - actual[3:, :3] * actual[:3, :3].inv() * actual[:3, 3:]
    assert schur == endpoint_matrix(1)
    assert schur.det() == -2


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=3)
    parser.add_argument("--max-b", type=int, default=6)
    args = parser.parse_args()
    reports = audit_small_pages(args.max_s)
    audit_b1_actual()
    for b in range(1, args.max_b + 1):
        assert endpoint_matrix(b).det() == -2 * b
    print(f"same-grade old image: {reports}")
    print(f"endpoint determinants det=-2b: passed through b={args.max_b}")


if __name__ == "__main__":
    main()
