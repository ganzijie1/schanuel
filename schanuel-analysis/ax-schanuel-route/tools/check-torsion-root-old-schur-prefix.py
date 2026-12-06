#!/usr/bin/env python3
"""Audit torsion-root wall columns in the actual relative Schur chart.

This is exact linear algebra over the displayed finite prime field.  It is
diagnostic evidence for finitely many pages, not a characteristic-zero or
all-page proof.

Directions and dimensions at the level ``m -> m+1`` are kept explicit:

* ``e_j`` is a wall-label coordinate column in ``W = F^Nwall``;
* ``Delta`` is the normalized boundary jump, ``Nwall x Nsource``;
* ``e_j^T Delta`` is the actual source-coordinate row, length ``Nsource``;
* ``Q`` has rows representing ``K_m/K_(m+1)``, shape ``c x Nwall``;
* ``S = Q Delta`` is the actual relative Schur matrix, ``c x Nsource``;
* ``Q e_j`` is the old-Schur wall column, length ``c``.

The rows are finally changed by the actual Pi pivot minor of ``S``.  In
that chart the support of ``Q e_j`` records the smallest completed Pi
prefix containing the wall column.
"""

from __future__ import annotations

import argparse
import importlib.util
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ACTUAL = load("check-actual-triangular-jet-modp.py", "torsion_actual")
SHELL = ACTUAL.SHELL


def signed(value, prime: int) -> int:
    value = int(value)
    return value if value <= prime // 2 else value - prime


def column(matrix, j: int, prime: int):
    return nmod_mat([[matrix[i, j]] for i in range(matrix.nrows())], prime)


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    return [next(j for j in range(matrix.ncols()) if reduced[i, j])
            for i in range(rank)]


def source_row_report(row, labels, prime: int):
    support = [j for j in range(row.ncols()) if row[0, j]]
    return {
        "nonzero_count": len(support),
        "first": labels[support[0]] if support else None,
        "last": labels[support[-1]] if support else None,
        "first_coefficient": signed(row[0, support[0]], prime)
        if support else None,
    }


