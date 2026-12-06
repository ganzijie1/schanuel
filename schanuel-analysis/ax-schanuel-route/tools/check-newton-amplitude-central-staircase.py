#!/usr/bin/env python3
"""Audit explicit node/amplitude Newton transforms on the central staircase.

No pivot information is used.  Node columns are changed by forward
differences, and for fixed e=i-j the r=min(i,j) amplitude powers are changed
from z^r to (z-1)^r, z=(1+x)^2.  The chosen total-degree lower set is stable
under both triangular changes.
"""

from __future__ import annotations

import argparse
import importlib.util
import itertools
from collections import Counter, defaultdict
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


STAIR = load("check-explicit-total-degree-central-staircase.py", "newton_stair")


def stirling2_table(maximum: int):
    table = [[0] * (maximum + 1) for _ in range(maximum + 1)]
    table[0][0] = 1
    for n in range(1, maximum + 1):
        for k in range(1, n + 1):
            table[n][k] = table[n - 1][k - 1] + k * table[n - 1][k]
    return table


def er_column(column):
    i, j, u, v = column
    return i - j, min(i, j), u, v


def amplitude_coefficients(e: int, r: int):
    # (1+x)^|e| (2+x)^r
    result = [0] * (abs(e) + r + 1)
    for a in range(abs(e) + 1):
        for b in range(r + 1):
            result[a + b] += comb(abs(e), a) * comb(r, b) * 2 ** (r - b)
    return result


