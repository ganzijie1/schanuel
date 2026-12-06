#!/usr/bin/env python3
"""Finite certificates for the isolated FACE-1 Pade theorem of Note 1297."""

import argparse
from math import comb, factorial

from flint import nmod_mat


def stirling2(maximum):
    table = [[0] * (maximum + 1) for _ in range(maximum + 1)]
    table[0][0] = 1
    for n in range(1, maximum + 1):
        for k in range(1, n + 1):
            table[n][k] = table[n - 1][k - 1] + k * table[n - 1][k]
    return table


def T(table, p, u):
    if p < 0 or u < 0 or u > p:
        return 0
    return factorial(u) * table[p][u]


def entry(table, q, k, u, v, sign):
    first = comb(q, k) * T(table, q - k, u) * T(table, k, v)
    second = (comb(q, k + 1) * T(table, q - k - 1, v)
              * T(table, k + 1, u)) if k < q else 0
    return first + sign * second


def pivot_columns(matrix):
    reduced, rank = matrix.rref()
    pivots = []
    for row in range(rank):
        pivots.append(next(column for column in range(reduced.ncols())
                           if reduced[row, column]))
    return pivots


def submatrix(matrix, rows, columns):
    return nmod_mat([[matrix[i, j] for j in columns] for i in rows],
                    matrix.modulus())


def audit(s, L, sign, prime):
    B, Q = 2 * L + 1, 2 * L + 1 + s
    remaining = 2 * s - L + 2
    a = remaining // 2
    assert a >= 0, "the requested page lies beyond the critical prefix"
    u0 = s + 1 if sign == 1 else s
    v0 = 2 * L - s + (0 if sign == 1 else 1)
    assert v0 >= 0, "the first candidate has a negative Ferrers index"
    candidates = [(u0, v0 + h) for h in range(a)]
    old_rows = [(q, k) for q in range(Q) for k in range(q + 1)]
    current_rows = [(Q, k) for k in range(a)]
    available = [(u, v) for u in range(B) for v in range(B)
                 if u + v < Q]
    first = candidates[0] if candidates else (B, B)
    base = [column for column in available if column < first]
    table = stirling2(Q)

    def matrix(rows, columns):
        return nmod_mat(
            [[entry(table, q, k, u, v, sign) % prime
              for u, v in columns] for q, k in rows], prime)

    old = matrix(old_rows, base)
    pivots = pivot_columns(old)
    basis = [base[index] for index in pivots]
    old_basis = matrix(old_rows, basis)
    pivot_rows = pivot_columns(old_basis.transpose())
    square = submatrix(old_basis, pivot_rows,
                       list(range(old_basis.ncols())))
    inverse = square.inv()
    current_basis = matrix(current_rows, basis)
    residual_columns = []
    for candidate in candidates:
        old_candidate = matrix(old_rows, [candidate])
        restricted = submatrix(old_candidate, pivot_rows, [0])
        coefficients = inverse * restricted
        assert old_basis * coefficients == old_candidate
        current_candidate = matrix(current_rows, [candidate])
        residual_columns.append(current_candidate - current_basis * coefficients)

    residual = nmod_mat(
        [[residual_columns[column][row, 0]
          for column in range(len(residual_columns))]
         for row in range(len(current_rows))], prime)
    determinant = int(residual.det()) if a else 1
    assert determinant
    return {
        "s": s,
        "L": L,
        "sign": sign,
        "order": a,
        "old_rows": len(old_rows),
        "base_columns": len(base),
        "base_rank": len(basis),
        "candidates": candidates,
        "determinant_mod_p": determinant,
        "zero_pattern": [
            "".join("#" if residual[i, j] else "."
                    for j in range(residual.ncols()))
            for i in range(residual.nrows())],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", type=int)
    parser.add_argument("degrees", nargs="+", type=int)
    parser.add_argument("--prime", type=int, default=1_000_003)
    args = parser.parse_args()
    for L in args.degrees:
        for sign in (1, -1):
            print(audit(args.s, L, sign, args.prime), flush=True)
    print("PASS: isolated FACE-1 Pade remainders are nonsingular")
