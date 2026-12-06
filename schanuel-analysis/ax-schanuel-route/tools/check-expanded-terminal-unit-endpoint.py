#!/usr/bin/env python3
"""Symbolic unit endpoint closing the expanded rational terminal space."""

from __future__ import annotations

import argparse
import sympy as sp


z = sp.symbols("z")


def audit(s):
    upper = sp.expand(z ** (2 * s + 1) * (2 + z) ** s * (1 + z) ** s)
    lower = sp.expand(z ** (2 * s) * (2 + z) ** s * (1 + z) ** (s + 1))
    matrix = sp.Matrix([
        [upper.coeff(z, 4 * s), lower.coeff(z, 4 * s)],
        [upper.coeff(z, 4 * s + 1), lower.coeff(z, 4 * s + 1)],
    ])
    expected = sp.Matrix([[3 * s, 3 * s + 1], [1, 1]])
    assert matrix == expected
    assert matrix.det() == -1
    return {"s": s, "matrix": matrix.tolist(), "determinant": -1,
            "slope": -s * s + s + 1, "degree_cap": 4 * s + 1}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=list(range(2, 21)))
    args = parser.parse_args()
    for value in args.s:
        print(audit(value))

