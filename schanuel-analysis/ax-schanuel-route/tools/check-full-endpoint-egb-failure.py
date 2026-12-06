#!/usr/bin/env python3
"""Check the all-order rank-three endpoint quotient of Note 1113."""

from __future__ import annotations

import argparse
from math import comb

import sympy as sp
from flint import fmpz_mat


x = sp.symbols("x")


def p(N: int, t: int, v: int):
    return sp.expand(x ** (t + v) * (1 + x) ** (N - t + v))


def coefficient_matrix(polynomials, degree: int):
    return sp.Matrix(
        degree + 1,
        len(polynomials),
        lambda i, j: polynomials[j].coeff(x, i),
    )


def exact_rank(matrix):
    """Fast characteristic-zero rank for an integral SymPy matrix."""
    return fmpz_mat(
        [[int(matrix[i, j]) for j in range(matrix.cols)]
         for i in range(matrix.rows)]
    ).rank()


def endpoint_matrix(N: int):
    values = []
    for j in range(N + 1):
        row = []
        for v in range(N + 1):
            a = N - v
            beta = j + 1 - v
            if beta < 0:
                value = 0
            elif a == 0:
                value = int(beta == 0)
            else:
                value = (-1) ** beta * comb(a + beta - 1, beta)
            row.append(value)
        values.append(row)
    return sp.Matrix(values)


def defect(N: int, polynomial):
    return sp.expand(polynomial).coeff(x, 3 * N - 1) - N * sp.expand(
        polynomial
    ).coeff(x, 3 * N)


def quotient_coordinates(N: int, polynomial):
    """Return A,B,C,Q0 in formula (14)."""
    polynomial = sp.expand(polynomial)
    q0 = p(N, N, 0)
    q_nm1 = p(N, N, N - 1)
    q_n = p(N, N, N)
    A = sp.expand((-1) ** N * polynomial.subs(x, -1))
    Q = sp.cancel((polynomial - A * q0) / (1 + x))
    h1 = sp.cancel(q_nm1 / (1 + x))
    h2 = sp.cancel(q_n / (1 + x))
    C = sp.expand(Q).coeff(x, 3 * N - 1)
    Q1 = sp.expand(Q - C * h2)
    delta = Q1.coeff(x, 3 * N - 4) - (N - 1) * Q1.coeff(x, 3 * N - 3)
    B = -delta
    Q0 = sp.expand(Q1 - B * h1)
    assert sp.expand(
        polynomial - (A * q0 + B * q_nm1 + C * q_n + (1 + x) * Q0)
    ) == 0
    assert sp.degree(Q0, x) <= 3 * (N - 1)
    assert defect(N - 1, Q0) == 0
    return A, B, C, Q0


def audit(N: int):
    labels = [(t, v) for t in range(N + 1) for v in range(t + 1)]
    columns = [p(N, t, v) for t, v in labels]
    matrix = coefficient_matrix(columns, 3 * N)
    low_indices = [j for j, (t, _v) in enumerate(labels) if t < N]
    top_indices = [j for j, (t, _v) in enumerate(labels) if t == N]
    low = matrix[:, low_indices]
    top = matrix[:, top_indices]

    assert all(defect(N, polynomial) == 0 for polynomial in columns)
    total_rank = exact_rank(matrix)
    low_rank = exact_rank(low)
    assert total_rank == 3 * N
    expected_low_rank = 3 * (N - 1) if N >= 2 else 0
    assert low_rank == expected_low_rank
    assert total_rank - low_rank == 3

    coordinates = []
    for v in range(N + 1):
        A, B, C, _ = quotient_coordinates(N, p(N, N, v))
        coordinates.append((A, B, C))
    expected = [(1, 0, 0)] + [(0, 0, 0)] * (N - 2) + [
        (0, 1, 0),
        (0, 0, 1),
    ]
    assert coordinates == expected

    if N % 2 == 0:
        E = endpoint_matrix(N)
        assert E.det() == -N
        if N >= 4:
            assert E.rank() == N + 1 > total_rank - low_rank

    return {
        "N": N,
        "columns": len(labels),
        "rank_S_N": total_rank,
        "rank_low": low_rank,
        "endpoint_quotient_rank": total_rank - low_rank,
    }


def audit_first_failure():
    N = 4
    relation_1 = p(N, 4, 1) + 2 * p(N, 1, 1) - 2 * p(N, 2, 0)
    relation_1 -= 3 * p(N, 2, 1) + p(N, 3, 0)
    relation_2 = p(N, 4, 2) + p(N, 1, 1) - p(N, 2, 0)
    relation_2 -= 2 * p(N, 2, 1) - p(N, 2, 2) + 2 * p(N, 3, 2)
    assert sp.expand(relation_1) == 0
    assert sp.expand(relation_2) == 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=12)
    args = parser.parse_args()
    assert args.max_n >= 2
    audit_first_failure()
    reports = [audit(N) for N in range(2, args.max_n + 1)]
    print("PASS: S_N=H_N and the endpoint quotient has rank three")
    print("first EGB failure: N=4 (b=2), endpoint ranks 3 versus 5")
    print(reports)


if __name__ == "__main__":
    main()
