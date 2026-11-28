#!/usr/bin/env python3
"""Checks the integral triangular-Frobenius Smith lemma for Heisenberg torsors."""

from itertools import product

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


def snf(a: sp.Matrix) -> tuple[int, ...]:
    d = smith_normal_form(a, domain=ZZ)
    return tuple(abs(int(d[i, i])) for i in range(min(d.rows, d.cols)))


def matrix(p, A, B, C, D, E, H):
    return sp.Matrix(
        [
            [1, 0, 0, 0],
            [A + D, p, 0, 0],
            [B + E, 0, p, 0],
            [C + H + A * E, p * E, p * A, p * p],
        ]
    )


def main():
    p, A, B, C, D, E, H = sp.symbols("p A B C D E H")

    # Direct ordered-Heisenberg multiplication: l * delta_p(g) * r.
    x, y, z = sp.symbols("x y z")
    after_left = (A + p * x, B + p * y, C + p * p * z + A * p * y)
    transformed = (
        after_left[0] + D,
        after_left[1] + E,
        after_left[2] + H + after_left[0] * E,
    )
    expected = (
        p * x + A + D,
        p * y + B + E,
        p * p * z + p * E * x + p * A * y + C + H + A * E,
    )
    assert all(sp.expand(a - b) == 0 for a, b in zip(transformed, expected))

    # Integral elementary operations reduce to p*[[1,0,0],[0,1,0],[E,A,p]].
    symbolic = matrix(p, A, B, C, D, E, H)
    cleared = symbolic.copy()
    cleared[1, :] -= (A + D) * cleared[0, :]
    cleared[2, :] -= (B + E) * cleared[0, :]
    cleared[3, :] -= (C + H + A * E) * cleared[0, :]
    assert cleared[1:, 1:] == p * sp.Matrix([[1, 0, 0], [0, 1, 0], [E, A, p]])

    # Exhaustive small integral translations give the asserted global SNF.
    for prime in (2, 3, 5, 7):
        for values in product(range(-2, 3), repeat=6):
            m = matrix(prime, *values)
            assert snf(m) == (1, prime, prime, prime * prime)

    # A nonintegral endpoint coordinate can destroy the second local factor:
    # encode E=1/p directly through the integral coefficient pE=1.
    bad = sp.Matrix([[1, 0, 0, 0], [0, 5, 0, 0], [0, 0, 5, 0], [0, 1, 0, 25]])
    assert snf(bad) == (1, 1, 5, 125)

    print("PASS: endpoint translations force p-divisible central mixing")
    print("PASS: every integral translated Frobenius has SNF (1,p,p,p^2)")
    print("PASS: nonintegral correction can destroy the Smith profile")


if __name__ == "__main__":
    main()
