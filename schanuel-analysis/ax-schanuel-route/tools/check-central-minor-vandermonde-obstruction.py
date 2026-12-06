#!/usr/bin/env python3
"""Audit natural confluent-Vandermonde minors of the last central matrix.

This is deliberately a structural checker, not a generic rank checker.  It
passes from the Stirling columns (a,b) to the exponential-node columns
(u,v), computes the lexicographic pivot minor, and tests whether its omitted
columns form the lower/upper sets needed by a standard confluent
Vandermonde determinant.
"""

from __future__ import annotations

import argparse
import importlib.util
from collections import Counter
from math import comb, factorial
from pathlib import Path

from flint import fmpz_mat, nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ANALYZER = load("analyze-logproduct-stirling-hilbert.py", "central_minor_matrix")


def terminal_order(L: int) -> int:
    return (8 * L * L + 11 * L + 4) // 4


def central_bounds(L: int, q: int):
    c = (3 * (q // (2 * L + 1)) + 1) // 2
    return -L - q + c, L + q - c


def central_matrix(L: int, prime: int):
    Q = terminal_order(L)
    basis, labels, sparse_rows = ANALYZER.labeled_rows(L, Q, prime)
    selected = []
    for label, row in zip(labels, sparse_rows):
        left, right = central_bounds(L, label[0])
        if left <= label[1] <= right:
            selected.append((label, row))
    matrix = nmod_mat(len(selected), len(basis), prime)
    for row_index, (_label, row) in enumerate(selected):
        for column, value in row.items():
            matrix[row_index, column] = value
    return basis, [label for label, _row in selected], matrix


def node_transform(L: int, prime: int):
    """Block diagonal map E_(u,v)=sum binom(u,a)binom(v,b) O_(a,b)."""
    B = 2 * L + 1
    block = nmod_mat(B * B, B * B, prime)
    for u in range(B):
        for v in range(B):
            target = u * B + v
            for a in range(u + 1):
                for b in range(v + 1):
                    source = a * B + b
                    block[source, target] = comb(u, a) * comb(v, b) % prime
    transform = nmod_mat((L + 1) ** 2 * B * B, (L + 1) ** 2 * B * B, prime)
    for amplitude in range((L + 1) ** 2):
        offset = amplitude * B * B
        for row in range(B * B):
            for column in range(B * B):
                value = block[row, column]
                if value:
                    transform[offset + row, offset + column] = value
    assert transform.rank() == transform.nrows()
    return transform


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    pivots = []
    previous = -1
    for row in range(rank):
        pivot = next(column for column in range(previous + 1, matrix.ncols())
                     if reduced[row, column])
        pivots.append(pivot)
        previous = pivot
    return pivots, rank


def order_ideal_failures(columns, selected):
    """Test product lower-set closure in (i,j,u,v)."""
    selected_set = set(selected)
    failures = []
    for value in selected:
        for axis in range(4):
            if value[axis] == 0:
                continue
            predecessor = list(value)
            predecessor[axis] -= 1
            predecessor = tuple(predecessor)
            if predecessor in columns and predecessor not in selected_set:
                failures.append((value, axis, predecessor))
    return failures


def leading_lambda_matrix(labels, columns, prime: int):
    """Top coefficient after replacing (1+x) by (1+lambda*x).

    Even rows use k=i+j.  Odd rows necessarily use k=i+j-1.  Factoring
    lambda^(i+j) from each column and lambda^-1 from each odd row leaves
    this bivariate confluent evaluation matrix.
    """
    matrix = nmod_mat(len(labels), len(columns), prime)
    for row_index, (q, n) in enumerate(labels):
        odd = (q + n) & 1
        q_factorial = factorial(q) % prime
        for column_index, (i, j, u, v) in enumerate(columns):
            if odd:
                if i + j == 0:
                    continue
                p = (q + n + 1) // 2 - i
                s = (q - n + 1) // 2 - j
                amplitude = i + j
            else:
                p = (q + n) // 2 - i
                s = (q - n) // 2 - j
                amplitude = 1
            if p < 0 or s < 0:
                continue
            value = q_factorial * amplitude
            value %= prime
            value *= pow(factorial(p), -1, prime)
            value %= prime
            value *= pow(factorial(s), -1, prime)
            value %= prime
            value *= pow(u, p, prime) * pow(v, s, prime)
            matrix[row_index, column_index] = value % prime
    return matrix


def lambda_gap_matrix(labels, columns, gap: int, prime: int):
    """Coefficient gap `2*gap` below the row-parity-adjusted top power."""
    matrix = nmod_mat(len(labels), len(columns), prime)
    for row_index, (q, n) in enumerate(labels):
        odd = (q + n) & 1
        q_factorial = factorial(q) % prime
        for column_index, (i, j, u, v) in enumerate(columns):
            top_k = i + j - odd
            k = top_k - 2 * gap
            if k < 0:
                continue
            p_numerator = q - k + n - i + j
            s_numerator = q - k - n + i - j
            if p_numerator & 1 or s_numerator & 1:
                continue
            p, s = p_numerator // 2, s_numerator // 2
            if p < 0 or s < 0:
                continue
            value = q_factorial * comb(i + j, k)
            value %= prime
            value *= pow(factorial(p), -1, prime)
            value %= prime
            value *= pow(factorial(s), -1, prime)
            value %= prime
            value *= pow(u, p, prime) * pow(v, s, prime)
            matrix[row_index, column_index] = value % prime
    return matrix


def exact_leading_lambda_rank(labels, columns):
    matrix = fmpz_mat(len(labels), len(columns))
    for row_index, (q, n) in enumerate(labels):
        odd = (q + n) & 1
        for column_index, (i, j, u, v) in enumerate(columns):
            if odd:
                if i + j == 0:
                    continue
                p = (q + n + 1) // 2 - i
                s = (q - n + 1) // 2 - j
                amplitude = i + j
            else:
                p = (q + n) // 2 - i
                s = (q - n) // 2 - j
                amplitude = 1
            if p < 0 or s < 0:
                continue
            matrix[row_index, column_index] = (
                factorial(q) * amplitude * (u ** p) * (v ** s)
                // (factorial(p) * factorial(s))
            )
    return matrix.rank()


def audit(L: int, prime: int = 1_000_003):
    basis, labels, stirling = central_matrix(L, prime)
    node = stirling * node_transform(L, prime)
    pivots, rank = pivot_columns(node)
    node_basis = [(i, j, u, v) for i in range(L + 1) for j in range(L + 1)
                  for u in range(2 * L + 1) for v in range(2 * L + 1)]
    assert len(node_basis) == len(basis)
    chosen = [node_basis[index] for index in pivots]
    chosen_set = set(chosen)
    omitted = [column for column in node_basis if column not in chosen_set]
    failures = order_ideal_failures(set(node_basis), chosen)
    leading = leading_lambda_matrix(labels, chosen, prime)
    leading_rank = leading.rank()
    leading_defect = len(labels) - leading_rank
    correction_rank = None
    if leading_defect and L <= 3:
        right_kernel, right_nullity = leading.nullspace()
        left_kernel, left_nullity = leading.transpose().nullspace()
        assert right_nullity == left_nullity == leading_defect
        first_gap = lambda_gap_matrix(labels, chosen, 1, prime)
        correction = left_kernel.transpose() * first_gap * right_kernel
        correction_rank = correction.rank()
    exact_leading_rank = exact_leading_lambda_rank(labels, chosen) if L <= 2 else None
    if exact_leading_rank is not None:
        assert exact_leading_rank == leading_rank

    omitted_by_amplitude = Counter((i, j) for i, j, _u, _v in omitted)
    omitted_by_node = Counter((u, v) for _i, _j, u, v in omitted)
    return {
        "L": L,
        "Q": terminal_order(L),
        "shape": (node.nrows(), node.ncols()),
        "rank": rank,
        "corank": node.ncols() - rank,
        "omitted": omitted,
        "omitted_by_amplitude": dict(sorted(omitted_by_amplitude.items())),
        "omitted_by_node": dict(sorted(omitted_by_node.items())),
        "lower_set_failure_count": len(failures),
        "first_lower_set_failure": failures[0] if failures else None,
        "leading_lambda_rank": leading_rank,
        "leading_lambda_defect": leading_defect,
        "exact_leading_lambda_rank": exact_leading_rank,
        "first_gap_correction_rank": correction_rank,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for degree in args.degrees:
        print(audit(degree, args.prime), flush=True)
