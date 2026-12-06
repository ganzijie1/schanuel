#!/usr/bin/env python3
"""Factor the complete L=1 Hahn--Newton terminal determinant symbolically."""

from __future__ import annotations

import importlib.util
import math
from pathlib import Path

import sympy as sp


_PATH = Path(__file__).with_name("analyze-newton-staircase.py")
_SPEC = importlib.util.spec_from_file_location("newton_staircase", _PATH)
assert _SPEC is not None and _SPEC.loader is not None
_STAIRCASE = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_STAIRCASE)


def main():
    L = 1
    N = 2
    beta1, beta2 = sp.symbols("beta1 beta2")
    betas = [0, beta1, beta2]
    rows, _data = _STAIRCASE.selected_rows(L)
    columns = _STAIRCASE.columns(L)
    maximum = max(q for q, _n in rows)

    powers = [[sp.Integer(0)] * (N + 1) for _ in range(maximum + 1)]
    powers[0][0] = 1
    for power in range(maximum):
        for degree, value in enumerate(powers[power]):
            if degree < N:
                powers[power + 1][degree + 1] += value
            if degree:
                powers[power + 1][degree - 1] += value * betas[degree]

    matrix = sp.zeros(len(rows), len(columns))
    for column, (e, r, k, ell) in enumerate(columns):
        units = _STAIRCASE.unit_coefficients(e, r)
        for row, (q, n) in enumerate(rows):
            value = 0
            for h, unit in enumerate(units):
                spectral_order = q - r - h
                if spectral_order < 0:
                    continue
                first_num = spectral_order + n - e
                if first_num % 2:
                    continue
                u = first_num // 2
                v = spectral_order - u
                if u < 0 or v < 0:
                    continue
                value += sp.Rational(unit, math.factorial(u) * math.factorial(v)) * (
                    powers[u][k] * powers[v][ell]
                )
            matrix[row, column] = value

    determinant = sp.factor(matrix.det(method="domain-ge"))
    print(f"shape: {matrix.shape}")
    print(f"determinant: {determinant}")
    polynomial = sp.Poly(determinant, beta1, beta2)
    print(f"terms: {len(polynomial.terms())}")
    print(f"all_coefficients_positive: {all(c > 0 for c in polynomial.coeffs())}")
    for parity in (0, 1):
        row_indices = [index for index, (_q, n) in enumerate(rows) if n % 2 == parity]
        column_indices = [
            index
            for index, (e, _r, k, ell) in enumerate(columns)
            if (e + k - ell) % 2 == parity
        ]
        block = matrix.extract(row_indices, column_indices)
        block_determinant = sp.factor(block.det(method="domain-ge"))
        print(
            f"parity_{parity}_shape: {block.shape}; determinant: {block_determinant}"
        )


if __name__ == "__main__":
    main()
