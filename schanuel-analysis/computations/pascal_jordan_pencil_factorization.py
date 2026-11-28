"""Integral Stirling equivalence of the Pascal and Jordan pencils."""

from __future__ import annotations

import sympy as sp
from sympy.functions.combinatorial.numbers import stirling


def operators(n: int):
    pascal = sp.Matrix(
        [
            [sp.binomial(column, row) if row <= column else 0 for column in range(n)]
            for row in range(n)
        ]
    )
    lowering = sp.zeros(n)
    for column in range(1, n):
        lowering[column - 1, column] = column
    # Column k contains the monomial coefficients of x^(overline k).
    rising_stirling = sp.Matrix(
        [
            [
                stirling(column, row, kind=1, signed=False)
                if row <= column
                else 0
                for column in range(n)
            ]
            for row in range(n)
        ]
    )
    return pascal, lowering, rising_stirling


def verify(max_n: int = 10) -> None:
    p, r, lam = sp.symbols("p r lambda")
    for n in range(1, max_n + 1):
        pascal, lowering, stirling_matrix = operators(n)
        inverse_stirling = stirling_matrix.inv()
        assert stirling_matrix.det() == 1
        assert all(entry.is_Integer for entry in inverse_stirling)
        backward_difference = sp.eye(n) - pascal.inv()
        assert backward_difference == (
            stirling_matrix * lowering * inverse_stirling
        )
        left = p * sp.eye(n) + lam * r * pascal
        right = (
            pascal
            * stirling_matrix
            * ((p + lam * r) * sp.eye(n) - p * lowering)
            * inverse_stirling
        )
        assert sp.expand(left - right) == sp.zeros(n)
        print(f"n={n}: integral Pascal--Jordan pencil factorization verified")


if __name__ == "__main__":
    verify()
