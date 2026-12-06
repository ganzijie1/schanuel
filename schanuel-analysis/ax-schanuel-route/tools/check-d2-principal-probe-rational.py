#!/usr/bin/env python3
"""Exact-Q deficit-two coloop certificates in the Note 1094 inverse system.

The lower Toeplitz matrix P is built over Q in the saturated chart.  Its
RREF kernel is an exact basis of the same space as the principal parts
pi_B(t^(B+k)G^(-1)e_i).  For each fixed level m we evaluate the normalized
wall matrix V_m=C_m X, isolate r_m=(B+m,2), and construct one square minor
whose final Schur complement is nonzero exactly when r_m is a coloop.
"""

from __future__ import annotations

import argparse
import importlib.util
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial
from pathlib import Path

from flint import fmpq, fmpq_mat


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "d2_q_boundary", HERE / "check-general-stable-boundary-symbol.py")
assert SPEC is not None and SPEC.loader is not None
BOUNDARY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BOUNDARY)


def Q(value=0):
    value = Fraction(value)
    return fmpq(value.numerator, value.denominator)


@lru_cache(None)
def coefficient(kind, deficit: int, degree: int) -> Fraction:
    a, r, v = kind
    answer = Fraction(0)
    for alpha in range(r+1):
        for ell in range(v, degree+1):
            beta = degree-r-alpha-ell
            if beta < 0 or deficit != a+r+alpha+beta+2*ell:
                continue
            if a == 0 and beta:
                continue
            nb = (1 if beta == 0 else
                  (-1)**beta * comb(a+beta-1, beta))
            answer += Fraction(
                comb(r, alpha)*2**(r-alpha)*nb
                * factorial(v)*BOUNDARY.stirling2(ell, v), factorial(ell))
    return answer


@lru_cache(None)
def b(u: int, h: int) -> Fraction:
    if h < 0:
        return Fraction(0)
    if u == 0:
        return Fraction(h == 0)
    return Fraction(factorial(u)*BOUNDARY.stirling2(u+h, u),
                    factorial(u+h))


