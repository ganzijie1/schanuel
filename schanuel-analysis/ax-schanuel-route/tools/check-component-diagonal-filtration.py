"""Audit the actual component filtration and its strictness failure."""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "shell_labels", HERE / "check-residual-kernel-shell-labels.py"
)
assert SPEC is not None and SPEC.loader is not None
SHELL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SHELL)


def row_slice(matrix, indices):
    return nmod_mat(
        [[matrix[i, j] for j in range(matrix.ncols())] for i in indices],
        matrix.modulus(),
    )


def audit_support(s: int):
    B = s * s + 3 * s + 1
    J = B + s
    R = 2 * (s + 1) ** 2
    for level in range(s + 1):
        matrix, rows, columns = SHELL.page_data(s, level)
        for i, (q, d, _layer) in enumerate(rows):
            omega = d - q + level
            for j, (u, a, _r, v) in enumerate(columns):
                if matrix[i, j]:
                    assert a + v - u <= omega

        # Deficit-zero rows and c0 columns form a triangular invertible block.
        c0_columns = [
            j for j, (u, a, r, v) in enumerate(columns) if (a, r, v) == (0, 0, 0)
        ]
        zero_rows = [i for i, (q, d, layer) in enumerate(rows) if layer == "lower" and d == 0]
        block = nmod_mat(B, B, matrix.modulus())
        for i, row in enumerate(zero_rows):
            for j, column in enumerate(c0_columns):
                block[i, j] = matrix[row, column]
        assert block.rank() == B
        for i in range(B):
            assert block[i, i] == 1

        for n in range(1, s + 1):
            for b in range((n + 1) // 2):
                u = B - 1 - 2 * b
                assert 0 <= u < B
                assert -u == 1 + 2 * b - B

    return J, R


def strictness_gap_s2_level1():
    s, level = 2, 1
    B = s * s + 3 * s + 1
    R = 2 * (s + 1) ** 2
    matrix, rows, columns = SHELL.page_data(s, level)
    old_count = B * R + s * (R - 2)
    old = SHELL.row_slice(matrix, 0, old_count)
    cutoff = 1 - B
    kappas = [a + v - u for (u, a, _r, v) in columns]

    prefix_indices = [
        i for i, (q, d, _layer) in enumerate(rows[:old_count])
        if d - q + level <= cutoff
    ]
    prefix_rank = row_slice(old, prefix_indices).rank()

    high_columns = [j for j, kappa in enumerate(kappas) if kappa > cutoff]
    high = nmod_mat(
        [[old[i, j] for j in high_columns] for i in range(old.nrows())],
        old.modulus(),
    )
    intersection_dimension = old.rank() - high.rank()
    assert prefix_rank == 0
    assert intersection_dimension == 1
    return prefix_rank, intersection_dimension


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-s", type=int, default=3)
    args = parser.parse_args()
    for s in range(1, args.max_s + 1):
        audit_support(s)
    prefix, intersection = strictness_gap_s2_level1()
    print(f"actual filtration support: passed through s={args.max_s}")
    print(f"minimal strictness gap: prefix={prefix}, intersection={intersection}")


if __name__ == "__main__":
    main()
