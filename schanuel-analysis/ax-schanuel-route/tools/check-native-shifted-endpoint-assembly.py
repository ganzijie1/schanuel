#!/usr/bin/env python3
"""Exact checks for the natively shifted checkerboard endpoint assembly."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent


def load_top_module():
    path = HERE / "analyze-checkerboard-top-multiplication.py"
    spec = importlib.util.spec_from_file_location("checkerboard_top", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


TOP = load_top_module()
A0 = sp.Matrix([[-1, 1], [-1, -1]])


def multiplication_matrix(degree: int, parity: int):
    top = TOP.top_space(degree, parity)
    columns = []
    for row in top.tolist():
        # Coefficient order is s^0 r^L,...,s^L r^0.  Multiplication by r
        # prepends zero, and multiplication by s appends zero.
        columns.extend(([sp.Integer(0)] + row, row + [sp.Integer(0)]))
    return sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))


def positive_shift_matrix(
    principal: sp.Matrix,
    lower: sp.Matrix,
    source_cutoff: int,
    target_layers: int,
):
    """Matrix of z^2 principal + z lower on divided radial powers."""
    block = principal.rows
    result = sp.zeros(target_layers * block, source_cutoff * block)
    for radial in range(source_cutoff):
        if radial + 1 < target_layers:
            result[
                (radial + 1) * block : (radial + 2) * block,
                radial * block : (radial + 1) * block,
            ] += (radial + 1) * lower
        if radial + 2 < target_layers:
            result[
                (radial + 2) * block : (radial + 3) * block,
                radial * block : (radial + 1) * block,
            ] += (radial + 1) * (radial + 2) * principal
    return result


def check_degree(degree: int):
    k = (degree - 1) // 2
    expected_odd_abs = sp.binomial(2 * k, k) ** 2 / sp.Integer(4) ** (2 * k)
    for parity in (0, 1):
        mu = multiplication_matrix(degree, parity)
        assert mu.rows == mu.cols == degree + 1
        assert mu.rank() == degree + 1
        determinant = sp.factor(mu.det())
        if parity == 0:
            assert abs(determinant) == 1
        else:
            assert abs(determinant) == expected_odd_abs

        principal = sp.kronecker_product(A0, mu)
        size = principal.rows
        assert principal.rows == principal.cols == 2 * (degree + 1)
        assert principal.rank() == size
        assert sp.factor(principal.det()) == sp.factor(
            A0.det() ** mu.rows * mu.det() ** A0.rows
        )

        # A generic nonzero shift-one correction suffices to distinguish
        # native shifted truncation from the erroneous same-cutoff one.
        lower = sp.eye(size)
        source_cutoff = 4
        target_cutoff = source_cutoff + 2
        ambient_layers = target_cutoff + 2
        operator = positive_shift_matrix(
            principal, lower, source_cutoff, ambient_layers
        )

        native_leakage = operator[target_cutoff * size :, :]
        assert native_leakage == sp.zeros(native_leakage.rows, native_leakage.cols)
        same_cutoff_leakage = operator[source_cutoff * size :, :]
        assert same_cutoff_leakage.rank() > 0

        source_top = operator[
            (target_cutoff - 2) * size : target_cutoff * size,
            (source_cutoff - 2) * size : source_cutoff * size,
        ]
        expected = sp.zeros(2 * size, 2 * size)
        expected[:size, :size] = (
            (source_cutoff - 1) * source_cutoff * principal
        )
        expected[:size, size:] = source_cutoff * lower
        expected[size:, size:] = (
            source_cutoff * (source_cutoff + 1) * principal
        )
        assert source_top == expected
        assert source_top.rank() == 2 * size

        print(
            f"L={degree} parity={parity} det(mu)={determinant} "
            f"rank(A0xmu)={principal.rank()} native_leakage=0 "
            f"same_cutoff_leakage={same_cutoff_leakage.rank()}"
        )


if __name__ == "__main__":
    for odd_degree in (3, 5, 7):
        check_degree(odd_degree)
    print("PASS: native shifts give an internal top-layer map, not leakage")
