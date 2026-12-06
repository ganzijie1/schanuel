#!/usr/bin/env python3
"""Exact checks for Note 2137's kernel-covolume formula."""

from __future__ import annotations

import itertools
import math

import sympy as sp


examples = [
    sp.Matrix([[2, 4, 6]]),
    sp.Matrix([[1, 2, 3], [0, 2, 4]]),
    sp.Matrix([[2, 0, 2, 4], [0, 3, 3, 6]]),
    sp.Matrix([[1, 2, 0, 3, 1], [0, 1, 4, 2, 2], [2, 0, 1, 1, 3]]),
]

for B in examples:
    k, m = B.shape
    assert B.rank() == k and k < m
    minors = []
    for columns in itertools.combinations(range(m), k):
        minors.append(abs(int(B[:, columns].det())))
    delta = 0
    for value in minors:
        delta = math.gcd(delta, value)
    assert delta > 0

    gram = int((B * B.T).det())
    predicted_squared = sp.Rational(gram, delta**2)

    # The rational nullspace, cleared columnwise, spans a sublattice.  Its
    # primitive wedge is obtained by dividing the gcd of maximal minors.
    raw_vectors = []
    for vector in B.nullspace():
        denominator = sp.ilcm(*[term.q for term in vector])
        raw_vectors.append((denominator * vector).applyfunc(int))
    N = sp.Matrix.hstack(*raw_vectors)
    rank = m - k
    wedge_coordinates = []
    for rows in itertools.combinations(range(m), rank):
        wedge_coordinates.append(int(N[list(rows), :].det()))
    content = 0
    for value in wedge_coordinates:
        content = math.gcd(content, abs(value))
    primitive_norm_squared = sum((value // content) ** 2
                                 for value in wedge_coordinates)
    assert primitive_norm_squared == predicted_squared

print("PASS: Note 2137 saturated-kernel Pluecker covolume")
