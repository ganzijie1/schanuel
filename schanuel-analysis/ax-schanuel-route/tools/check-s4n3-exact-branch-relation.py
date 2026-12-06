#!/usr/bin/env python3
"""Exact Q audit of the vanishing 3x3 branch at (s,n)=(4,3).

The first three closed Ferrers quotient coordinates are the boundary
coordinates (33,5), (32,4), (31,3).  This script computes their level
1 -> 2 normalized source increments directly from the original coefficient
formula, with Fraction arithmetic (no finite field and no determinant-only
test).
"""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial

import sympy as sp


B = 29
ROWS = ((33, 5), (32, 4), (31, 3))


def stirling2(n: int, k: int) -> int:
    return sum((-1)**(k-j)*comb(k, j)*j**n for j in range(k+1)) // factorial(k)


def source_multiplier(u: int, h: int) -> Fraction:
    if u == 0:
        return Fraction(h == 0)
    return Fraction(factorial(u)*stirling2(u+h, u), factorial(u+h))


def coefficient(kind: tuple[int, int, int], deficit: int, degree: int) -> Fraction:
    """[t^degree w^deficit] of the original endpoint generator."""
    a, r, v = kind
    answer = Fraction()
    for alpha in range(r+1):
        for ell in range(v, degree+1):
            beta = degree-r-alpha-ell
            if beta < 0 or deficit != a+r+alpha+beta+2*ell:
                continue
            if a == 0 and beta:
                continue
            negative_binomial = (1 if beta == 0 else
                                 (-1)**beta*comb(a+beta-1, beta))
            answer += Fraction(comb(r, alpha)*2**(r-alpha)
                               * negative_binomial*factorial(v)
                               * stirling2(ell, v), factorial(ell))
    return answer


def source_change(level: int) -> sp.Matrix:
    return sp.Matrix(B, B, lambda i, j: (
        sp.Rational(source_multiplier(j, i-j).numerator,
                    source_multiplier(j, i-j).denominator)
        if 0 <= i-j <= level else 0))


def normalized_entry(level: int, q: int, d: int, output_u: int,
                     kind: tuple[int, int, int]) -> sp.Rational:
    inverse = source_change(level).inv()
    answer = sp.Rational(0)
    for input_u in range(B):
        k = q-input_u
        if k < 0:
            continue
        raw = sum((source_multiplier(input_u, h)
                   * coefficient(kind, d, k-h)
                   for h in range(min(level, k)+1)), Fraction())
        answer += sp.Rational(raw.numerator, raw.denominator)*inverse[input_u, output_u]
    return sp.factor(answer)


def increment(q: int, d: int, kind: tuple[int, int, int]) -> sp.Rational:
    return sp.factor(normalized_entry(2, q, d, 1, kind)
                     - normalized_entry(1, q, d, 1, kind))


if __name__ == "__main__":
    # Interleaved A3 columns: (1,2,0,0), (1,1,0,1), (1,1,0,0).
    kinds = ((2, 0, 0), (1, 0, 1), (1, 0, 0))
    matrix = sp.Matrix([[increment(q, d, kind) for kind in kinds]
                        for q, d in ROWS])

    X = sp.Rational(99659662818147728886526015625, 247669456896)
    Y = sp.Rational(11720699877885915578421348265625, 10319560704)
    assert list(matrix[:, 1]) == [-X, X, -X]
    assert list(matrix[:, 2]) == [Y, -Y, Y]

    P = 6266270453335456431763032
    D = 2220055141093440532105
    assert sp.factor(Y/X) == sp.Rational(P, D)
    dependency = D*matrix[:, 2] + P*matrix[:, 1]
    assert dependency == sp.zeros(3, 1)
    # Equivalently, after the alternating row gauge the three rows are an
    # affine (degree-one) jet, so its second finite difference is zero.
    assert matrix[0, :] + 2*matrix[1, :] + matrix[2, :] == sp.zeros(1, 3)
    assert matrix.det() == 0

    print("rows:", ROWS)
    print("interleaved source columns:", kinds)
    print("A3 =")
    print(matrix)
    print(f"exact column relation: {D}*C_(1,1,0,0) + "
          f"{P}*C_(1,1,0,1) = 0")
    print("exact row relation: R_(33,5) + 2*R_(32,4) + R_(31,3) = 0")
    print("PASS: branch_3x3 vanishes over Q by an explicit column relation")
