#!/usr/bin/env python3
"""Check the subcritical exp(A)-1 finite-box triangularity over Q."""

from __future__ import annotations

import sympy as sp


A = sp.symbols("A")


def check(B: int) -> None:
    z = sp.series(sp.exp(A) - 1, A, 0, B).removeO()
    matrix = sp.Matrix(
        [
            [sp.expand(sp.series(z**u, A, 0, B).removeO()).coeff(A, q)
             for u in range(B)]
            for q in range(B)
        ]
    )
    assert matrix.det() == 1, (B, matrix.det())


for B in range(1, 9):
    check(B)
print("subcritical finite-box checks passed for B=1..8")
