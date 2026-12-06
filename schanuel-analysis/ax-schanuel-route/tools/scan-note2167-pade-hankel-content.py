#!/usr/bin/env python3
"""Exact Hankel-content scan for the symmetric beta-resolvent forms."""

from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from math import gcd, lcm, log

import mpmath as mp
import sympy as sp
from flint import fmpq_poly, fmpz_mat

u = sp.symbols("u")


def lcm_upto(n: int) -> int:
    answer = 1
    for j in range(1, n + 1):
        answer = answer * j // gcd(answer, j)
    return answer


@lru_cache(maxsize=None)
def linear_form(n: int) -> tuple[int, Fraction]:
    numerator = sp.Poly((u - 1) ** n * (2 - u) ** n, u)
    terms = {degree[0] - n - 1: int(coefficient)
             for degree, coefficient in numerator.terms()}
    A = terms.get(-1, 0)
    B = Fraction(0)
    for exponent, coefficient in terms.items():
        if exponent == -1:
            continue
        endpoint = Fraction(2) ** (exponent + 1) - 1
        B += coefficient * endpoint / (exponent + 1)
    return A, B


def determinant_polynomial(c0, c1):
    m = len(c0)
    values = [int(fmpz_mat([[c0[i][j] + x * c1[i][j]
                             for j in range(m)] for i in range(m)]).det())
              for x in range(m + 1)]
    differences, layer = [], values
    while layer:
        differences.append(layer[0])
        layer = [layer[j + 1] - layer[j] for j in range(len(layer) - 1)]
    x = fmpq_poly([0, 1])
    choose = fmpq_poly([1])
    polynomial = fmpq_poly([])
    for j, value in enumerate(differences):
        if j:
            choose = choose * (x - (j - 1)) / j
        polynomial += value * choose
    coefficients = [int(value.p) for value in polynomial.coeffs()]
    assert all(value.q == 1 for value in polynomial.coeffs())
    content = 0
    for value in coefficients:
        content = gcd(content, abs(value))
    primitive = tuple(value // content for value in coefficients)
    return primitive, content


def packet(m: int, n: int):
    top = n + 2 * (m - 1)
    c0 = [[0] * m for _ in range(m)]
    c1 = [[0] * m for _ in range(m)]
    column_denominators = []
    for j in range(m):
        delta = 1
        for i in range(m):
            _, B = linear_form(n + i + j)
            delta = lcm(delta, B.denominator)
        column_denominators.append(delta)
        for i in range(m):
            A, B = linear_form(n + i + j)
            assert (B * delta).denominator == 1
            c1[i][j] = delta * A
            c0[i][j] = int(B * delta)
    primitive, content = determinant_polynomial(c0, c1)
    denominator_product = 1
    for delta in column_denominators:
        denominator_product *= delta

    # Evaluate the positive moment determinant itself.  Polynomial
    # evaluation near log(2) suffers catastrophic cancellation already at
    # modest orders, whereas the moment matrix is positive definite.
    moments = []
    for k in range(n, top + 1):
        A, B = linear_form(k)
        moments.append(mp.mpf(A) * mp.log(2) + mp.mpf(B.numerator) / B.denominator)
    moment_matrix = mp.matrix([[moments[i + j] for j in range(m)]
                               for i in range(m)])
    moment_determinant = mp.det(moment_matrix)
    assert moment_determinant > 0
    primitive_logabs = (mp.log(denominator_product) - mp.log(content)
                        + mp.log(moment_determinant))
    return {
        "m": m,
        "n": n,
        "top": top,
        "column_denominators": tuple(column_denominators),
        "denominator_product": denominator_product,
        "content": content,
        "recovery": (log(content) / log(denominator_product)
                     if content > 1 and denominator_product > 1 else 0.0),
        "energy": float(primitive_logabs / (m * top)),
        "degree": len(primitive) - 1,
    }


def main() -> None:
    mp.mp.dps = 300
    for m in range(2, 9):
        records = []
        for ratio in (0, 1, 2, 3, 4):
            n = max(1, ratio * m)
            records.append(packet(m, n))
        print("m", m)
        for record in records:
            print(record)


if __name__ == "__main__":
    main()
