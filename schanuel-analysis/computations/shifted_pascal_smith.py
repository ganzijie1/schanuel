"""Exact Smith form of one shifted ordinary-jet block."""

from __future__ import annotations

from math import factorial, prod

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def jet_block(additive_bound: int, spectral_weight: int) -> sp.Matrix:
    return sp.Matrix(
        [
            [
                prod(range(k - r + 1, k + 1))
                * spectral_weight ** (k - r)
                if k >= r
                else 0
                for r in range(additive_bound + 1)
            ]
            for k in range(additive_bound + 1)
        ]
    )


if __name__ == "__main__":
    for bound in range(8):
        expected = [factorial(r) for r in range(bound + 1)]
        for weight in (-3, -1, 0, 1, 2, 5):
            smith = smith_normal_form(jet_block(bound, weight), domain=ZZ)
            diagonal = [abs(int(smith[r, r])) for r in range(bound + 1)]
            assert diagonal == expected
        print(f"A={bound} Smith diagonal={expected}")
