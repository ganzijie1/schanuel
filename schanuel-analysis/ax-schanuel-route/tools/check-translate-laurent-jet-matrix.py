#!/usr/bin/env python3
"""Exact small-rank audit for the Laurent jet matrix of Note 1581."""

from itertools import product
from math import factorial

import sympy as sp


def one_entry(alpha: int, u: int, m: int) -> int:
    if alpha < u:
        return 0
    return factorial(alpha) // factorial(alpha - u) * m ** (alpha - u)


def one_matrix(D: int, M: int, rows: list[int]) -> sp.Matrix:
    columns = [(u, m) for m in range(-M, M + 1) for u in range(D + 1)]
    return sp.Matrix([[one_entry(alpha, u, m) for u, m in columns]
                      for alpha in rows])


def predicted_abs_det(D: int, M: int) -> int:
    nodes = list(range(-M, M + 1))
    r = D + 1
    answer = 1
    for _ in nodes:
        for u in range(r):
            answer *= factorial(u)
    for i, left in enumerate(nodes):
        for right in nodes[i + 1:]:
            answer *= (right - left) ** (r * r)
    return abs(answer)


def multi_indices(n: int, total_less_than: int):
    return [a for a in product(range(total_less_than), repeat=n)
            if sum(a) < total_less_than]


def multi_matrix(n: int, D: int, M: int, total_less_than: int) -> sp.Matrix:
    one_columns = [(u, m) for m in range(-M, M + 1)
                   for u in range(D + 1)]
    columns = list(product(one_columns, repeat=n))
    rows = multi_indices(n, total_less_than)
    return sp.Matrix([
        [sp.prod(one_entry(alpha[j], column[j][0], column[j][1])
                 for j in range(n))
         for column in columns]
        for alpha in rows
    ])


def audit():
    for D in range(0, 3):
        for M in range(0, 3):
            n0 = (D + 1) * (2 * M + 1)
            matrix = one_matrix(D, M, list(range(n0)))
            assert matrix.rank() == n0
            assert abs(int(matrix.det())) == predicted_abs_det(D, M)
            if n0 > 1:
                assert one_matrix(D, M, list(range(n0 - 1))).nullspace()

    # Tensor rectangular jets are a Kronecker product and are invertible.
    D, M, n = 1, 1, 2
    n0 = (D + 1) * (2 * M + 1)
    one = one_matrix(D, M, list(range(n0)))
    tensor = sp.kronecker_product(one, one)
    assert tensor.rank() == n0**n

    print("D M n T rows columns rank nullity")
    for D, M, n in ((1, 1, 1), (1, 1, 2), (0, 1, 2)):
        columns = ((D + 1) * (2 * M + 1)) ** n
        for T in range(1, min(13, n * ((D + 1) * (2 * M + 1) - 1) + 2)):
            matrix = multi_matrix(n, D, M, T)
            print(D, M, n, T, matrix.rows, columns,
                  matrix.rank(), columns - matrix.rank())

    print("PASS: one-variable determinant is the confluent Vandermonde formula")
    print("PASS: rectangular multivariable jets give an invertible Kronecker matrix")
    print("PASS: below the dimension threshold nonzero integer interpolants exist")


if __name__ == "__main__":
    audit()
