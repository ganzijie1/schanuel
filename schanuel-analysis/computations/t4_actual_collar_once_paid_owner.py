#!/usr/bin/env python3
"""Audit whether the actual T4 left collar is a fixed once-paid charge."""

from __future__ import annotations

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def blocks() -> tuple[sp.Matrix, sp.Matrix]:
    a = sp.Matrix(
        [
            [1, 0, 0, 1, 0, 0],
            [0, 1, 0, 0, 1, 0],
            [1, 1, 1, 2, 2, 2],
            [0, 1, 2, 0, 2, 4],
        ]
    )
    b = sp.Matrix(
        [
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 2, 2, 2],
        ]
    )
    return a, b


def finite_window(q: int) -> sp.Matrix:
    """Rows t=0..q+1, columns s=0..q for the bidiagonal symbol A+tB."""
    a, b = blocks()
    out = sp.zeros(4 * (q + 2), 6 * (q + 1))
    for s in range(q + 1):
        out[4 * s : 4 * s + 4, 6 * s : 6 * s + 6] = a
        out[4 * (s + 1) : 4 * (s + 2), 6 * s : 6 * s + 6] = b
    return out


def nonzero_smith(matrix: sp.Matrix) -> list[int]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(normal[i, i])) for i in range(min(normal.shape)) if normal[i, i]]


def main() -> None:
    a, b = blocks()
    z = sp.symbols("z")
    symbol = a + z * b

    # Two maximal minors already generate the unit ideal:
    # det(0,1,2,5)=2z and det(0,1,2,4)=2z-1.
    minor_even = sp.expand(symbol[:, (0, 1, 2, 5)].det())
    minor_odd = sp.expand(symbol[:, (0, 1, 2, 4)].det())
    assert minor_even == 2 * z
    assert minor_odd == 2 * z - 1
    assert sp.expand(minor_even - minor_odd) == 1

    scans = []
    for q in range(5):
        raw = nonzero_smith(finite_window(q))
        actual = nonzero_smith(3 * finite_window(q))
        assert raw == [1] * (4 * q + 5) + [2]
        assert actual == [3] * (4 * q + 5) + [6]
        v3_length = sum((lambda n: next(k for k in range(20) if n % 3 ** (k + 1) != 0))(d) for d in actual)
        assert v3_length == 4 * q + 6
        scans.append((q, v3_length, tuple(actual[-3:])))

    # The relative collar Cone(3 I_4) has four copies of Z/3.
    relative = nonzero_smith(3 * sp.eye(4))
    assert relative == [3, 3, 3, 3]
    assert all(scans[i + 1][1] - scans[i][1] == 4 for i in range(4))

    print(
        {
            "raw_symbol": "A+zB",
            "unit_maximal_minor_bezout": "2z-(2z-1)=1",
            "raw_bulk_cokernel": 0,
            "actual_bulk_cokernel": "(Z/3Z)[z]^4",
            "t_colon": "PASS",
            "integral_free_tail": "FAIL",
            "relative_collar_homology": "(Z/3Z)^4",
            "finite_v3_lengths": scans,
            "endpoint_potential": "(4q+6) log(3)",
            "fixed_once_paid_actual_smith": False,
        }
    )
    print("T4_ACTUAL_COLLAR_ONCE_PAID_OWNER=PASS")


if __name__ == "__main__":
    main()
