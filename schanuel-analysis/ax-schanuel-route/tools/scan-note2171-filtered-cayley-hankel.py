#!/usr/bin/env python3
"""Exact content scan for the operator-level filtered Cayley Hankel pencil."""

from __future__ import annotations

from fractions import Fraction
from math import comb, gcd, log

import mpmath as mp
from flint import fmpq_poly, fmpz_mat


def odd_lcm(k: int) -> int:
    """lcm(1,3,...,2k-1)."""
    answer = 1
    for value in range(1, 2*k, 2):
        answer = answer*value//gcd(answer, value)
    return answer


def scaled_tail_form(q: int, n: int) -> tuple[int, Fraction]:
    """q^(2n+1) times the Cayley tail: A*L+B."""
    A = q**(2*n+1)
    B = Fraction(0)
    for r in range(n):
        B -= Fraction(2*q**(2*(n-r)), 2*r+1)
    return A, B


def filtered_form(q: int, n: int, h: int) -> tuple[int, Fraction]:
    A = 0
    B = Fraction(0)
    for a in range(h+1):
        sign = -1 if a % 2 else 1
        coefficient = sign*comb(h, a)
        aa, bb = scaled_tail_form(q, n+a)
        A += coefficient*aa
        B += coefficient*bb
    assert A == q**(2*n+1)*(1-q*q)**h
    assert (B*odd_lcm(n+h)).denominator == 1
    return A, B


def determinant_polynomial(c0, c1):
    m = len(c0)
    values = [int(fmpz_mat([[c0[i][j]+x*c1[i][j]
                             for j in range(m)] for i in range(m)]).det())
              for x in range(m+1)]
    differences, layer = [], values
    while layer:
        differences.append(layer[0])
        layer = [layer[j+1]-layer[j] for j in range(len(layer)-1)]
    x = fmpq_poly([0, 1])
    choose = fmpq_poly([1])
    polynomial = fmpq_poly([])
    for j, value in enumerate(differences):
        if j:
            choose = choose*(x-(j-1))/j
        polynomial += value*choose
    coefficients = [int(value.p) for value in polynomial.coeffs()]
    assert all(value.q == 1 for value in polynomial.coeffs())
    content = 0
    for value in coefficients:
        content = gcd(content, abs(value))
    return tuple(value//content for value in coefficients), content


def packet(q: int, m: int, n: int, h: int):
    c0 = [[0]*m for _ in range(m)]
    c1 = [[0]*m for _ in range(m)]
    deltas = []
    for j in range(m):
        delta = odd_lcm(n+m-1+j+h)
        deltas.append(delta)
        for i in range(m):
            A, B = filtered_form(q, n+i+j, h)
            assert (delta*B).denominator == 1
            c1[i][j] = delta*A
            c0[i][j] = int(delta*B)
    primitive, content = determinant_polynomial(c0, c1)
    denominator_product = 1
    for delta in deltas:
        denominator_product *= delta

    L = mp.log(mp.mpf(q+1)/(q-1))
    moment_matrix = mp.matrix(m)
    for i in range(m):
        for j in range(m):
            A, B = filtered_form(q, n+i+j, h)
            moment_matrix[i, j] = mp.mpf(A)*L + mp.mpf(B.numerator)/B.denominator
    determinant = mp.det(moment_matrix)
    assert determinant > 0
    primitive_log = mp.log(determinant)+mp.log(denominator_product)-mp.log(content)
    return {
        "q": q, "m": m, "n": n, "h": h,
        "content": content,
        "recovery": (log(content)/log(denominator_product)
                     if content > 1 else 0.0),
        "energy": float(primitive_log/(m*m)),
        "degree": len(primitive)-1,
    }


def main() -> None:
    mp.mp.dps = 300
    for q in (2, 3):
        for m in range(2, 9):
            records = []
            for nr in (0, 1, 2, 4):
                n = max(1, nr*m)
                for hr in (0, 1, 2):
                    records.append(packet(q, m, n, hr*m))
            records.sort(key=lambda item: item["energy"])
            print("q", q, "m", m)
            for record in records[:5]:
                print(record)


if __name__ == "__main__":
    main()
