#!/usr/bin/env python3
"""Structural diagnostics for the full-filtered overlap Ferrers minors."""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter
from math import comb, gcd, lcm
from pathlib import Path

from flint import fmpq_mat, fmpz_mat


HERE = Path(__file__).resolve().parent


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


BASE = load("overlap_minors", "check-d2-leading-overlap-minors.py")
MIXED = BASE.MIXED


def full_minor(s: int, v: int):
    B, _chart, labels, rows, exact = MIXED.exact_matrix(s)
    earlier = [i for i, label in enumerate(labels) if label[3] < v]
    current = [i for i, label in enumerate(labels) if label[3] == v]
    result = BASE.overlap_minor(
        BASE.select_columns(exact, earlier),
        BASE.select_columns(exact, current))
    minor = BASE.select_rows(result["images"], result["pivot_rows"])
    return B, [rows[i] for i in result["pivot_rows"]], minor


def primitive_integer_columns(matrix: fmpq_mat):
    result = fmpz_mat(matrix.nrows(), matrix.ncols())
    scales = []
    for j in range(matrix.ncols()):
        denominator = 1
        for i in range(matrix.nrows()):
            denominator = lcm(denominator, int(matrix[i, j].q))
        numerators = [int(matrix[i, j].p) * (denominator // int(matrix[i, j].q))
                      for i in range(matrix.nrows())]
        divisor = 0
        for value in numerators:
            divisor = gcd(divisor, abs(value))
        divisor = max(divisor, 1)
        for i, value in enumerate(numerators):
            result[i, j] = value // divisor
        scales.append((denominator, divisor))
    return result, scales


def support_profile(matrix):
    row_supports = []
    for i in range(matrix.nrows()):
        support = [j for j in range(matrix.ncols()) if matrix[i, j]]
        row_supports.append((support[0], support[-1], len(support),
                             support[-1] - support[0] + 1 - len(support)))
    column_supports = []
    for j in range(matrix.ncols()):
        support = [i for i in range(matrix.nrows()) if matrix[i, j]]
        column_supports.append((support[0], support[-1], len(support),
                                support[-1] - support[0] + 1 - len(support)))
    return row_supports, column_supports


def no_pivot_gaussian_pivots(matrix: fmpq_mat):
    work = fmpq_mat(matrix)
    pivots = []
    for k in range(work.nrows()):
        pivot = work[k, k]
        if not pivot:
            return pivots, k
        pivots.append(pivot)
        for i in range(k + 1, work.nrows()):
            multiplier = work[i, k] / pivot
            if multiplier:
                for j in range(k + 1, work.ncols()):
                    work[i, j] -= multiplier * work[k, j]
    return pivots, None


def singleton_peel(matrix: fmpq_mat):
    rows = list(range(matrix.nrows()))
    columns = list(range(matrix.ncols()))
    factor = matrix[0, 0] * 0 + 1
    peeled = []
    while rows:
        choice = None
        for local_i, old_i in enumerate(rows):
            support = [local_j for local_j, old_j in enumerate(columns)
                       if matrix[old_i, old_j]]
            if len(support) == 1:
                choice = (local_i, support[0], "row")
                break
        if choice is None:
            for local_j, old_j in enumerate(columns):
                support = [local_i for local_i, old_i in enumerate(rows)
                           if matrix[old_i, old_j]]
                if len(support) == 1:
                    choice = (support[0], local_j, "column")
                    break
        if choice is None:
            break
        local_i, local_j, kind = choice
        value = matrix[rows[local_i], columns[local_j]]
        factor *= (-1) ** (local_i + local_j) * value
        peeled.append((rows[local_i], columns[local_j], str(value), kind))
        rows.pop(local_i)
        columns.pop(local_j)
    core = fmpq_mat(len(rows), len(columns))
    for i, old_i in enumerate(rows):
        for j, old_j in enumerate(columns):
            core[i, j] = matrix[old_i, old_j]
    assert factor * core.det() == matrix.det()
    return core, factor, peeled, rows, columns


def audit(s: int, v: int):
    B, row_labels, rational = full_minor(s, v)
    integer, scales = primitive_integer_columns(rational)
    row_supports, column_supports = support_profile(integer)
    pivots, failure = no_pivot_gaussian_pivots(rational)
    core, peel_factor, peeled, core_rows, core_columns = singleton_peel(rational)
    q = s - v
    groups = s * (s + 1) // 2 - comb(q, 2)
    height = 2 * q + 1
    block_sizes = [4 * min(k, height) for k in range(1, groups + 1)]
    cumulative = []
    total = 0
    for block_size in block_sizes:
        total += block_size
        prefix = fmpq_mat(total, rational.ncols())
        suffix = fmpq_mat(total, rational.ncols())
        for i in range(total):
            for j in range(rational.ncols()):
                prefix[i, j] = rational[i, j]
                suffix[i, j] = rational[rational.nrows() - total + i, j]
        cumulative.append((total, prefix.rank(), suffix.rank()))
    print({
        "s": s,
        "v": v,
        "size": rational.nrows(),
        "det": str(rational.det()),
        "integer_det": str(integer.det()),
        "density": sum(1 for i in range(integer.nrows())
                       for j in range(integer.ncols()) if integer[i, j])
                   / (integer.nrows() * integer.ncols()),
        "ferrers_radial_block_sizes": block_sizes,
        "cumulative_prefix_suffix_ranks": cumulative,
        "column_denominator_lcm_counts": dict(sorted(Counter(x for x, _ in scales).items())),
        "column_content_counts": dict(sorted(Counter(x for _, x in scales).items())),
        "row_support_profiles": dict(sorted(Counter(row_supports).items())),
        "column_support_profiles": dict(sorted(Counter(column_supports).items())),
        "zero_free_rows": sum(1 for lo, hi, count, gaps in row_supports
                              if lo == 0 and hi == integer.ncols() - 1 and gaps == 0),
        "zero_free_columns": sum(1 for lo, hi, count, gaps in column_supports
                                 if lo == 0 and hi == integer.nrows() - 1 and gaps == 0),
        "no_pivot_elimination_failure": failure,
        "first_no_pivot_pivots": [str(x) for x in pivots[:12]],
        "singleton_peeled": len(peeled),
        "singleton_peel_factor": str(peel_factor),
        "singleton_core_size": core.nrows(),
        "singleton_core_det": str(core.det()),
        "singleton_core_density": (sum(
            1 for i in range(core.nrows()) for j in range(core.ncols())
            if core[i, j]) / max(1, core.nrows() * core.ncols())),
        "singleton_core_rows": core_rows,
        "singleton_core_columns": core_columns,
        "row_label_first_last": (row_labels[0], row_labels[-1]),
    })


def adjacent_schur(s: int, v: int):
    if s <= 1 or v <= 1:
        return
    _B, _rows, matrix = full_minor(s, v)
    _old_B, _old_rows, old = full_minor(s - 1, v - 1)
    n = old.nrows()
    A = fmpq_mat(n, n)
    Bblock = fmpq_mat(n, matrix.ncols() - n)
    C = fmpq_mat(matrix.nrows() - n, n)
    D = fmpq_mat(matrix.nrows() - n, matrix.ncols() - n)
    for i in range(matrix.nrows()):
        for j in range(matrix.ncols()):
            target = (A if i < n and j < n else
                      Bblock if i < n else C if j < n else D)
            target[i if i < n else i - n, j if j < n else j - n] = matrix[i, j]
    difference = fmpq_mat(n, n)
    for i in range(n):
        for j in range(n):
            difference[i, j] = A[i, j] - old[i, j]
    report = {
        "adjacent": f"({s},{v}) over ({s-1},{v-1})",
        "same_q": s - v,
        "old_size": n,
        "new_size": matrix.nrows() - n,
        "northwest_difference_rank": difference.rank(),
        "northwest_det": str(A.det()),
    }
    if A.det():
        schur = D - C * A.inv() * Bblock
        identity = fmpq_mat(schur.nrows(), schur.ncols())
        for i in range(schur.nrows()):
            identity[i, i] = 1
        report.update({
            "schur_size": schur.nrows(),
            "schur_det": str(schur.det()),
            "schur_density": sum(1 for i in range(schur.nrows())
                                 for j in range(schur.ncols()) if schur[i, j])
                             / max(1, schur.nrows() * schur.ncols()),
            "schur_identity": schur == identity,
        })
    print(report)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*", default=["1:1", "2:1", "2:2"])
    args = parser.parse_args()
    for pair in args.pairs:
        s, v = map(int, pair.split(":"))
        audit(s, v)
        adjacent_schur(s, v)
