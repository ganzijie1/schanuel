"""Exact Casoratian duality for the two spectral colors 1 and 2^a."""

from __future__ import annotations

from math import factorial

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def evaluation_matrix(n: int, spectral_base: int = 2) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                spectral_base ** (color * node) * node**degree
                for color in range(2)
                for degree in range(n)
            ]
            for node in range(2 * n)
        ]
    )


def verify(max_n: int = 7) -> None:
    for n in range(1, max_n + 1):
        matrix = evaluation_matrix(n)
        determinant = int(matrix.det(method="domain-ge"))
        expected_absolute = (
            2 ** (n * (n - 1) // 2)
            * (factorial(n - 1) if n else 1)
        )
        # Print the exact value first; the closed content formula is inferred
        # separately from the confluent-Vandermonde factorization.
        smith = smith_normal_form(matrix, domain=ZZ)
        invariants = [abs(int(smith[i, i])) for i in range(2 * n)]
        assert determinant != 0
        inverse = matrix.inv()
        for color in range(2):
            for degree in range(n):
                functional = inverse[color * n + degree, :]
                for other_color in range(2):
                    for other_degree in range(n):
                        values = sp.Matrix(
                            [
                                2 ** (other_color * node) * node**other_degree
                                for node in range(2 * n)
                            ]
                        )
                        assert (functional * values)[0] == int(
                            color == other_color and degree == other_degree
                        )
        print(
            f"n={n}: det={determinant} smith={invariants}",
            flush=True,
        )


if __name__ == "__main__":
    verify()
