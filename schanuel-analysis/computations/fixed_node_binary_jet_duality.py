"""Unimodular jet duality for additive levels and two spectral colors."""

from __future__ import annotations

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def duality_matrix(n: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                (
                    sp.binomial(jet, drop)
                    * color ** (jet - drop)
                    if jet >= drop
                    else 0
                )
                for color in range(2)
                for drop in range(n)
            ]
            for jet in range(2 * n)
        ]
    )


def verify(max_n: int = 10) -> None:
    for n in range(1, max_n + 1):
        matrix = duality_matrix(n)
        assert abs(int(matrix.det(method="domain-ge"))) == 1
        smith = smith_normal_form(matrix, domain=ZZ)
        invariants = [abs(int(smith[i, i])) for i in range(2 * n)]
        assert invariants == [1] * (2 * n)
        assert all(entry.is_Integer for entry in matrix.inv())
        print(f"n={n}: binary fixed-node jet matrix is unimodular")


if __name__ == "__main__":
    verify()