def chart(s: int):
    D = 2*s+1
    honest = tuple((a, r, v) for a in range(D+1) for r in range(a+1)
                   for v in range((D-a-r)//2+1))
    return BOUNDARY.saturated_chart(s, honest)


def lower_matrix(s: int, types) -> fmpq_mat:
    B = s*s+3*s+1
    R = 2*(s+1)**2
    P = fmpq_mat(B*R, B*R)
    for q in range(B):
        for d in range(R):
            row = q*R+d
            for u in range(q+1):
                k = q-u
                for j, kind in enumerate(types):
                    value = coefficient(kind, d, k)
                    if value:
                        P[row, u*R+j] = Q(value)
    return P


def nullspace_from_rref(matrix: fmpq_mat):
    reduced, rank = matrix.rref()
    pivots = []
    for i in range(rank):
        pivots.append(next(j for j in range(matrix.ncols())
                           if reduced[i, j]))
    pivot_set = set(pivots)
    free = [j for j in range(matrix.ncols()) if j not in pivot_set]
    X = fmpq_mat(matrix.ncols(), len(free))
    for col, j in enumerate(free):
        X[j, col] = 1
        for row, pivot in enumerate(pivots):
            X[pivot, col] = -reduced[row, j]
    assert matrix*X == fmpq_mat(matrix.nrows(), len(free))
    return X, free


def q_matrix(B: int, level: int):
    matrix = fmpq_mat(B, B)
    for u in range(B):
        matrix[u, u] = 1
        for h in range(1, min(level, B-1-u)+1):
            matrix[u+h, u] = Q(b(u, h))
    return matrix


def wall_labels(s: int):
    B = s*s+3*s+1
    R = 2*(s+1)**2
    D = 2*s+1
    return ([(q, d, "old") for q in range(B, B+s)
             for d in range(2, R)]
            + [(B+s, d, "current") for d in range(2, D+1)])


def raw_wall(s: int, level: int, types, labels):
    B = s*s+3*s+1
    R = len(types)
    A = fmpq_mat(len(labels), B*R)
    for row, (q, d, _layer) in enumerate(labels):
        for u in range(max(0, q-B+1), B):
            k = q-u
            for j, kind in enumerate(types):
                value = sum(b(u, h)*coefficient(kind, d, k-h)
                            for h in range(min(level, k)+1))
                if value:
                    A[row, u*R+j] = Q(value)
    return A


def normalize_wall(A: fmpq_mat, s: int, level: int):
    B = s*s+3*s+1
    R = 2*(s+1)**2
    inverse = q_matrix(B, level).inv()
    C = fmpq_mat(A.nrows(), A.ncols())
    for kind in range(R):
        block = fmpq_mat(A.nrows(), B)
        for i in range(A.nrows()):
            for u in range(B):
                block[i, u] = A[i, u*R+kind]
        block = block*inverse
        for i in range(A.nrows()):
            for u in range(B):
                C[i, u*R+kind] = block[i, u]
    return C


def rows(matrix, indices):
    return fmpq_mat([[matrix[i, j] for j in range(matrix.ncols())]
                     for i in indices])


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    return [next(j for j in range(matrix.ncols()) if reduced[i, j])
            for i in range(rank)]


def audit_page(s: int):
    B = s*s+3*s+1
    types = chart(s)
    source_labels = [(u,)+kind for u in range(B) for kind in types]
    P = lower_matrix(s, types)
    X, free = nullspace_from_rref(P)
    F = s*(s+1)*(3*s*s+8*s+7)//3
    assert X.ncols() == F
    labels = wall_labels(s)
    reports = []
    for level in range(s):
        C = normalize_wall(raw_wall(s, level, types, labels), s, level)
        V = C*X
        target = labels.index((B+level, 2, "old"))
        other = [i for i in range(V.nrows()) if i != target]
        W = rows(V, other)
        old_rank = W.rank()
        new_rank = V.rank()
        assert new_rank == old_rank+1

        independent_other = pivot_columns(W.transpose())
        chosen_rows = [other[i] for i in independent_other] + [target]
        row_basis = rows(V, chosen_rows)
        old_basis = fmpq_mat([
            [row_basis[i, j] for j in range(row_basis.ncols())]
            for i in range(row_basis.nrows()-1)])
        old_columns = pivot_columns(old_basis)
        A = fmpq_mat([[old_basis[i, j] for j in old_columns]
                      for i in range(old_basis.nrows())])
        assert A.det()
        Ainv = A.inv()
        extra = None
        schur = None
        for candidate in range(row_basis.ncols()):
            if candidate in old_columns:
                continue
            bcol = fmpq_mat([[old_basis[i, candidate]]
                             for i in range(old_basis.nrows())])
            vA = fmpq_mat([[row_basis[row_basis.nrows()-1, j]
                              for j in old_columns]])
            value = (row_basis[row_basis.nrows()-1, candidate]
                     - (vA*Ainv*bcol)[0, 0])
            if value:
                extra = candidate
                schur = value
                break
        assert extra is not None and schur is not None
        chosen_columns = old_columns + [extra]
        minor = fmpq_mat([[row_basis[i, j] for j in chosen_columns]
                          for i in range(row_basis.nrows())])
        determinant = minor.det()
        previous_det = A.det() if A.nrows() else fmpq(1)
        assert determinant == previous_det*schur
        assert schur
        inverse = minor.inv()
        y = fmpq_mat(X.ncols(), 1)
        for j, column in enumerate(chosen_columns):
            y[column, 0] = inverse[j, minor.nrows()-1]
        delta = V*y
        assert all(delta[i, 0] == (1 if i == target else 0)
                   for i in range(V.nrows()))
        source_probe = X*y
        reports.append({
            "s": s,
            "level": level,
            "target": labels[target],
            "lower_shape": (P.nrows(), P.ncols()),
            "principal_dimension": X.ncols(),
            "wall_rank_without_target": old_rank,
            "wall_rank_with_target": new_rank,
            "minor_size": minor.nrows(),
            "minor_rows": [labels[i] for i in chosen_rows],
            "principal_columns": chosen_columns,
            "rref_free_source_labels": [source_labels[free[j]]
                                        for j in chosen_columns],
            "determinant": str(determinant),
            "previous_determinant": str(previous_det),
            "schur_complement": str(schur),
            "principal_probe_support": sum(bool(y[i, 0])
                                           for i in range(y.nrows())),
            "source_probe_support": sum(bool(source_probe[i, 0])
                                        for i in range(source_probe.nrows())),
            "rref_free_source_columns": len(free),
        })
    return reports


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[2, 3])
    args = parser.parse_args()
    for s in args.pages:
        for report in audit_page(s):
            print(report, flush=True)
    print("PASS over Q: d=2 principal-span coloop and Schur certificates")
