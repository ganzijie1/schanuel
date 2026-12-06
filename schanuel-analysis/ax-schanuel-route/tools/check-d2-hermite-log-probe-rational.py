#!/usr/bin/env python3
"""Exact-rational wall isolation inside the truncated-Hermite-log columns.

This avoids the full nullspace of the BR by BR lower rectangle.  The
Hermite combination

    L_s(E) = sum_{v=1}^s (-1)^(v+1) E^v/v

has coefficient c_l at (t^l,w^(2l)).  We build its actual masked wall
matrix, apply the exact source normalization Q_m^{-1}, and solve

    D_{s,m} x = e_(B+m,2)

over Q.  This only isolates a wall coordinate.  It is a genuine Note 1094
probe *only if* its complete lower-rectangle output also vanishes; that
condition is checked and reported explicitly below.  In particular, a
wall-only solution must never be promoted silently to a coloop proof.
"""

from __future__ import annotations

import argparse
from functools import lru_cache
from math import comb, factorial

import sympy as sp


@lru_cache(None)
def stirling2(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return sum((-1) ** (k-j) * comb(k, j) * j**n
               for j in range(k+1)) // factorial(k)


def source_multiplier(u: int, h: int) -> sp.Rational:
    if h < 0:
        return sp.Integer(0)
    if u == 0:
        return sp.Integer(h == 0)
    return sp.Rational(factorial(u) * stirling2(u+h, u),
                       factorial(u+h))


def q_matrix(B: int, level: int) -> sp.Matrix:
    q = sp.eye(B)
    for u in range(B):
        for h in range(1, min(level, B-1-u)+1):
            q[u+h, u] = source_multiplier(u, h)
    return q


def log_coefficient(s: int, ell: int) -> sp.Rational:
    """[t^ell w^(2ell)] L_s(exp(tw^2)-1)."""
    return sp.factor(sum(
        (-1) ** (v+1) * sp.Rational(1, v)
        * sp.Rational(factorial(v) * stirling2(ell, v), factorial(ell))
        for v in range(1, min(s, ell)+1)
    ))


def boundary_labels(s: int):
    B = s*s + 3*s + 1
    R = 2*(s+1)**2
    D = 2*s+1
    labels = [(q, d, "old")
              for q in range(B, B+s)
              for d in range(2, R)]
    labels += [(B+s, d, "current") for d in range(2, D+1)]
    return labels


def lower_labels(s: int):
    B = s*s + 3*s + 1
    R = 2*(s+1)**2
    return [(q, d, "lower") for q in range(B) for d in range(R)]


def raw_log_matrix(s: int, level: int, labels) -> sp.Matrix:
    B = s*s + 3*s + 1
    answer = sp.zeros(len(labels), B)
    for row, (q, d, _kind) in enumerate(labels):
        if d % 2:
            continue
        ell = d // 2
        c = log_coefficient(s, ell)
        if not c:
            continue
        cutoff = max(0, q-B+1)
        for u in range(cutoff, B):
            h = q-u-ell
            if 0 <= h <= level:
                answer[row, u] = c * source_multiplier(u, h)
    return answer


def pivot_columns(matrix: sp.Matrix):
    _rref, pivots = matrix.rref()
    return list(pivots)


def solve_single_point(D: sp.Matrix, target: int):
    rhs = sp.zeros(D.rows, 1)
    rhs[target, 0] = 1
    augmented = D.row_join(rhs)
    if augmented.rank() != D.rank():
        return None
    solution, parameters = D.gauss_jordan_solve(rhs)
    if parameters.rows:
        solution = solution.xreplace({p: 0 for p in parameters})
    assert D*solution == rhs
    return sp.simplify(solution)


def audit(s: int, level: int):
    B = s*s + 3*s + 1
    labels = boundary_labels(s)
    inverse = q_matrix(B, level).inv()
    raw = raw_log_matrix(s, level, labels)
    D = raw * inverse
    lower = raw_log_matrix(s, level, lower_labels(s)) * inverse
    target_label = (B+level, 2, "old")
    target = labels.index(target_label)
    solution = solve_single_point(D, target)

    # A canonical rank-sized Schur certificate: independent rows of D and
    # pivot columns of that row basis.  Move the target row last.
    independent_rows = pivot_columns(D.transpose())
    assert target in independent_rows
    independent_rows = [r for r in independent_rows if r != target] + [target]
    row_basis = D.extract(independent_rows, range(B))
    columns = pivot_columns(row_basis)
    minor = row_basis.extract(range(row_basis.rows), columns)
    determinant = sp.factor(minor.det())
    assert determinant
    position = len(independent_rows)-1
    cofactor_column = minor.inv()[:, position]
    certificate = sp.zeros(B, 1)
    for j, column in enumerate(columns):
        certificate[column, 0] = cofactor_column[j, 0]
    delta = D*certificate
    assert all(delta[i, 0] == (1 if i == target else 0)
               for i in range(D.rows))
    solution_lower_zero = (solution is not None and
                           lower*solution == sp.zeros(lower.rows, 1))
    certificate_lower_zero = (
        lower*certificate == sp.zeros(lower.rows, 1))

    return {
        "s": s,
        "level": level,
        "B": B,
        "target": target_label,
        "log_coefficients": {
            ell: log_coefficient(s, ell)
            for ell in range(1, (2*(s+1)**2-1)//2 + 1)
            if log_coefficient(s, ell)
        },
        "rank": D.rank(),
        "solution_exists": solution is not None,
        "solution_in_ker_lower_rectangle": solution_lower_zero,
        "solution": ([] if solution is None else
                     [(u, sp.factor(solution[u, 0]))
                      for u in range(B) if solution[u, 0]]),
        "minor_rows": [labels[r] for r in independent_rows],
        "minor_columns": columns,
        "minor_determinant": determinant,
        "cofactor_solution": [(u, sp.factor(certificate[u, 0]))
                              for u in range(B) if certificate[u, 0]],
        "cofactor_solution_in_ker_lower_rectangle": certificate_lower_zero,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[2, 3])
    args = parser.parse_args()
    for s in args.pages:
        for level in range(s):
            print(audit(s, level), flush=True)
    print("PASS over Q: Hermite-log wall isolation audited")
    print("WARNING: only solutions with lower-rectangle output zero are probes")
