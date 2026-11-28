"""Exact largest Smith factors for ordinary mixed-direction jets."""

from __future__ import annotations

from math import factorial

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def jet_matrix(additive_degree: int, spectral_degree: int) -> sp.Matrix:
    columns = [
        (i, j)
        for j in range(spectral_degree + 1)
        for i in range(additive_degree + 1)
    ]
    size = len(columns)
    matrix = sp.zeros(size, size)
    for k in range(size):
        for column, (i, j) in enumerate(columns):
            if k >= i:
                matrix[k, column] = (
                    factorial(k) // factorial(k - i) * j ** (k - i)
                )
    return matrix


def smith_data(additive_degree: int, spectral_degree: int) -> dict[str, object]:
    matrix = jet_matrix(additive_degree, spectral_degree)
    smith = smith_normal_form(matrix, domain=ZZ)
    diagonal = [
        abs(int(smith[i, i])) for i in range(matrix.rows) if smith[i, i] != 0
    ]
    return {
        "A": additive_degree,
        "B": spectral_degree,
        "rank": len(diagonal),
        "largest": diagonal[-1],
        "tail": diagonal[-min(4, len(diagonal)) :],
    }


if __name__ == "__main__":
    for additive_degree in range(5):
        for spectral_degree in range(4):
            print(smith_data(additive_degree, spectral_degree))