def audit_level(s: int, level: int, prime: int):
    assert 0 <= level < s
    raw = []
    row_labels = source_labels = None
    for m in (level, level + 1):
        matrix, row_labels, source_labels = SHELL.page_data(s, m, prime)
        raw.append(matrix)
    assert row_labels is not None and source_labels is not None

    B = s * s + 3 * s + 1
    R = 2 * (s + 1) ** 2
    lower_count = B * R
    boundary_labels = row_labels[lower_count:]
    kernels = [SHELL.residual_boundary_kernel(matrix, lower_count, prime)
               for matrix in raw]
    Q = SHELL.quotient_basis(kernels[0], kernels[1], prime)
    boundary = [ACTUAL.normalized_boundary(
        raw[i], s, level + i, lower_count, prime) for i in range(2)]
    Delta = boundary[1] - boundary[0]
    S = Q * Delta
    c = Q.nrows()
    assert S.rank() == c

    pivots = pivot_columns(S)
    pivot_labels = [source_labels[j] for j in pivots]
    predicted = ACTUAL.predicted_source_pivots(s - level, s)
    if s == 1 and level == 0:
        predicted = pivot_labels  # the known one-dimensional base exception
    assert pivot_labels == predicted, (s, level, pivot_labels, predicted)
    pivot_minor = nmod_mat(c, c, prime)
    for i in range(c):
        for j, source_column in enumerate(pivots):
            pivot_minor[i, j] = S[i, source_column]
    assert pivot_minor.rank() == c
    normalize = pivot_minor.inv()

    rows = []
    base_last = None
    first_prefix_growth = None
    first_nonproportional = None
    previous_vector = None
    q = B + level
    possible_coefficient = SHELL.BOUNDARY.source_stirling_multiplier(
        B - 1, level + 1, prime)
    assert possible_coefficient
    for d in range(2, R):
        wall_index = boundary_labels.index((q, d, "old"))
        wall_column = normalize * column(Q, wall_index, prime)
        vector = [int(wall_column[i, 0]) for i in range(c)]
        support = [i for i, value in enumerate(vector) if value]
        last = support[-1] + 1 if support else 0
        if base_last is None:
            base_last = last
        elif first_prefix_growth is None and last > base_last:
            first_prefix_growth = d

        proportional_to_previous = None
        ratio = None
        if previous_vector is not None:
            overlap = next((i for i in range(c)
                            if previous_vector[i] and vector[i]), None)
            if overlap is None:
                proportional_to_previous = not any(previous_vector) and not any(vector)
            else:
                ratio = vector[overlap] * pow(previous_vector[overlap], -1, prime) % prime
                proportional_to_previous = all(
                    (vector[i] - ratio * previous_vector[i]) % prime == 0
                    for i in range(c))
            if (first_nonproportional is None and
                    proportional_to_previous is False):
                first_nonproportional = d

        source_row = nmod_mat([[Delta[wall_index, j]
                                for j in range(Delta.ncols())]], prime)
        rows.append({
            "d": d,
            # Before evaluation/old reduction, the torsion-root formula is
            # the nonzero scalar below times the wall-label basis vector.
            # This must not be confused with either source_row or Q e_j.
            "possible_wall_image": {
                "label": (q, d),
                "coefficient": signed(possible_coefficient, prime),
            },
            "source_row": source_row_report(source_row, source_labels, prime),
            "schur_zero": not support,
            "pi_support_positions": [i + 1 for i in support],
            "pi_support_labels": [pivot_labels[i] for i in support],
            "pi_coefficients": [signed(vector[i], prime) for i in support],
            "smallest_containing_prefix": last,
            "proportional_to_previous": proportional_to_previous,
            "previous_ratio": signed(ratio, prime) if ratio is not None else None,
        })
        previous_vector = vector

    return {
        "s": s,
        "level": level,
        "distance": s - level,
        "prime": prime,
        "dimensions": {
            "Nwall": len(boundary_labels),
            "Nsource": len(source_labels),
            "shell_c": c,
            "Q": [Q.nrows(), Q.ncols()],
            "Delta": [Delta.nrows(), Delta.ncols()],
            "S_equals_Q_Delta": [S.nrows(), S.ncols()],
        },
        "pi_pivots": pivot_labels,
        "warning": ("possible wall image != actual source row != "
                    "old-Schur shell column"),
        "low_deficit_commutator_scope": (
            "d < B-(level+1) kills the window commutator only; it does "
            "not imply Q*e_(B+level,d)=0"),
        "d2_prefix": base_last,
        "first_prefix_growth_beyond_d2": first_prefix_growth,
        "first_failure_of_consecutive_proportionality": first_nonproportional,
        "wall_rows": rows,
    }


def compact(report):
    """A compact lossless prefix summary; full rows are optional JSON output."""
    segments = []
    start = None
    key = None
    for row in report["wall_rows"]:
        row_key = (row["schur_zero"], row["smallest_containing_prefix"],
                   tuple(row["pi_support_positions"]))
        if row_key != key:
            if key is not None:
                segments.append((start, previous_d, key))
            start, key = row["d"], row_key
        previous_d = row["d"]
    if key is not None:
        segments.append((start, previous_d, key))
    return {
        key: value for key, value in report.items() if key != "wall_rows"
    } | {
        "prefix_segments_(d_start,d_end,(zero,last,support))": segments,
        "d2_row": report["wall_rows"][0],
        "first_growth_row": next((row for row in report["wall_rows"]
                                  if row["d"] == report[
                                      "first_prefix_growth_beyond_d2"]), None),
        "first_nonproportional_row": next((row for row in report["wall_rows"]
                                            if row["d"] == report[
                                                "first_failure_of_consecutive_proportionality"]), None),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int,
                        default=[1, 2, 3, 4, 5, 6])
    parser.add_argument("--primes", nargs="+", type=int,
                        default=[1_000_003])
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    for prime in args.primes:
        for s in args.pages:
            for level in range(s):
                report = audit_level(s, level, prime)
                print(report if args.full else compact(report), flush=True)
    print("PASS: exact finite-field torsion-root Schur-prefix audit completed")
    print("WARNING: modular finite-page output is diagnostic, not an all-page proof")
