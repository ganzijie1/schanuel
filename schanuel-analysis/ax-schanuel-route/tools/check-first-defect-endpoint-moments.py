#!/usr/bin/env python3
"""Audit the four endpoint quotient by explicit Newton moments.

At q*=2L+2 the diagonal shell misses n=+/-3L,+/-(3L-1).
For the positive endpoints this checker rewrites the transformed entry as
a finite discrete-moment sum.  It also verifies that the four rows induce
a rank-four map on the old boundary kernel, without choosing a kernel basis.
"""

from __future__ import annotations

import argparse
import importlib.util
from math import factorial
from pathlib import Path

from flint import nmod_mat


HERE = Path(__file__).resolve().parent
PRIMES = (1_000_003, 1_000_033)


def load(filename: str, name: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


COUPLED = load("check-coupled-newton-shell-elimination.py", "endpoint_moment_coupled")
NEWTON = COUPLED.NEWTON


def reflected(column):
    i, j, u, v = column
    return j, i, v, u


def positive_endpoint_moment(L: int, d: int, column, stirling) -> int:
    """Entry at (q*,3L-d), exposed as terminal Newton moments.

    Here d=0,1.  If e=i-j, r=min(i,j), delta=L-e-r, a summand with
    amplitude index h and negative exponential exponent s can occur only
    when

        2r + delta + h + 2s = d+2.

    The factor u! S(p,u)=Delta^u X^p|_(X=0) is the discrete moment.
    """
    assert d in (0, 1)
    q = 2 * L + 2
    e, r, u, v = NEWTON.er_column(column)
    delta = L - e - r
    if delta < 0:
        return 0
    answer = 0
    amplitudes = NEWTON.amplitude_coefficients(e, r)
    for h, amplitude in enumerate(amplitudes):
        numerator = d + 2 - 2 * r - delta - h
        if numerator < 0 or numerator & 1:
            continue
        s = numerator // 2
        p = q - r - h - s
        if p < u or s < v:
            continue
        answer += (factorial(q) * amplitude
                   * factorial(u) * stirling[p][u]
                   * factorial(v) * stirling[s][v]
                   // (factorial(p) * factorial(s)))
    return answer


def endpoint_rows(L: int, columns, prime: int):
    qstar = 2 * L + 2
    stirling = NEWTON.stirling2_table(qstar)
    labels = [(qstar, -3 * L), (qstar, -3 * L + 1),
              (qstar, 3 * L - 1), (qstar, 3 * L)]
    result = nmod_mat(4, len(columns), prime)
    for c, column in enumerate(columns):
        values = [
            positive_endpoint_moment(L, 0, reflected(column), stirling),
            positive_endpoint_moment(L, 1, reflected(column), stirling),
            positive_endpoint_moment(L, 1, column, stirling),
            positive_endpoint_moment(L, 0, column, stirling),
        ]
        for r, value in enumerate(values):
            direct = NEWTON.scaled_entry(labels[r][0], labels[r][1], column, stirling)
            assert value == direct
            if value:
                result[r, c] = value % prime
    return labels, result


def old_matrix(L: int, rows, columns, prime: int):
    stirling = NEWTON.stirling2_table(2 * L + 1)
    result = nmod_mat(len(rows), len(columns), prime)
    for r, (q, n) in enumerate(rows):
        for c, column in enumerate(columns):
            value = NEWTON.scaled_entry(q, n, column, stirling)
            if value:
                result[r, c] = value % prime
    return result


def stacked(top: nmod_mat, bottom: nmod_mat) -> nmod_mat:
    assert top.ncols() == bottom.ncols()
    out = nmod_mat(top.nrows() + bottom.nrows(), top.ncols(), top.modulus())
    for r in range(top.nrows()):
        for c in range(top.ncols()):
            if top[r, c]:
                out[r, c] = top[r, c]
    for r in range(bottom.nrows()):
        for c in range(bottom.ncols()):
            if bottom[r, c]:
                out[top.nrows() + r, c] = bottom[r, c]
    return out


def audit(L: int, primes=PRIMES):
    assert L >= 2
    _Q, labels, all_columns = COUPLED.data(L)
    qstar = 2 * L + 2
    rows = [(q, n) for q, n in labels if q < qstar]
    columns = [column for column in all_columns if COUPLED.valuation(column) < qstar]

    # The support identity is integral and independent of finite-field ranks.
    stirling = NEWTON.stirling2_table(qstar)
    support = {"positive_outer_depth_2": 0, "positive_inner_depth_3": 0}
    for column in columns:
        for d, key in ((0, "positive_outer_depth_2"),
                       (1, "positive_inner_depth_3")):
            value = positive_endpoint_moment(L, d, column, stirling)
            direct = NEWTON.scaled_entry(qstar, 3 * L - d, column, stirling)
            assert value == direct
            if value:
                support[key] += 1

    reports = {}
    for prime in primes:
        old = old_matrix(L, rows, columns, prime)
        endpoint_labels, endpoint = endpoint_rows(L, columns, prime)
        old_rank = old.rank()
        augmented_rank = stacked(old, endpoint).rank()
        assert old_rank == len(rows)
        assert augmented_rank - old_rank == 4
        reports[prime] = {
            "old_rank": old_rank,
            "augmented_rank": augmented_rank,
            "endpoint_quotient_rank": augmented_rank - old_rank,
        }

    return {
        "L": L,
        "qstar": qstar,
        "old_rows": len(rows),
        "old_columns": len(columns),
        "old_boundary_dimension": len(columns) - len(rows),
        "endpoint_labels": endpoint_labels,
        "nonzero_positive_support": support,
        "ranks": reports,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[2, 3, 4, 5])
    parser.add_argument("--primes", nargs="*", type=int, default=list(PRIMES))
    args = parser.parse_args()
    for degree in args.degrees:
        print(audit(degree, tuple(args.primes)), flush=True)
    print("PASS (finite audit): the first defect is the depth-(2,3) Newton moment quotient")
