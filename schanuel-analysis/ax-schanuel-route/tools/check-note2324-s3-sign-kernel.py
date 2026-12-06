#!/usr/bin/env python3
"""Check the sign-isotypic kernel of the dilogarithmic S3 operator."""

from math import comb

import sympy as sp


def matrices(degree):
    size = degree+1
    reflection_zero_one = sp.zeros(size)
    reflection_one_infinity = sp.zeros(size)
    for column in range(size):
        # X -> Y-X, Y -> Y.
        for row in range(column+1):
            reflection_zero_one[row, column] = (-1)**row*comb(column, row)
        # X -> X, Y -> X-Y.
        for row in range(column, size):
            reflection_one_infinity[row, column] = (
                (-1)**(degree-row)*comb(degree-column, row-column)
            )
    return reflection_zero_one, reflection_one_infinity


def sign_multiplicity(degree):
    transposition_character = 1 if degree % 2 == 0 else 0
    cycle_character = (1, -1, 0)[degree % 3]
    numerator = degree+1-3*transposition_character+2*cycle_character
    assert numerator % 6 == 0
    return numerator//6


# Three complete periods modulo 6 are enough to audit the matrix model; the
# all-degree assertion itself is the character calculation above.
for degree in range(19):
    first, second = matrices(degree)
    assert first*first == sp.eye(degree+1)
    assert second*second == sp.eye(degree+1)
    operator = sp.eye(degree+1)-first+2*second
    assert degree+1-operator.rank() == sign_multiplicity(degree)

print("note2324 S3 target operator kernel equals the sign multiplicity")
