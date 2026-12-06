#!/usr/bin/env python3
"""Check the Hasse-row reflection matrix and its integral inverse."""

from math import comb
import sympy as sp


def check(a: int, B: int, T: int) -> None:
    c = a * (B - 1)
    matrix = sp.Matrix(
        T,
        T,
        lambda q, j: comb(q, j) * c ** (q - j) * (-1) ** j
        if j <= q else 0,
    )
    assert matrix.det() == (-1) ** (T * (T - 1) // 2)
    inverse = matrix.inv()
    assert all(entry.q == 1 for entry in inverse)


for a in range(1, 5):
    for B in range(1, 7):
        for T in range(1, 9):
            check(a, B, T)
print("reflection Hasse-row lattice checks passed")
