#!/usr/bin/env python3
"""Symbolic high-order continuant for the (s,n)=(6,5) central packet."""

from __future__ import annotations

import sympy as sp


def formula():
    a, b, c, d, e, f, g, h, i = sp.symbols("a b c d e f g h i")
    j, k, l, m, n, o = sp.symbols("j k l m n o")
    # Rows: outer r0,r2, then core r1,r3,r4.
    # Columns: outer c3,c4, then core c0,c1,c2.
    matrix = sp.Matrix([
        [b, 0, 0, a, 0],
        [h, i, 0, 0, 0],
        [f, g, c, d, e],
        [0, 0, j, k, l],
        [0, 0, m, n, o],
    ])
    core = sp.Matrix([[c, d, e], [j, k, l], [m, n, o]])
    cross = f*i-g*h
    minor = core.minor_submatrix(0, 1)
    assert sp.expand(matrix.det() - b*i*core.det()
                     - a*cross*minor.det()) == 0
    return matrix, core, cross, minor


if __name__ == "__main__":
    matrix, core, cross, minor = formula()
    print("reordered support matrix:")
    print(matrix)
    print("core C:")
    print(core)
    print("exact recurrence: det(M) = b*i*det(C) + a*(f*i-g*h)*det(C_(0,1))")
    print("PASS: high-order core continuant identity")
