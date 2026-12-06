#!/usr/bin/env python3
"""Exact rational right-wall Schur audit for the actual page s=2.

A good prime is used only to select a lower pivot chart.  Every displayed
rank, determinant, Schur entry, and coloop witness is then recomputed over
Q from the defining exponential/Stirling coefficient formulas.
"""

from __future__ import annotations

import importlib.util
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial
from pathlib import Path

from flint import fmpq, fmpq_mat


HERE = Path(__file__).resolve().parent


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


MOD = load("check-residual-kernel-shell-labels.py", "s2_exact_mod")
BOUNDARY = MOD.BOUNDARY
PRIME = 1_000_003
S = 2
D = 2 * S + 1
R = 2 * (S + 1) ** 2
B = S * S + 3 * S + 1


def q(x: Fraction | int):
    if isinstance(x, int):
        return fmpq(x)
    return fmpq(x.numerator, x.denominator)


@lru_cache(None)
def coefficient(kind: tuple[int, int, int], deficit: int,
                t_degree: int) -> Fraction:
    a, r, v = kind
    answer = Fraction(0)
    for alpha in range(r + 1):
        for ell in range(v, t_degree + 1):
            beta = t_degree - r - alpha - ell
            if beta < 0 or deficit != a + r + alpha + beta + 2 * ell:
                continue
            if a == 0 and beta:
                continue
            nb = (1 if beta == 0 else
                  (-1) ** beta * comb(a + beta - 1, beta))
            numerator = (comb(r, alpha) * 2 ** (r - alpha) * nb
                         * factorial(v) * BOUNDARY.stirling2(ell, v))
            answer += Fraction(numerator, factorial(ell))
    return answer


@lru_cache(None)
def source_multiplier(u: int, h: int) -> Fraction:
    if u == 0:
        return Fraction(int(h == 0))
    return Fraction(
        factorial(u) * BOUNDARY.stirling2(u + h, u),
        factorial(u + h),
    )


