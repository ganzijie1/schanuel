#!/usr/bin/env python3
"""Checks for Note 2222's two-marker Hermite separation."""

from itertools import product

import sympy as sp


x0, x1, u0, u1 = sp.symbols("x0 x1 u0 u1")


def coefficient(poly, center, q):
    shifted = sp.expand(poly.subs({x0: center[0] + u0,
                                   x1: center[1] + u1}))
    return sp.Poly(shifted, u0, u1).coeff_monomial(u0**q[0]*u1**q[1])


R, B = (0, 1), (1, 0)
for cutoff in range(1, 6):
    indices = [(2*i, 2*j) for i, j in product(range(cutoff), repeat=2)]
    relation = [x0**q[0]*x1**(q[1] + 1) for q in indices]
    beta = [x0**(q[0] + 1)*x1**q[1] for q in indices]

    for q in indices:
        for poly in beta:
            assert coefficient(poly, R, q) == 0
        for poly in relation:
            assert coefficient(poly, B, q) == 0

    MR = sp.Matrix([[coefficient(poly, R, q) for poly in relation]
                    for q in indices])
    MB = sp.Matrix([[coefficient(poly, B, q) for poly in beta]
                    for q in indices])
    expected_R = sp.prod(q[1] + 1 for q in indices)
    expected_B = sp.prod(q[0] + 1 for q in indices)
    assert sp.expand(MR.det()) == expected_R
    assert sp.expand(MB.det()) == expected_B


for H in range(20, 101, 10):
    all_points = [(i, j) for i in range(H + 1)
                  for j in range(H + 1 - i)]
    even_points = [(i, j) for i, j in all_points if i % 2 == j % 2 == 0]
    ratio = len(even_points)/len(all_points)
    assert 0.20 < ratio < 0.34

print("note2222 two-marker Hermite separation and parity density verified")
