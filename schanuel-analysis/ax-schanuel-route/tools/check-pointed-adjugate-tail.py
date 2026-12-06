#!/usr/bin/env python3
"""Audit the all-s pointed odd adjugate-tail formula of Note 1097."""

from __future__ import annotations

from math import factorial

import sympy as sp


def stirling2(h: int, v: int) -> int:
    if h < v:
        return 0
    return sum((-1)**(v-k) * sp.binomial(v, k) * k**h
               for k in range(v+1)) // factorial(v)


def pointed_columns(s: int):
    multiplicities = [2*s] + [2*(s-v)+1 for v in range(1, s+1)]
    return ([(v, j) for v, multiplicity in enumerate(multiplicities)
             for j in range(multiplicity)], multiplicities)


def entry(row: int, column: tuple[int, int]):
    v, j = column
    h = row-j
    if h < 0:
        return 0
    return sp.Rational(factorial(v)*stirling2(h, v), factorial(h))


def confluent_product(multiplicities: list[int]):
    size = sum(multiplicities)
    numerator = sp.prod(factorial(j)
                        for multiplicity in multiplicities
                        for j in range(multiplicity))
    denominator = sp.prod(factorial(i) for i in range(size))
    cross = sp.prod((v-u)**(multiplicities[u]*multiplicities[v])
                    for u in range(len(multiplicities))
                    for v in range(u+1, len(multiplicities)))
    return sp.Rational(numerator, denominator)*cross


def repeated_elementary(s: int, degree: int):
    z = sp.symbols("z")
    polynomial = sp.Integer(1)
    for v in range(1, s+1):
        polynomial *= (1+v*z)**(2*(s-v)+1)
    return sp.expand(polynomial).coeff(z, degree)


def audit(s: int):
    N = (s+1)**2
    K = N-1
    columns, multiplicities = pointed_columns(s)
    base = confluent_product(multiplicities)
    assert len(columns) == K

    reports = []
    for i in range(N):
        rows = [row for row in range(N) if row != i]
        matrix = sp.Matrix(K, K, lambda r, c: entry(rows[r], columns[c]))
        determinant = matrix.det(method="domain-ge")
        degree = K-i
        expected = (base * sp.Rational(factorial(i), factorial(K))
                    * repeated_elementary(s, degree))
        assert determinant == expected
        reports.append((i, determinant != 0))

    assert [i for i, nonzero in reports if nonzero] == list(range(2*s, N))
    return {"s": s, "first_nonzero_i": 2*s,
            "nonzero_tail_length": N-2*s}


def local_pair_audit():
    d, t, w = sp.symbols("d t w")
    matrix = sp.Matrix([[1, 1], [-d, -(d-2)]])
    assert matrix.det() == 2

    # The exact aligned-column difference before the common z^(d-2).
    quotient = ((sp.exp(t*w**2)-1)/t
                -w**2/(1+t*w)**2)
    first_symbol = sp.expand(sp.series(quotient, t, 0, 2).removeO()).coeff(t)
    assert first_symbol == 2*w**3+sp.Rational(1, 2)*w**4


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("pages", nargs="*", type=int, default=[1, 2, 3, 4])
    args = parser.parse_args()
    local_pair_audit()
    for page in args.pages:
        print(audit(page), flush=True)
    print("PASS: every pointed odd cofactor equals the stated confluent "
          "Vandermonde times a repeated-node elementary symmetric factor")
