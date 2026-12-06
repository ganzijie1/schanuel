"""Exact finite-dimensional checks for Note 1580."""

import sympy as sp


def tangent_check():
    # Two transverse subspaces of dimensions 3 and 2 in a 6-dimensional space.
    d = sp.Matrix.hstack(
        sp.Matrix([1, 0, 0, 1, 0, 0]),
        sp.Matrix([0, 1, 0, 0, 1, 0]),
        sp.Matrix([0, 0, 1, 0, 0, 1]),
    )
    v = sp.Matrix.hstack(
        sp.Matrix([1, 1, 0, 0, 0, 0]),
        sp.Matrix([0, 1, 1, 1, 0, 0]),
    )
    joined = d.row_join(v)
    assert joined.rank() == 5
    conormal = joined.T.nullspace()
    assert len(conormal) == 1
    ell = conormal[0]
    assert (ell.T * d) == sp.zeros(1, 3)
    assert (ell.T * v) == sp.zeros(1, 2)


def exponential_polynomial_check(max_poly_degree=3, max_frequency=3):
    # The Wronskian at zero of x^k exp(jx), 0<=k,j<=bounds, is confluent
    # Vandermonde and must have full rank.  This is a finite exact shadow of
    # exponential-polynomial independence.
    columns = []
    for j in range(max_frequency + 1):
        for k in range(max_poly_degree + 1):
            columns.append((j, k))
    size = len(columns)
    matrix = sp.zeros(size, size)
    for derivative in range(size):
        for column, (j, k) in enumerate(columns):
            if derivative >= k:
                matrix[derivative, column] = (
                    sp.factorial(derivative)
                    / sp.factorial(derivative - k)
                    * j ** (derivative - k)
                )
    assert matrix.rank() == size


if __name__ == "__main__":
    tangent_check()
    exponential_polynomial_check()
    print("PASS: tangent conormal and exponential-polynomial checks")
