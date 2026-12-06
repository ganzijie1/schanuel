#!/usr/bin/env python3
"""Exact checks for Note 2152's Cayley denominator lattice."""

from __future__ import annotations

import sympy as sp


for b in (1, 2, 3, 5, -2):
    for r in range(7):
        size = r + 1
        N = sp.zeros(size)
        for j in range(1, size):
            N[j - 1, j] = 1
        S = sp.eye(size) + N
        assert S.det() == 1
        A = b * S + sp.eye(size)
        assert A.det() == (b + 1) ** size
        for m in range(1, 6):
            inverse_power = A.inv() ** m
            formula = sp.zeros(size)
            for j in range(size):
                formula += ((-1) ** j * sp.binomial(m + j - 1, j)
                            * b**j * N**j / sp.Integer((b + 1) ** (m + j)))
            assert inverse_power == formula
            # The determinant is the reciprocal covolume multiplier.
            assert sp.factor(inverse_power.det()) == sp.Rational(
                1, (b + 1) ** (m * size)
            )
            # Uniform entry clearing is valid but overpays the determinant.
            cleared = inverse_power * (b + 1) ** (m + r)
            assert all(entry.q == 1 for entry in cleared)

print("PASS: Note 2152 Cayley block determinant and saturated clearing")

