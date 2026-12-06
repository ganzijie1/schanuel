#!/usr/bin/env python3
"""Verify the cone row shifts and chart matrix factorization of note 72."""

from __future__ import annotations

import sympy as sp


def main() -> None:
    # A row shift is represented by its change in (q,n).
    a_shift = (-1, -1)
    b_shift = (-1, 0)
    c_shift = (-1, 1)
    compose = lambda left, right: (
        left[0] + right[0],
        left[1] + right[1],
    )
    assert compose(a_shift, c_shift) == compose(b_shift, b_shift)

    s, z = sp.symbols("s z")
    matrix = sp.Matrix([[-s, -1], [s**2, s]])
    assert matrix * matrix == sp.zeros(2)
    generator = sp.Matrix([1, -s])
    assert matrix * generator == sp.zeros(2, 1)
    assert matrix[:, 1] == -generator
    print(
        {
            "AC_shift": compose(a_shift, c_shift),
            "B2_shift": compose(b_shift, b_shift),
            "chart_matrix_square_zero": True,
            "kernel_image_generator": [1, "-s"],
        }
    )


if __name__ == "__main__":
    main()
