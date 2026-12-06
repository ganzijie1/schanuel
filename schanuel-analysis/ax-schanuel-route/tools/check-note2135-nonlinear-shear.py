#!/usr/bin/env python3
"""Exact finite-jet checks for Note 2135's nonlinear shears."""

from __future__ import annotations

import itertools

import sympy as sp


t, u = sp.symbols("t u")
a, b = sp.symbols("a b")
phi = a * t + b * t**2


def monomials(H):
    return [(i, j) for degree in range(H + 1)
            for j in range(degree, -1, -1)
            for i in [degree - j]]


for H in range(1, 7):
    basis = monomials(H)
    index = {exponent: position for position, exponent in enumerate(basis)}
    matrix = sp.zeros(len(basis))
    for column, (i, j) in enumerate(basis):
        transformed = sp.Poly(sp.expand(t**i * (u + phi)**j), t, u)
        for (it, iu), coefficient in transformed.terms():
            if it + iu <= H:
                matrix[index[(it, iu)], column] += coefficient
    assert all(matrix[i, i] == 1 for i in range(len(basis)))
    assert sp.factor(matrix.det() - 1) == 0

# Composition with the inverse is the identity on every tested polynomial.
for i, j in itertools.product(range(4), repeat=2):
    polynomial = t**i * u**j
    forward = sp.expand(polynomial.subs(u, u + phi))
    backward = sp.expand(forward.subs(u, u - phi))
    assert sp.expand(backward - polynomial) == 0

print("PASS: Note 2135 complete-jet nonlinear shear is unipotent")
