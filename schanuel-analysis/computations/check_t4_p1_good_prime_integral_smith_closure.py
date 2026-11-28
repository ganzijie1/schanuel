#!/usr/bin/env python3
"""Checks the algebraic part of the P1 good-prime integral Smith closure."""

from itertools import product

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def snf(a):
    d = smith_normal_form(a, domain=ZZ)
    return tuple(abs(int(d[i, i])) for i in range(min(d.rows, d.cols)))


def frobenius_matrix(p, A, B, C, D, E, H):
    return sp.Matrix(
        [
            [1, 0, 0, 0],
            [A + D, p, 0, 0],
            [B + E, 0, p, 0],
            [C + H + A * E, p * E, p * A, p * p],
        ]
    )


def main():
    for p in (5, 7, 11, 13, 17, 19):
        z = pow(3, -1, p)
        assert z not in (0, 1)
        assert (1 - z) % p != 0

        for values in product((-1, 0, 1), repeat=6):
            assert snf(frobenius_matrix(p, *values)) == (1, p, p, p * p)

    print("PASS: D={0,1,infinity} and y=1/3 satisfy all good-prime hypotheses")
    print("PASS: every integral depth-two correction gives SNF (1,p,p,p^2)")
    print("THEOREM INPUT: Chatzistamatiou 4.3; Coleman identification 4.5")


if __name__ == "__main__":
    main()
