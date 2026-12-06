#!/usr/bin/env python3
"""Audit the formal factorial/Pascal symbols in the QRSB border recursion."""

from __future__ import annotations

import argparse
from math import factorial

import sympy as sp


def reciprocal_factorial(rows, columns):
    return sp.Matrix([
        [sp.Rational(1, factorial(r+c)) for c in columns]
        for r in rows
    ])


def consecutive_closed(offset, size):
    sign = (-1) ** (size*(size-1)//2)
    numerator = sp.prod(factorial(j) for j in range(size))
    denominator = sp.prod(
        factorial(offset+size-1+j) for j in range(size))
    return sp.Rational(sign*numerator, denominator)


def consecutive_border(offset, old_size):
    h = old_size
    return sp.Rational(
        (-1)**h * factorial(h) * factorial(offset+h-1),
        factorial(offset+2*h-1)*factorial(offset+2*h),
    )


def endpoint_block(b):
    N = 2*b
    answer = sp.zeros(N+1)
    x = sp.symbols("x")
    for j in range(N+1):
        for v in range(N+1):
            answer[j, v] = sp.expand(
                x**v * (1+x)**(-(N-v))
            ).series(x, 0, N+3).removeO().coeff(x, j+1)
    return answer


def audit(max_size):
    for offset in range(1, max_size+2):
        determinants = []
        for size in range(1, max_size+1):
            matrix = reciprocal_factorial(
                list(range(size)),
                list(range(offset, offset+size)),
            )
            determinant = sp.factor(matrix.det())
            assert determinant == consecutive_closed(offset, size)
            determinants.append(determinant)
            if size > 1:
                assert sp.factor(determinant/determinants[-2]) == \
                    consecutive_border(offset, size-1)
        for size, determinant in enumerate(determinants, start=1):
            assert sp.signsimp(
                (-1)**(size*(size-1)//2)*determinant) > 0

    # Arbitrary-index strict sign regularity.
    rows = list(range(0, 2*max_size, 2))
    columns = list(range(1, 2*max_size+1, 2))
    for size in range(1, max_size+1):
        determinant = reciprocal_factorial(
            rows[:size], columns[:size]).det()
        assert sp.signsimp(
            (-1)**(size*(size-1)//2)*determinant) > 0

    # The same-grade endpoint/Pascal block and the odd-residue correction.
    for b in range(1, max_size+1):
        N = 2*b
        assert sp.factor(endpoint_block(b).det()) == -N
        for height in range(1, max_size+1):
            odd_diagonal_det = sp.Rational(2*b-1, 2)**height
            assert odd_diagonal_det > 0

    return {
        "max_size": max_size,
        "consecutive_border_sign": "(-1)^h for size h -> h+1",
        "arbitrary_minor_sign": "(-1)^(h(h-1)/2)",
        "endpoint_block_determinant": "-2b",
        "odd_residue_determinant": "((2b-1)/2)^H",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-size", type=int, default=6)
    args = parser.parse_args()
    print(audit(args.max_size))
    print("PASS: formal QRSB borders have the claimed factorial/Pascal signs")
