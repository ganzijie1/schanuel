#!/usr/bin/env python3
"""Exact top-symbol multiplication for a proper checkerboard."""

from __future__ import annotations

import argparse

import sympy as sp


def monomials_through(degree: int):
    return [(a, d - a) for d in range(degree + 1) for a in range(d + 1)]


def top_space(degree: int, parity: int):
    d = degree - 1
    points = [
        (i - j, i + j)
        for i in range(2, degree + 1)
        for j in range(degree + 1)
        if (i - j) % 2 == parity
    ]
    monomials = monomials_through(d)
    evaluation = sp.Matrix(
        [[s**a * r**b for a, b in monomials] for s, r in points]
    )
    kernel = evaluation.nullspace()
    top_offset = len(monomials_through(d - 1))
    top = sp.Matrix.hstack(*(vector[top_offset:, :] for vector in kernel)).T
    reduced, _ = top.rref()
    basis = [row for row in reduced.tolist() if any(row)]
    return sp.Matrix(basis)


def multiplication_data(degree: int, parity: int):
    top = top_space(degree, parity)
    columns = []
    for row in top.tolist():
        by_r = [sp.Integer(0)] + row
        by_s = row + [sp.Integer(0)]
        columns.extend((by_r, by_s))
    matrix = sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))
    pivots = [next(i for i, value in enumerate(row) if value) for row in top.tolist()]
    result = {
        "dimension": top.rows,
        "pivots": pivots,
        "rank": matrix.rank(),
        "shape": matrix.shape,
    }
    if matrix.rows == matrix.cols:
        determinant = sp.factor(matrix.det())
        result["determinant"] = determinant
        numerator, denominator = sp.fraction(abs(determinant))
        result["factorization"] = {
            "numerator": sp.factorint(int(numerator)),
            "denominator": sp.factorint(int(denominator)),
        }
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=list(range(3, 10)))
    args = parser.parse_args()
    for degree in args.degrees:
        for parity in (0, 1):
            print(f"L={degree} parity={parity} {multiplication_data(degree, parity)}")


if __name__ == "__main__":
    main()
