#!/usr/bin/env python3
"""Check that 1+tw is a unit at every finite source wall."""

from __future__ import annotations

import argparse
import sympy as sp


def audit(width: int):
    w = sp.symbols("w")
    matrix = sp.zeros(width)
    for j in range(width):
        matrix[j, j] = 1
        if j+1 < width:
            matrix[j+1, j] = w
    assert matrix.det() == 1
    inverse = sp.zeros(width)
    for j in range(width):
        for i in range(j, width):
            inverse[i, j] = (-w)**(i-j)
    assert matrix*inverse == sp.eye(width)
    return {"width": width, "determinant": 1,
            "cokernel_dimension": 0}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-width", type=int, default=20)
    args = parser.parse_args()
    for width in range(1, args.max_width+1):
        print(audit(width))
    print("PASS: the parity unit creates no finite-wall residue")
