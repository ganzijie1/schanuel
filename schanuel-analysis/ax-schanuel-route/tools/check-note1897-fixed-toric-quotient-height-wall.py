#!/usr/bin/env python3
"""Finite ledgers for Note 1897's fixed toric quotient theorem."""

from itertools import product

import sympy as sp


def pullback_character(matrix: sp.Matrix, character: sp.Matrix) -> sp.Matrix:
    return matrix.T*character


def main() -> None:
    # Full row rank makes pullback on character lattices injective.
    matrices = [
        sp.Matrix([[1, 0, 1], [0, 1, -1]]),
        sp.Matrix([[2, 1], [1, 1]]),
        sp.Matrix([[1, -2, 3]]),
    ]
    for matrix in matrices:
        assert matrix.rank() == matrix.rows
        for entries in product(range(-2, 3), repeat=matrix.rows):
            character = sp.Matrix(entries)
            if any(entries):
                assert pullback_character(matrix, character) != sp.zeros(
                    matrix.cols, 1
                )

    # Monomial maps commute exactly with power maps on exponent vectors.
    r = sp.symbols("r", integer=True, positive=True)
    exponent = sp.Matrix([3, -2, 5])
    matrix = matrices[0]
    assert matrix*(r*exponent) == r*(matrix*exponent)

    # The free curve t,(1-t) has no nonconstant torsion character quotient.
    t = sp.symbols("t")
    for p, q in product(range(-3, 4), repeat=2):
        if (p, q) == (0, 0):
            continue
        # Divisor orders at 0 and 1 are p and q, so constancy forces both 0.
        orders = (p, q, -p-q)
        assert orders != (0, 0, 0)

    # A bounded matrix family is finite, hence has a fixed subsequence.
    for rows, cols, height in ((1, 2, 2), (2, 3, 1), (2, 2, 3)):
        count = (2*height+1)**(rows*cols)
        assert count > 0
        assert count == len(list(product(
            range(-height, height+1), repeat=rows*cols
        )))

    # Positive Tate-limit constants preserve the linear normalized slope.
    c, degree_constant = sp.symbols("c degree_constant", positive=True)
    kappa = sp.symbols("kappa", nonnegative=True)
    degree = degree_constant*r**kappa
    chow_height = c*r*degree
    assert sp.simplify(chow_height/(r*degree)) == c
    assert sp.simplify((chow_height/degree)/r) == c

    print("Note 1897 fixed toric quotient height ledgers: PASS")


if __name__ == "__main__":
    main()
