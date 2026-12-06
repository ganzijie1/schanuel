#!/usr/bin/env python3
"""Compute translation-cyclic closures of sparse and dense equation algebras."""

from __future__ import annotations

import itertools
import math

import sympy as sp


x1, x2, y1, y2 = sp.symbols("x1 x2 y1 y2")
VARIABLES = (x1, x2, y1, y2)


def tuples_with_sum_at_most(length: int, bound: int):
    for values in itertools.product(range(bound + 1), repeat=length):
        if sum(values) <= bound:
            yield values


def cyclic_closure_dimension(generators, degree: int) -> int:
    ambient_monomials = list(tuples_with_sum_at_most(4, degree))
    position = {monomial: index for index, monomial in enumerate(ambient_monomials)}
    vectors = []

    for beta in tuples_with_sum_at_most(len(generators), degree):
        polynomial = sp.Integer(1)
        for generator, exponent in zip(generators, beta):
            polynomial *= generator**exponent
        polynomial = sp.Poly(sp.expand(polynomial), *VARIABLES)

        torus_slices = {}
        for monomial, coefficient in polynomial.terms():
            additive = monomial[:2]
            torus = monomial[2:]
            torus_slices.setdefault(torus, sp.Integer(0))
            torus_slices[torus] += coefficient * x1**additive[0] * x2**additive[1]

        for torus, additive_polynomial in torus_slices.items():
            for i in range(degree + 1):
                for j in range(degree + 1):
                    derivative = sp.diff(additive_polynomial, x1, i, x2, j)
                    if derivative == 0:
                        continue
                    vector = [sp.Integer(0)] * len(ambient_monomials)
                    for additive, coefficient in sp.Poly(derivative, x1, x2).terms():
                        monomial = additive + torus
                        vector[position[monomial]] = coefficient
                    vectors.append(vector)

    return sp.Matrix(vectors).rank() if vectors else 0


def audit(max_degree: int = 5):
    sparse = (x1, x2, y1 - 1)
    dense = (x1 + y1, x2 + y2, x1 + x2 + y1 + 2 * y2)

    rows = []
    for degree in range(1, max_degree + 1):
        source = math.comb(degree + 3, 3)
        ambient = math.comb(degree + 4, 4)
        sparse_dimension = cyclic_closure_dimension(sparse, degree)
        dense_dimension = cyclic_closure_dimension(dense, degree)
        assert sparse_dimension == source
        assert source <= dense_dimension <= ambient
        rows.append({
            "degree": degree,
            "source_dimension": source,
            "sparse_closure_dimension": sparse_dimension,
            "dense_closure_dimension": dense_dimension,
            "ambient_dimension": ambient,
        })

    assert rows[-1]["dense_closure_dimension"] > rows[-1]["source_dimension"]
    return rows


if __name__ == "__main__":
    for row in audit():
        print(row)
    print("PASS: translation-cyclic closure growth depends on the equation support")
