#!/usr/bin/env python3
"""Exact vanished branches and bordered recurrences on the s=5 pages."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "exact_s4n3", HERE / "check-s4n3-exact-branch-relation.py")
assert SPEC is not None and SPEC.loader is not None
EXACT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(EXACT)
EXACT.B = 41


def delta(level: int, row: tuple[int, int], kind: tuple[int, int, int]):
    q, d = row
    return sp.factor(EXACT.normalized_entry(level+1, q, d, 1, kind)
                     - EXACT.normalized_entry(level, q, d, 1, kind))


def symbolic_recurrences():
    a, b, c, d, e, f, g, h, i, j, k, ell = sp.symbols(
        "a b c d e f g h i j k ell")
    ladder3 = sp.Matrix([[a, b, c, 0], [d, e, f, g],
                         [h, i, j, 0], [0, 0, k, ell]])
    A3 = ladder3[:3, :3]
    A2 = sp.Matrix([[a, b], [h, i]])
    assert sp.expand(ladder3.det()-ell*A3.det()-g*k*A2.det()) == 0

    # The s=5,n=4 central DM block, after its natural packet ordering.
    ladder4 = sp.Matrix([[0, a, 0, b], [c, d, e, f],
                         [g, h, i, 0], [j, d, e, 0]])
    branch_first = -b*(c-j)*(h*e-i*d)
    branch_second = -a*f*(g*e-i*j)
    assert sp.expand(ladder4.det()-branch_first-branch_second) == 0
    return ("det(M3)=ell*det(A3)+g*k*det(A2)",
            "det(M4)=-b*(c-j)*det([[h,i],[d,e]])"
            "-a*f*det([[g,i],[j,e]])")


if __name__ == "__main__":
    recurrences = symbolic_recurrences()

    # n=3: the 3x3 branch is the same affine alternating jet as at s=4.
    rows3 = ((46, 5), (45, 4), (44, 3))
    kinds3 = ((2, 0, 0), (1, 0, 1), (1, 0, 0))
    A3 = sp.Matrix([[delta(2, row, kind) for kind in kinds3]
                    for row in rows3])
    assert A3[0, :] + 2*A3[1, :] + A3[2, :] == sp.zeros(1, 3)
    assert A3.det() == 0

    # n=4: the first branch contains this 2x2 minor.  Its two rows are a
    # constant alternating jet, hence their first finite difference is zero.
    rows4 = ((44, 4), (45, 5))
    kinds4 = ((1, 0, 0), (1, 0, 1))
    A2 = sp.Matrix([[delta(1, row, kind) for kind in kinds4]
                    for row in rows4])
    assert A2[0, :] + A2[1, :] == sp.zeros(1, 2)
    assert A2.det() == 0

    print(recurrences[0])
    print("n=3 killed branch rows:", rows3)
    print("n=3 exact row relation: R0+2*R1+R2=0 (difference order 2)")
    print(recurrences[1])
    print("n=4 killed branch rows:", rows4)
    print("n=4 exact restricted row relation: R0+R1=0 (difference order 1)")
    print("PASS: all vanished central branches on s=5 have exact Q certificates")
