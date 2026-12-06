#!/usr/bin/env python3
"""Fast finite-field audit of Pascal-component mixing in shell quotients."""

from __future__ import annotations

import argparse
import importlib.util
import itertools
from math import comb
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SHELL = load("check-residual-kernel-shell-labels.py", "pcl_shell")


def selected_columns(matrix, columns, prime):
    return nmod_mat([[matrix[i, j] for j in columns]
                     for i in range(matrix.nrows())], prime)


def signed(value, prime):
    value = int(value)
    return value if value <= prime // 2 else value - prime


def component_labels(s: int, n: int, b: int, boundary_labels):
    B = s * s + 3 * s + 1
    J = B + s
    q0 = J - (n - 1) - b
    d0 = 2 + b
    result = []
    expected = {}
    ell0 = max(0, (n - 1 + b - s + 1) // 2)
    for ell in range(ell0, b + 1):
        for r in range(ell + 1):
            q = q0 + 2 * ell + r
            d = d0 + 2 * ell + r
            label = (q, d, "current" if q == J else "old")
            if label in boundary_labels:
                result.append(label)
                expected[label] = (1 if ell == 0 else
                                   -comb(ell, r) * 3 ** (ell-r) * 2 ** r)
    return result, expected


def half_anchor(s: int, n: int, b: int):
    B = s * s + 3 * s + 1
    J = B + s
    ell0 = max(0, (n - 1 + b - s + 1) // 2)
    q = J - (n - 1) - b + 2 * ell0
    d = 2 + b + 2 * ell0
    return (q, d, "current" if q == J else "old")


def audit(s: int, n: int, prime: int):
    assert 1 <= n <= s
    level = s - n
    matrices = []
    row_labels = None
    for m in (level, level + 1):
        matrix, row_labels, _ = SHELL.page_data(s, m, prime)
        # Left dependencies are unchanged by the invertible source
        # normalization, so K_m can be computed before that costly change.
        matrices.append(matrix)
    assert row_labels is not None
    B = s * s + 3 * s + 1
    R = 2 * (s + 1) ** 2
    J = B + s
    lower_count = B * R
    boundary_labels = row_labels[lower_count:]
    kernels = [SHELL.residual_boundary_kernel(a, lower_count, prime)
               for a in matrices]
    shell = SHELL.quotient_basis(kernels[0], kernels[1], prime)
    half_count = (n + 1) // 2
    expected_rank = n + half_count
    assert shell.nrows() == expected_rank, (s, n, shell.nrows(), expected_rank)

    ferrers_labels = (
        [(J-j, n+2-j, "current" if j == 0 else "old")
         for j in range(n)]
        + [half_anchor(s, n, b) for b in range(half_count)])
    ferrers_columns = [boundary_labels.index(label) for label in ferrers_labels]
    minor = selected_columns(shell, ferrers_columns, prime)
    ferrers_chart_rank = minor.rank()
    chosen_half_labels = ferrers_labels[n:]
    if ferrers_chart_rank < expected_rank:
        choices = []
        for b in range(half_count):
            labels, _ = component_labels(s, n, b, boundary_labels)
            choices.append(labels)
        replacement = None
        for anchors in itertools.product(*choices):
            labels = ferrers_labels[:n] + list(anchors)
            columns = [boundary_labels.index(label) for label in labels]
            trial = selected_columns(shell, columns, prime)
            if trial.rank() == expected_rank:
                replacement = (labels, columns, trial)
                break
        if replacement is None:
            formal_labels = list(dict.fromkeys(
                ferrers_labels[:n] +
                [label for group in choices for label in group]))
            formal_columns = [boundary_labels.index(label)
                              for label in formal_labels]
            formal_rank = selected_columns(shell, formal_columns, prime).rank()
            pivots = SHELL.pivot_columns(shell)
            triangle_columns = ferrers_columns[:n]
            triangle_projection = selected_columns(shell, triangle_columns, prime)
            full_kernel, nullity = triangle_projection.transpose().nullspace()
            coefficient_kernel = nmod_mat(full_kernel.nrows(), nullity, prime)
            for i in range(full_kernel.nrows()):
                for j in range(nullity):
                    coefficient_kernel[i, j] = full_kernel[i, j]
            half_subspace = coefficient_kernel.transpose() * shell
            half_formal = selected_columns(half_subspace, formal_columns[n:], prime)
            half_pivots = SHELL.pivot_columns(half_formal)
            diagonal_reports = []
            for b in range(half_count):
                diagonal = n + 1 + 2*b - J
                columns = [j for j, label in enumerate(boundary_labels)
                           if label[1] - label[0] == diagonal]
                block = selected_columns(half_subspace, columns, prime)
                diagonal_reports.append({
                    "b": b,
                    "diagonal_d_minus_q": diagonal,
                    "half_subspace_projection_rank": block.rank(),
                    "projection_rows": [[
                        (boundary_labels[column], signed(block[i, j], prime))
                        for j, column in enumerate(columns) if block[i, j]]
                        for i in range(block.nrows())],
                })
            return {
                "s": s, "n": n, "level": level, "prime": prime,
                "shell_dimension": shell.nrows(),
                "status": "base_ferrers_chart_deficient",
                "ferrers_chart_rank": ferrers_chart_rank,
                "formal_component_union_rank": formal_rank,
                "rank_defect": expected_rank - formal_rank,
                "triangle_projection_rank": triangle_projection.rank(),
                "half_subspace_dimension": nullity,
                "half_formal_projection_rank": half_formal.rank(),
                "half_formal_pivot_labels": [formal_labels[n+j]
                                             for j in half_pivots],
                "half_diagonal_reports": diagonal_reports,
                "ferrers_labels": ferrers_labels,
                "formal_component_labels": formal_labels,
                "actual_rref_pivot_labels": [boundary_labels[j]
                                             for j in pivots],
            }
        chart_labels, chart_columns, minor = replacement
        chosen_half_labels = chart_labels[n:]
    else:
        chart_labels = ferrers_labels
        chart_columns = ferrers_columns
    chart_rank = minor.rank()
    normalized = minor.inv() * shell
    half = nmod_mat([[normalized[n+b, j]
                      for j in range(normalized.ncols())]
                     for b in range(half_count)], prime)

    component_data = []
    diagonal_sets = []
    for b in range(half_count):
        labels, expected = component_labels(s, n, b, boundary_labels)
        columns = [boundary_labels.index(label) for label in labels]
        diagonal = n + 1 + 2*b - J
        diagonal_columns = [j for j, label in enumerate(boundary_labels)
                            if label[1] - label[0] == diagonal]
        diagonal_sets.append(diagonal_columns)
        anchor = chosen_half_labels[b]
        anchor_expected = expected[anchor]
        actual = {str(label): signed(half[b, boundary_labels.index(label)], prime)
                  for label in labels}
        component_data.append({
            "b": b,
            "diagonal_d_minus_q": diagonal,
            "component_labels": labels,
            "component_coefficients": actual,
            "weighted_pascal_coefficients": {
                str(label): signed(value * pow(anchor_expected, -1, prime), prime)
                for label, value in expected.items()},
            "component_matches_weighted_pascal": all(
                int(half[b, boundary_labels.index(label)]) ==
                value * pow(anchor_expected, -1, prime) % prime
                for label, value in expected.items()),
            "normalizing_anchor": anchor,
            "full_diagonal_support": [
                (boundary_labels[j], signed(half[b, j], prime))
                for j in diagonal_columns if half[b, j]],
        })

    cross = []
    for b in range(half_count):
        row_report = []
        for other in range(half_count):
            columns = diagonal_sets[other]
            coeffs = [(boundary_labels[j], signed(half[b, j], prime))
                      for j in columns if half[b, j]]
            block = selected_columns(half, columns, prime)
            prefix_rank = selected_columns(
                nmod_mat([[half[i, j] for j in range(half.ncols())]
                          for i in range(b+1)], prime), columns, prime).rank()
            earlier_rank = (selected_columns(
                nmod_mat([[half[i, j] for j in range(half.ncols())]
                          for i in range(b)], prime), columns, prime).rank()
                            if b else 0)
            row_report.append({
                "target_b": other,
                "nonzero_coefficients": coeffs,
                "all_half_rows_projection_rank": block.rank(),
                "earlier_rows_projection_rank": earlier_rank,
                "rank_after_this_row": prefix_rank,
                "removable_by_earlier_half_rows_on_this_diagonal":
                    prefix_rank == earlier_rank,
            })
        cross.append({"source_b": b, "projections": row_report})

    return {
        "s": s, "n": n, "level": level, "prime": prime,
        "shell_dimension": shell.nrows(),
        "ferrers_chart_rank": ferrers_chart_rank,
        "ferrers_labels": ferrers_labels,
        "replacement_chart_labels": chart_labels,
        "components": component_data,
        "cross_diagonal_projections": cross,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*",
                        default=["4:3", "4:4", "5:4", "5:5"])
    parser.add_argument("--primes", nargs="+", type=int,
                        default=[1_000_003, 1_000_033])
    args = parser.parse_args()
    for pair in args.pairs:
        s, n = map(int, pair.split(":"))
        for prime in args.primes:
            print(audit(s, n, prime), flush=True)
    print("PASS: modular shell quotients and Pascal-component diagonals audited")
