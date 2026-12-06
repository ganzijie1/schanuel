#!/usr/bin/env python3
"""Verify the Smith factors of the Bernstein-to-monomial change."""

from __future__ import annotations

import argparse

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def factors(degree: int):
    x = sp.symbols("x")
    columns = []
    for k in range(degree + 1):
        polynomial = sp.Poly((x - 1) ** k * (x + 1) ** (degree - k), x)
        columns.append(
            sp.Matrix([polynomial.coeff_monomial(x**j) for j in range(degree + 1)])
        )
    smith = smith_normal_form(sp.Matrix.hstack(*columns), domain=ZZ)
    return [abs(int(smith[i, i])) for i in range(degree + 1)]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=list(range(1, 9)))
    args = parser.parse_args()
    for degree in args.degrees:
        actual = factors(degree)
        expected = [2**i for i in range(degree + 1)]
        assert actual == expected
        print({"degree": degree, "smith": actual})


if __name__ == "__main__":
    main()
