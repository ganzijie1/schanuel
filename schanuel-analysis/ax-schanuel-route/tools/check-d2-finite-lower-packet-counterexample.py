#!/usr/bin/env python3
"""Exact Q counterexample to using inverse packets as lower Toeplitz pivots."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial

import sympy as sp
from sympy.functions.combinatorial.numbers import stirling


def coefficient(kind: tuple[int, int, int], d: int, k: int) -> Fraction:
    """[t^k w^d] of the exact active symbol g_(a,r,v)."""
    a, r, v = kind
    if k < 0:
        return Fraction(0)
    answer = Fraction(0)
    for i in range(r + 1):
        first = comb(r, i) * 2 ** (r - i)
        for j in range(k + 1):
            if a == 0:
                second = 1 if j == 0 else 0
            else:
                second = (-1) ** j * comb(a + j - 1, j)
            ell = k - r - i - j
            if ell < 0 or not second:
                continue
            if v == 0:
                third = Fraction(1) if ell == 0 else Fraction(0)
            elif ell >= v:
                third = Fraction(
                    factorial(v) * int(stirling(ell, v, kind=2)),
                    factorial(ell),
                )
            else:
                third = Fraction(0)
            if a + r + i + j + 2 * ell == d:
                answer += first * second * third
    return answer


def column(source_u: int, kind: tuple[int, int, int], q_stop: int,
           d_stop: int) -> list[Fraction]:
    return [coefficient(kind, d, q - source_u)
            for q in range(q_stop) for d in range(2, d_stop)]


def main() -> None:
    # Page s=1 has B=5,R=8.  These are the nested packet columns through T2.
    labels = [
        (1, (1, 1, 0)),                 # square Q_0
        (2, (2, 0, 0)), (2, (2, 1, 0)),  # T_1
        (3, (3, 0, 0)),                 # top part of T_2
        (3, (0, 0, 1)), (3, (1, 0, 1)),  # low pair of T_2
    ]
    columns = [column(u, kind, 5, 8) for u, kind in labels]
    matrix = sp.Matrix.hstack(*[sp.Matrix(c) for c in columns])
    prefix_ranks = [matrix[:, :j].rank() for j in range(1, 7)]
    assert prefix_ranks == [1, 2, 3, 3, 4, 5]

    relation = sp.Matrix([3, -6, -4, -1, 0, 0])
    assert matrix * relation == sp.zeros(matrix.rows, 1)

    z = sp.Symbol("z")
    exact_series = (
        3 * z**2 * (2 + z) / (1 + z)
        - 6 * z**2 / (1 + z)**2
        - 4 * z**3 * (2 + z) / (1 + z)**2
        - z**3 / (1 + z)**3
    )
    assert sp.factor(exact_series) == -z**5 / (1 + z)**3

    # It is a finite-cutoff relation only.  Its first nonzero output is the
    # first wall row q=B, d=5, with coefficient -1.
    spill = {}
    for q in range(5, 10):
        for d in range(2, 12):
            value = sum(relation[j] * coefficient(kind, d, q - u)
                        for j, (u, kind) in enumerate(labels))
            if value:
                spill[(q, d)] = sp.Rational(value.numerator,
                                             value.denominator)
    assert next(iter(spill.items())) == ((5, 5), -1)
    assert [spill[(q, q)] for q in range(5, 10)] == [-1, 3, -6, 10, -15]

    print("prefix ranks:", prefix_ranks)
    print("exact lower relation: 3*C1 - 6*C2 - 4*C3 - C4 = 0")
    print("formal tail: -(tw)^5/(1+tw)^3")
    print("first omitted output:", next(iter(spill.items())))
    print("PASS over Q: packet filtration is kernel/wall, not a lower pivot board")


if __name__ == "__main__":
    main()
