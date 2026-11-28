"""Forward-difference Jordan form and its two-column additive top symbol."""

from __future__ import annotations

import sympy as sp
from sympy.functions.combinatorial.numbers import stirling

from common_spectral_pascal_operator import additive_matrices


def forward_operators(n: int):
    pascal = sp.Matrix(
        [
            [sp.binomial(column, row) if row <= column else 0 for column in range(n)]
            for row in range(n)
        ]
    )
    lowering = sp.zeros(n)
    for column in range(1, n):
        lowering[column - 1, column] = column
    falling_stirling = sp.Matrix(
        [
            [
                stirling(column, row, kind=1, signed=True)
                if row <= column
                else 0
                for column in range(n)
            ]
            for row in range(n)
        ]
    )
    return pascal, lowering, falling_stirling


def lift_jet_operator(n: int, local: sp.Matrix) -> sp.Matrix:
    result = sp.zeros(6 * n)
    for node in range(3):
        for epsilon in range(2):
            for row in range(n):
                for column in range(n):
                    result[
                        (node * n + row) * 2 + epsilon,
                        (node * n + column) * 2 + epsilon,
                    ] = local[row, column]
    return result


def verify(max_n: int = 9) -> None:
    p, r, lam = sp.symbols("p r lambda")
    for n in range(2, max_n + 1):
        pascal, lowering, falling = forward_operators(n)
        inverse = falling.inv()
        assert falling.det() == 1
        assert all(entry.is_Integer for entry in inverse)
        assert pascal - sp.eye(n) == falling * lowering * inverse
        assert p * sp.eye(n) + lam * r * pascal == (
            falling
            * ((p + lam * r) * sp.eye(n) + lam * r * lowering)
            * inverse
        )

        additive = additive_matrices(n)
        global_falling = lift_jet_operator(n, falling)
        for level, matrix in enumerate(additive):
            transformed = matrix * global_falling
            for node in range(3):
                for epsilon in range(2):
                    for jet in range(n):
                        column = (node * n + jet) * 2 + epsilon
                        nonzero_rows = [
                            row
                            for row in range(2 * n)
                            if transformed[row, column] != 0
                        ]
                        if jet == 0:
                            assert max(nonzero_rows, default=-1) <= 2 * level + epsilon
                        else:
                            assert not nonzero_rows or max(nonzero_rows) <= 2 * (level - 1) + epsilon, (
                                "ordinary",
                                n,
                                level,
                                node,
                                jet,
                                epsilon,
                                nonzero_rows,
                            )

            spectral_transformed = transformed * lift_jet_operator(
                n, sp.eye(n) + lowering
            )
            for node in range(3):
                for epsilon in range(2):
                    for jet in range(n):
                        column = (node * n + jet) * 2 + epsilon
                        nonzero_rows = [
                            row
                            for row in range(2 * n)
                            if spectral_transformed[row, column] != 0
                        ]
                        if jet <= 1:
                            assert max(nonzero_rows, default=-1) <= 2 * level + epsilon
                        else:
                            assert not nonzero_rows or max(nonzero_rows) <= 2 * (level - 1) + epsilon, (
                                "spectral",
                                n,
                                level,
                                node,
                                jet,
                                epsilon,
                                nonzero_rows,
                            )
        print(f"n={n}: forward Jordan form and additive symbols verified")


if __name__ == "__main__":
    verify()
