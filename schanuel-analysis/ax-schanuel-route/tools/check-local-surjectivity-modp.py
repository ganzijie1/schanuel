#!/usr/bin/env python3
"""Fast modular audit of the local common-image Ferrers recursion."""

from __future__ import annotations

import argparse
import importlib.util
from functools import lru_cache
from math import comb, factorial
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "mixed", HERE / "check-d2-mixed-popov-signatures.py")
assert SPEC is not None and SPEC.loader is not None
MIXED = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MIXED)


def select_rows(matrix, indices, prime):
    out = nmod_mat(len(indices), matrix.ncols(), prime)
    for i, old in enumerate(indices):
        for j in range(matrix.ncols()):
            out[i, j] = matrix[old, j]
    return out


def select_cols(matrix, indices, prime):
    out = nmod_mat(matrix.nrows(), len(indices), prime)
    for i in range(matrix.nrows()):
        for j, old in enumerate(indices):
            out[i, j] = matrix[i, old]
    return out


def hstack(left, right, prime):
    out = nmod_mat(left.nrows(), left.ncols() + right.ncols(), prime)
    for i in range(out.nrows()):
        for j in range(left.ncols()):
            out[i, j] = left[i, j]
        for j in range(right.ncols()):
            out[i, left.ncols() + j] = right[i, j]
    return out


def mod_exact(matrix, prime):
    out = nmod_mat(matrix.nrows(), matrix.ncols(), prime)
    for i in range(matrix.nrows()):
        for j in range(matrix.ncols()):
            x = matrix[i, j]
            out[i, j] = int(x.numer()) * pow(int(x.denom()), -1, prime)
    return out


@lru_cache(maxsize=None)
def stirling2_mod(n, v, prime):
    if v < 0 or v > n:
        return 0
    row = [0] * (v + 1)
    row[0] = 1
    for i in range(1, n + 1):
        new = [0] * (v + 1)
        for j in range(1, min(i, v) + 1):
            new[j] = (row[j - 1] + j * row[j]) % prime
        row = new
    return row[v]


@lru_cache(maxsize=None)
def factorial_mod(n, prime):
    return factorial(n) % prime


@lru_cache(maxsize=None)
def coefficient_mod(kind, d, k, prime):
    """Direct modular form of the active-symbol coefficient formula."""
    if k < 0:
        return 0
    a, r, v = kind
    answer = 0
    for i in range(r + 1):
        first = comb(r, i) * pow(2, r - i, prime)
        for j in range(k + 1):
            if a == 0:
                second = 1 if j == 0 else 0
            else:
                second = ((-1) ** j * comb(a + j - 1, j)) % prime
            ell = k - r - i - j
            if ell < 0 or not second:
                continue
            if v == 0:
                third = 1 if ell == 0 else 0
            elif ell >= v:
                third = (factorial_mod(v, prime)
                         * stirling2_mod(ell, v, prime)
                         * pow(factorial_mod(ell, prime), -1, prime)) % prime
            else:
                third = 0
            if a + r + i + j + 2 * ell == d:
                answer = (answer + first * second * third) % prime
    return answer


def modular_matrix(s, prime):
    """Build the same matrix directly over F_p.

    The previous path first built an fmpq matrix and converted every entry;
    for s=5 this materialization dominated the run time.  This path keeps the
    exact coefficient formula but reduces each cached coefficient immediately.
    """
    B = s * s + 3 * s + 1
    chart = MIXED.active_chart(s)
    labels = [(u,) + c for u in range(B) for c in chart]
    rows = [(q, d) for q in range(B) for d in range(2, len(chart) + 2)]
    matrix = nmod_mat(len(rows), len(labels), prime)
    for i, (q, d) in enumerate(rows):
        for j, (u, a, r, v) in enumerate(labels):
            matrix[i, j] = coefficient_mod((a, r, v), d, q - u, prime)
    return B, chart, labels, rows, matrix


def ferrers_stages(s, v, B):
    q = s - v
    groups = s * (s + 1) // 2 - comb(q, 2)
    height = 2 * q + 1
    return [[(B - 2 * groups + 2 * (k - 1) + epsilon,
              2 * v + deficit)
             for epsilon in (0, 1)
             for deficit in range(2 * min(k, height))]
            for k in range(1, groups + 1)]


def audit(s, v, prime):
    B, _chart, labels, rows, matrix = modular_matrix(s, prime)
    previous_indices = [i for i, label in enumerate(labels) if label[3] < v]
    current_indices = [i for i, label in enumerate(labels) if label[3] == v]
    previous = select_cols(matrix, previous_indices, prime)
    current = select_cols(matrix, current_indices, prime)
    relation = hstack(previous, current * (-1), prime)
    kernel, _nullity = relation.nullspace()
    projection = nmod_mat(len(previous_indices), relation.ncols(), prime)
    for i in range(len(previous_indices)):
        projection[i, i] = 1
    common = previous * projection
    surviving = kernel
    earlier = []
    reports = []
    for stage in ferrers_stages(s, v, B):
        stage_indices = [rows.index(row) for row in stage]
        beta = select_rows(common * surviving, stage_indices, prime)
        rank = beta.rank()
        obstruction = beta.nrows() - rank
        reports.append((len(stage), obstruction, rank))
        if obstruction:
            return reports
        _rref, _rank = beta.rref()
        surviving = surviving * beta.nullspace()[0]
        earlier.extend(stage_indices)
    return reports


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", nargs="*", default=["5:1"])
    parser.add_argument("--prime", type=int, default=1000003)
    args = parser.parse_args()
    for pair in args.pairs:
        s, v = map(int, pair.split(":"))
        reports = audit(s, v, args.prime)
        print({"s": s, "v": v, "prime": args.prime,
               "stages": reports,
               "all_zero_cokernel": all(x[1] == 0 for x in reports)})