def scaled_entry(q, n, column, stirling):
    """q! times the transformed coefficient, hence an integer."""
    e, r, u, v = er_column(column)
    answer = 0
    for h, amplitude in enumerate(amplitude_coefficients(e, r)):
        remaining = q - r - h
        numerator = remaining + n - e
        if remaining < 0 or numerator & 1:
            continue
        p = numerator // 2
        s = remaining - p
        if p < u or s < v:
            continue
        answer += (factorial(q) * amplitude * factorial(u) * stirling[p][u]
                   * factorial(v) * stirling[s][v]
                   // (factorial(p) * factorial(s)))
    return answer


def transformed_matrix(labels, columns, prime=None):
    maximum = max(q for q, _n in labels)
    stirling = stirling2_table(maximum)
    matrix = (fmpz_mat(len(labels), len(columns)) if prime is None
              else nmod_mat(len(labels), len(columns), prime))
    for row, (q, n) in enumerate(labels):
        for col, column in enumerate(columns):
            value = scaled_entry(q, n, column, stirling)
            if value:
                matrix[row, col] = value if prime is None else value % prime
    return matrix


def closure_failures(columns):
    chosen = set(columns)
    failures = []
    for i, j, u, v in columns:
        if u and (i, j, u - 1, v) not in chosen:
            failures.append(((i, j, u, v), "u"))
        if v and (i, j, u, v - 1) not in chosen:
            failures.append(((i, j, u, v), "v"))
        if i and j and (i - 1, j - 1, u, v) not in chosen:
            failures.append(((i, j, u, v), "r"))
    return failures


def flag_profile(labels, columns):
    row_count = Counter(q for q, _n in labels)
    column_count = Counter(min(i, j) + u + v for i, j, u, v in columns)
    maximum = max(max(row_count), max(column_count))
    rows = cols = 0
    profile = []
    for degree in range(maximum + 1):
        rows += row_count[degree]
        cols += column_count[degree]
        profile.append((degree, cols - rows, column_count[degree], row_count[degree]))
    return profile


def leading_collision_profile(columns):
    groups = defaultdict(list)
    for column in columns:
        e, r, u, v = er_column(column)
        groups[(r + u + v, e + u - v)].append(column)
    collisions = Counter(len(group) for group in groups.values())
    return len(groups), max(collisions), dict(sorted(collisions.items()))


def signed_minor_witness(matrix, labels, columns, search_limit=200):
    """Find both signs among natural-order 2-minors, deterministically."""
    positive = negative = None
    row_lim = min(matrix.nrows(), search_limit)
    col_lim = min(matrix.ncols(), search_limit)
    for r1 in range(row_lim):
        for r2 in range(r1 + 1, row_lim):
            for c1 in range(col_lim):
                a, c = int(matrix[r1, c1]), int(matrix[r2, c1])
                if not a and not c:
                    continue
                for c2 in range(c1 + 1, col_lim):
                    determinant = a * int(matrix[r2, c2]) - int(matrix[r1, c2]) * c
                    if determinant > 0 and positive is None:
                        positive = (labels[r1], labels[r2], columns[c1], columns[c2], determinant)
                    if determinant < 0 and negative is None:
                        negative = (labels[r1], labels[r2], columns[c1], columns[c2], determinant)
                    if positive and negative:
                        return positive, negative
    return positive, negative


def universal_tn2_obstruction():
    """The fixed transformed 3x3 block is not permutationally TN2."""
    block = [[0, 1, 2], [0, 1, 0], [2, 2, 2]]
    successful_orders = []
    for row_order in itertools.permutations(range(3)):
        for column_order in itertools.permutations(range(3)):
            good = True
            for a, b in itertools.combinations(range(3), 2):
                for c, d in itertools.combinations(range(3), 2):
                    determinant = (
                        block[row_order[a]][column_order[c]]
                        * block[row_order[b]][column_order[d]]
                        - block[row_order[a]][column_order[d]]
                        * block[row_order[b]][column_order[c]]
                    )
                    if determinant < 0:
                        good = False
            if good:
                successful_orders.append((row_order, column_order))
    assert not successful_orders
    return block, len(successful_orders)


def audit(L: int, prime: int):
    _B, _Q, G, _surplus = STAIR.ledger(L)
    _basis, labels, _unused = STAIR.BASE.central_matrix(L, prime)
    columns = STAIR.staircase(L, G)
    failures = closure_failures(columns)
    assert not failures
    profile = flag_profile(labels, columns)
    # q<r+u+v is a uniform structural zero.  Audit it directly at small L.
    exact = transformed_matrix(labels, columns, None) if L <= 2 else None
    modular = transformed_matrix(labels, columns, prime)
    assert modular.rank() == G
    if exact is not None:
        assert exact.rank() == G
        for row, (q, _n) in enumerate(labels):
            for col, (i, j, u, v) in enumerate(columns):
                if q < min(i, j) + u + v:
                    assert exact[row, col] == 0
    groups, largest, histogram = leading_collision_profile(columns)
    witnesses = signed_minor_witness(exact, labels, columns) if exact is not None else None
    residual_witnesses = None
    if exact is not None:
        residual_rows = [index for index, (q, _n) in enumerate(labels) if q >= 1]
        residual_cols = [index for index, (i, j, u, v) in enumerate(columns)
                         if min(i, j) + u + v >= 1]
        residual = fmpz_mat([[exact[row, col] for col in residual_cols]
                             for row in residual_rows])
        residual_witnesses = signed_minor_witness(
            residual, [labels[row] for row in residual_rows],
            [columns[col] for col in residual_cols])
    return {
        "L": L, "size": G, "rank_mod_p": modular.rank(),
        "rank_exact": exact.rank() if exact is not None else None,
        "flag_min_slack": min(value for _q, value, _c, _r in profile),
        "flag_equalities": [q for q, value, _c, _r in profile if value == 0],
        "leading_distinct_labels": groups,
        "leading_defect_lower_bound": G - groups,
        "largest_leading_collision": largest,
        "collision_histogram": histogram,
        "positive_minor": witnesses[0] if witnesses else None,
        "negative_minor": witnesses[1] if witnesses else None,
        "residual_positive_minor": residual_witnesses[0] if residual_witnesses else None,
        "residual_negative_minor": residual_witnesses[1] if residual_witnesses else None,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    print({"universal_transformed_block": universal_tn2_obstruction()}, flush=True)
    for degree in args.degrees:
        print(audit(degree, args.prime), flush=True)
    print("PASS: explicit Newton/amplitude transform audited (finite ranks only)")
