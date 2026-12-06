"""Split actual residual shell images into triangle and half blocks."""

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
PRIME = SHELL.PRIME


def stack(first, second):
    answer = nmod_mat(first.nrows() + second.nrows(), first.ncols(), first.modulus())
    for i in range(first.nrows()):
        for j in range(first.ncols()):
            answer[i, j] = first[i, j]
    for i in range(second.nrows()):
        for j in range(second.ncols()):
            answer[first.nrows() + i, j] = second[i, j]
    return answer


def audit_page(s: int):
    matrices = []
    row_labels = source_labels = None
    for level in range(s + 1):
        matrix, row_labels, source_labels = SHELL.page_data(s, level, PRIME)
        matrices.append(SHELL.normalize_source_basis(matrix, s, level, PRIME))
    assert row_labels is not None
    lower_count = (s * s + 3 * s + 1) * 2 * (s + 1) ** 2
    kernels = [
        SHELL.residual_boundary_kernel(matrix, lower_count, PRIME)
        for matrix in matrices
    ]
    boundary_labels = row_labels[lower_count:]
    reports = []

    for level in range(s):
        n = s - level
        if s == 1 and level == 0:
            continue
        h = (n + 1) // 2
        shell = SHELL.quotient_basis(kernels[level], kernels[level + 1], PRIME)
        Q = s * s + 4 * s + 1
        ferrers_labels = (
            [(Q - j, n + 2 - j, "current" if j == 0 else "old") for j in range(n)]
            + [
                (Q - (n - 1) - j, 2 + j, "current" if n == 1 and j == 0 else "old")
                for j in range(h)
            ]
        )
        indices = [boundary_labels.index(label) for label in ferrers_labels]
        minor = nmod_mat(shell.nrows(), len(indices), PRIME)
        for i in range(shell.nrows()):
            for j, column in enumerate(indices):
                minor[i, j] = shell[i, column]
        if minor.rank() != shell.nrows():
            reports.append({"n": n, "chart_full": False})
            continue
        shell = minor.inv() * shell

        current = matrices[level]
        nxt = matrices[level + 1]
        lower = SHELL.row_slice(current, 0, lower_count)
        current_boundary = SHELL.row_slice(current, lower_count, current.nrows())
        next_boundary = SHELL.row_slice(nxt, lower_count, nxt.nrows())
        image = nmod_mat(shell.nrows(), current.ncols(), PRIME)
        for i in range(shell.nrows()):
            relation = nmod_mat([[shell[i, j] for j in range(shell.ncols())]], PRIME)
            mu = SHELL.lift_boundary_relation(lower, current_boundary, relation, PRIME)
            lifted = mu * lower + relation * next_boundary
            for j in range(image.ncols()):
                image[i, j] = lifted[0, j]

        triangle = SHELL.row_slice(image, 0, n)
        half = SHELL.row_slice(image, n, n + h)
        relative_half_rank = stack(triangle, half).rank() - triangle.rank()

        triangle_relation = SHELL.row_slice(shell, 0, n)
        half_relation = SHELL.row_slice(shell, n, n + h)
        current_columns = [
            index for index, label in enumerate(boundary_labels) if label[2] == "current"
        ]

        def current_support(matrix):
            return sorted(
                {
                    boundary_labels[column][1]
                    for row in range(matrix.nrows())
                    for column in current_columns
                    if matrix[row, column]
                }
            )

        reports.append(
            {
                "n": n,
                "chart_full": True,
                "triangle_rank": triangle.rank(),
                "half_rank": half.rank(),
                "relative_half_rank": relative_half_rank,
                "triangle_current_deficits": current_support(triangle_relation),
                "half_current_deficits": current_support(half_relation),
                "claimed_bound_holds": all(
                    deficit <= n + 2 for deficit in current_support(half_relation)
                ),
            }
        )
    return reports


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[2, 3])
    args = parser.parse_args()
    saw_counterexample = False
    for page in args.pages:
        reports = audit_page(page)
        print({"s": page, "shells": reports}, flush=True)
        for report in reports:
            if not report.get("chart_full"):
                continue
            assert report["triangle_rank"] == report["n"]
            assert report["relative_half_rank"] == (report["n"] + 1) // 2
            saw_counterexample |= not report["claimed_bound_holds"]
    if 3 in args.pages:
        assert saw_counterexample
    print("PASS: shell-restricted triangle/half relative ranks audited")


if __name__ == "__main__":
    main()
