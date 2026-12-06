#!/usr/bin/env python3
"""Audit the deficit-two Hermite--log chain in the actual page matrices.

For every source abscissa u put

    h_H(u) = sum_{v=1}^s (-1)^(v+1) (u,0,0,v)/v.

Since E=exp(t w^2)-1, this is the retained Taylor polynomial of
log(1+E)=t w^2.  The script checks the transport identity in the actual
matrices and records the u-direction matrix after source normalization.
Only the terminal source node is asserted to have no higher-deficit actual
boundary output.  Earlier nodes do have truncated-log backflow, so the
full u-direction matrix must not be described as killing every d>2 row.
All arithmetic is exact over the displayed prime field.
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


ACTUAL = load("check-actual-triangular-jet-modp.py", "d2_log_actual")
SHELL = ACTUAL.SHELL


def signed(x, prime: int) -> int:
    x = int(x)
    return x if x <= prime // 2 else x - prime


def source_q(s: int, level: int, prime: int):
    B = s * s + 3 * s + 1
    q = nmod_mat(B, B, prime)
    for u in range(B):
        for h in range(min(level, B - 1 - u) + 1):
            q[u + h, u] = SHELL.BOUNDARY.source_stirling_multiplier(
                u, h, prime)
    return q


def hermite_log_matrix(s: int, source_labels, prime: int):
    B = s * s + 3 * s + 1
    H = nmod_mat(len(source_labels), B, prime)
    positions = {label: i for i, label in enumerate(source_labels)}
    for u in range(B):
        for v in range(1, s + 1):
            label = (u, 0, 0, v)
            assert label in positions
            coefficient = pow(v, -1, prime)
            if v % 2 == 0:
                coefficient = -coefficient
            H[positions[label], u] = coefficient
    return H


def lift_q_by_kind(q, source_labels, prime: int):
    """The source Q action, with one identical u-block for every jet kind."""
    answer = nmod_mat(len(source_labels), len(source_labels), prime)
    positions = {label: i for i, label in enumerate(source_labels)}
    for j, (u, a, r, v) in enumerate(source_labels):
        for up in range(q.nrows()):
            if q[up, u]:
                i = positions[(up, a, r, v)]
                answer[i, j] = q[up, u]
    return answer


def support_rows(matrix, row_labels):
    return [row_labels[i] for i in range(matrix.nrows())
            if any(matrix[i, j] for j in range(matrix.ncols()))]


def column_report(matrix, column: int, row_labels, prime: int):
    return [(row_labels[i], signed(matrix[i, column], prime))
            for i in range(matrix.nrows()) if matrix[i, column]]


def audit(s: int, level: int, prime: int):
    B = s * s + 3 * s + 1
    R = 2 * (s + 1) ** 2
    lower_count = B * R
    raw, row_labels, source_labels = SHELL.page_data(s, level, prime)
    boundary_labels = row_labels[lower_count:]
    raw_boundary = SHELL.row_slice(raw, lower_count, raw.nrows())
    normalized = ACTUAL.normalized_boundary(raw, s, level,
                                             lower_count, prime)
    H = hermite_log_matrix(s, source_labels, prime)
    q = source_q(s, level, prime)
    Q = lift_q_by_kind(q, source_labels, prime)

    # Direct normalized coordinates expose the Q_m^{-1} u-chain.
    direct = normalized * H
    # Q_m H represents the same raw Hermite--log vector; normalization
    # cancels Q_m and must reproduce raw A_m H exactly.
    transported = normalized * (Q * H)
    raw_log = raw_boundary * H
    assert transported == raw_log

    direct_support = support_rows(direct, boundary_labels)
    raw_support = support_rows(raw_log, boundary_labels)
    direct_high = [label for label in direct_support if label[1] > 2]
    raw_high = [label for label in raw_support if label[1] > 2]

    target_label = (B + level, 2, "old")
    target = boundary_labels.index(target_label)
    terminal_report = column_report(direct, B - 1, boundary_labels, prime)
    assert terminal_report
    assert all(label[1] == 2 for label, _coefficient in terminal_report)
    # A genuine u-only single-point probe exists iff e_target is in the
    # column space and the other rows can simultaneously be annihilated.
    augmented = nmod_mat(direct.nrows(), direct.ncols() + 1, prime)
    for i in range(direct.nrows()):
        for j in range(direct.ncols()):
            augmented[i, j] = direct[i, j]
        augmented[i, direct.ncols()] = 1 if i == target else 0
    solvable = augmented.rank() == direct.rank()
    solution = None
    if solvable:
        # RREF of [direct | e] gives one solution after solving the much
        # smaller normal equation by selecting pivot rows of direct.
        independent_rows = []
        _rref_t, rank = direct.transpose().rref()
        for i in range(rank):
            independent_rows.append(next(
                j for j in range(direct.nrows()) if _rref_t[i, j]))
        A = nmod_mat(rank, direct.ncols(), prime)
        b = nmod_mat(rank, 1, prime)
        for i, row in enumerate(independent_rows):
            for j in range(direct.ncols()):
                A[i, j] = direct[row, j]
            b[i, 0] = 1 if row == target else 0
        reduced, _ = A.rref()
        pivots = [next(j for j in range(A.ncols()) if reduced[i, j])
                  for i in range(rank)]
        minor = nmod_mat(rank, rank, prime)
        for i in range(rank):
            for j, col in enumerate(pivots):
                minor[i, j] = A[i, col]
        coeff = minor.inv() * b
        x = nmod_mat(B, 1, prime)
        for j, col in enumerate(pivots):
            x[col, 0] = coeff[j, 0]
        assert direct * x == nmod_mat(
            [[1 if i == target else 0] for i in range(direct.nrows())], prime)
        solution = [(u, signed(x[u, 0], prime))
                    for u in range(B) if x[u, 0]]

    return {
        "s": s,
        "level": level,
        "prime": prime,
        "target": target_label,
        "direct_d2_rank": direct.rank(),
        "direct_support_rows": direct_support,
        "raw_support_rows": raw_support,
        "direct_d_gt_2_rows": direct_high,
        "raw_d_gt_2_rows": raw_high,
        "all_d_gt_2_killed": not direct_high,
        "normalized_QH_equals_raw_H": True,
        "terminal_direct_column": terminal_report,
        "terminal_raw_column": column_report(
            raw_log, B - 1, boundary_labels, prime),
        "u_only_single_point_solvable": solvable,
        "u_only_coefficients": solution,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3, 4])
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for s in args.pages:
        for level in range(s):
            print(audit(s, level, args.prime), flush=True)
    print("PASS: terminal Hermite--log tail and source transport audited")
    print("WARNING: earlier log nodes have high-deficit backflow")
