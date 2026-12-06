#!/usr/bin/env python3
"""Exact checks for Notes 446--447."""

from itertools import combinations
from math import comb, gcd

import sympy as sp


def hasse_monomial(q, r, center):
    if r > q:
        return 0
    return comb(q, r) * center ** (q - r)


def maximal_minor_gcd(matrix, width):
    values = []
    for rows in combinations(range(matrix.rows), width):
        values.append(abs(int(matrix[list(rows), :].det())))
    result = 0
    for value in values:
        result = gcd(result, value)
    return result


def check_two_center_identity():
    z, w = sp.symbols("z w")
    for p in (2, 3, 5, 7):
        rows = [
            [hasse_monomial(q, r, z) for q in range(p + 1)]
            for r in range(p)
        ]
        rows.append([w**q for q in range(p + 1)])
        determinant = sp.factor(sp.Matrix(rows).det())
        assert sp.expand(determinant - (w - z) ** p) == 0


def check_cartier_restoration():
    for p in (2, 3, 5, 7, 11):
        for q in range(p):
            truncated = sp.Matrix([[1, 1], [q, q + p]])
            assert truncated.det() == p

            complete = sp.Matrix(
                [
                    [1, 1],
                    [q, q + p],
                    [0, comb(q + p, p)],
                ]
            )
            assert maximal_minor_gcd(complete, 2) == 1

        exponents = list(range(p - 1)) + [p]
        truncated = sp.Matrix(
            [
                [hasse_monomial(q, r, 1) for q in exponents]
                for r in range(p)
            ]
        )
        assert abs(int(truncated.det())) == p

        complete = sp.Matrix(
            [
                [hasse_monomial(q, r, 1) for q in exponents]
                for r in range(p + 1)
            ]
        )
        assert maximal_minor_gcd(complete, p) == 1


if __name__ == "__main__":
    check_two_center_identity()
    check_cartier_restoration()
    print("Cartier-box and two-center Hasse checks passed.")