def labels_and_types():
    honest = tuple((a, r, v) for a in range(D + 1)
                   for r in range(a + 1)
                   for v in range((D - a - r) // 2 + 1))
    types = BOUNDARY.saturated_chart(S, honest)
    source_labels = [(u,) + kind for u in range(B) for kind in types]
    row_labels = ([(qq, d, "lower") for qq in range(B) for d in range(R)]
                  + [(qq, d, "old") for qq in range(B, B + S)
                     for d in range(2, R)]
                  + [(B + S, d, "current") for d in range(2, D + 1)])
    return types, source_labels, row_labels


def exact_page(level: int):
    types, source_labels, row_labels = labels_and_types()
    rows = []
    for qq, d, _layer in row_labels:
        values = [fmpq(0) for _ in source_labels]
        for u in range(max(0, qq - B + 1), min(B - 1, qq) + 1):
            k = qq - u
            for j, kind in enumerate(types):
                value = sum(
                    source_multiplier(u, h) * coefficient(kind, d, k - h)
                    for h in range(min(level, k) + 1)
                )
                values[u * R + j] = q(value)
        rows.append(values)
    return fmpq_mat(rows), row_labels, source_labels


def extract(matrix, rows, columns):
    return fmpq_mat([[matrix[i, j] for j in columns] for i in rows])


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    return [next(j for j in range(matrix.ncols()) if reduced[i, j])
            for i in range(rank)]


def normalized_wall(raw, level: int, lower_count: int):
    wall_rows = list(range(lower_count, raw.nrows()))
    raw_wall = extract(raw, wall_rows, list(range(raw.ncols())))
    Q = fmpq_mat(B, B)
    for u in range(B):
        for h in range(min(level, B - 1 - u) + 1):
            Q[u + h, u] = q(source_multiplier(u, h))
    inverse = Q.inv()
    answer = fmpq_mat(raw_wall.nrows(), raw_wall.ncols())
    for kind in range(R):
        block = fmpq_mat([[raw_wall[i, u * R + kind] for u in range(B)]
                          for i in range(raw_wall.nrows())])
        block = block * inverse
        for i in range(answer.nrows()):
            for u in range(B):
                answer[i, u * R + kind] = block[i, u]
    return answer


def independent_rows_containing(matrix, target: int, count: int):
    chosen = [target]
    rank = 1 if any(matrix[target, j] for j in range(matrix.ncols())) else 0
    assert rank == 1
    for i in range(matrix.nrows()):
        if i == target or len(chosen) == count:
            continue
        candidate = extract(matrix, chosen + [i], list(range(matrix.ncols())))
        new_rank = candidate.rank()
        if new_rank > rank:
            chosen.append(i)
            rank = new_rank
    assert len(chosen) == count
    return chosen


def audit():
    raw0, row_labels, source_labels = exact_page(0)
    lower_count = B * R
    lower_rows = list(range(lower_count))
    all_columns = list(range(raw0.ncols()))
    P = extract(raw0, lower_rows, all_columns)

    # Select the chart modularly, then certify it over Q.
    modular, _, _ = MOD.page_data(S, 0, PRIME)
    modular_lower = MOD.row_slice(modular, 0, lower_count)
    J = MOD.pivot_columns(modular_lower)
    I = MOD.pivot_columns(modular_lower.transpose())
    U = [j for j in all_columns if j not in set(J)]
    A = extract(P, I, J)
    assert A.rank() == len(I) == len(J)
    A_det = A.det()
    assert A_det
    PIU = extract(P, I, U)
    correction = -(A.inv() * PIU)
    Y = fmpq_mat(P.ncols(), len(U))
    for i, source in enumerate(U):
        Y[source, i] = 1
    for i, source in enumerate(J):
        for j in range(len(U)):
            Y[source, j] = correction[i, j]
    assert P * Y == fmpq_mat(P.nrows(), Y.ncols())

    boundary_labels = row_labels[lower_count:]
    reports = []
    for level in (0, 1):
        raw = raw0 if level == 0 else exact_page(level)[0]
        W = normalized_wall(raw, level, lower_count)
        Schur = W * Y
        target_label = (B + level, 2, "old")
        target = boundary_labels.index(target_label)
        rank = Schur.rank()
        without_rows = [i for i in range(Schur.nrows()) if i != target]
        without = extract(Schur, without_rows, list(range(Schur.ncols())))
        rank_without = without.rank()
        assert rank_without == rank - 1

        witness_rows = independent_rows_containing(Schur, target, rank)
        witness_matrix = extract(
            Schur, witness_rows, list(range(Schur.ncols())))
        witness_columns = pivot_columns(witness_matrix)
        witness = extract(Schur, witness_rows, witness_columns)
        witness_det = witness.det()
        assert witness_det

        target_position = witness_rows.index(target)
        cofactor = None
        cofactor_column_position = None
        for column_position in range(rank):
            minor_rows = [i for i in range(rank) if i != target_position]
            minor_columns = [j for j in range(rank)
                             if j != column_position]
            candidate = extract(witness, minor_rows, minor_columns)
            candidate_det = candidate.det()
            if candidate_det:
                sign = -1 if (target_position + column_position) % 2 else 1
                cofactor = sign * candidate_det
                cofactor_column_position = column_position
                break
        assert cofactor is not None and cofactor_column_position is not None
        target_pivot_factor = witness_det / cofactor

        smaller_rows_local = pivot_columns(without.transpose())
        smaller_rows = [without_rows[i] for i in smaller_rows_local]
        smaller_matrix = extract(
            Schur, smaller_rows, list(range(Schur.ncols())))
        smaller_columns = pivot_columns(smaller_matrix)
        smaller = extract(Schur, smaller_rows, smaller_columns)
        smaller_det = smaller.det()
        assert smaller_det

        target_support = [j for j in range(Schur.ncols())
                          if Schur[target, j]]
        reports.append({
            "s": S,
            "level": level,
            "lower_dimensions": [P.nrows(), P.ncols()],
            "lower_rank": len(I),
            "lower_nullity": len(U),
            "A_dimensions": [A.nrows(), A.ncols()],
            "A_det": str(A_det),
            "wall_dimensions": [W.nrows(), W.ncols()],
            "Schur_dimensions": [Schur.nrows(), Schur.ncols()],
            "Schur_rank": rank,
            "target": target_label,
            "rank_without_target": rank_without,
            "target_is_coloop": True,
            "target_row_support_size": len(target_support),
            "target_row_support": [
                {"free_source": source_labels[U[j]],
                 "value": str(Schur[target, j])}
                for j in target_support
            ],
            "nonzero_k_border": {
                "order": rank,
                "row_labels": [boundary_labels[i] for i in witness_rows],
                "free_source_columns": [source_labels[U[j]]
                                        for j in witness_columns],
                "det": str(witness_det),
                "nonzero_signed_target_cofactor": str(cofactor),
                "deleted_free_source_column": source_labels[
                    U[witness_columns[cofactor_column_position]]],
                "exact_target_pivot_factor": str(target_pivot_factor),
            },
            "nonzero_k_minus_1_border": {
                "order": rank_without,
                "det": str(smaller_det),
            },
            "all_k_borders_without_target_zero": True,
        })
    return reports


if __name__ == "__main__":
    for report in audit():
        print(report, flush=True)
    print("PASS over Q: actual s=2 right-wall target satisfies all coloop conditions")
