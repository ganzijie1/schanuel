#!/usr/bin/env python3
"""Verify the balanced-character algebraic leaf-Wronskian construction."""

from __future__ import annotations

import argparse
from math import factorial, prod

import sympy as sp


def wronskian_matrix(A, B):
    z, y = sp.symbols("z y", nonzero=True)
    weights = list(range(-B, B + 1))
    columns = [(b, a) for b in weights for a in range(A + 1)]
    size = len(columns)

    def entry(order, column):
        b, a = column
        # d^order/dt^order ((z+t)^a y^b exp(bt)) at t=0.
        return y**b * sum(
            sp.binomial(a, c) * z ** (a - c)
            * sp.factorial(order) / sp.factorial(order - c)
            * b ** (order - c)
            for c in range(a + 1) if order >= c
        )

    return sp.Matrix(size, size,
                     lambda order, j: entry(order, columns[j]))


def confluent_constant(A, B):
    weights = list(range(-B, B + 1))
    multiplicity = A + 1
    factorial_part = prod(
        factorial(a) for _ in weights for a in range(multiplicity)
    )
    vandermonde_part = prod(
        (right - left) ** (multiplicity * multiplicity)
        for i, left in enumerate(weights)
        for right in weights[i + 1:]
    )
    return factorial_part * vandermonde_part


def audit(A, B, arity):
    matrix = wronskian_matrix(A, B)
    determinant = sp.factor(matrix.det())
    expected = sp.Integer(confluent_constant(A, B))
    assert determinant == expected
    one_dimensional_size = matrix.rows
    total_dimension = one_dimensional_size ** arity
    total_order_cutoff = arity * (one_dimensional_size - 1) + 1
    kronecker_exponent = arity * one_dimensional_size ** (arity - 1)

    # Integer translation does not algebraicize even the smallest balanced
    # character determinant: at shifts 0 and 1 it is E-E^{-1}.
    E, y = sp.symbols("E y", nonzero=True)
    shifted = sp.Matrix([[y**-1, y],
                         [y**-1 * E**-1, y * E]])
    shifted_determinant = sp.factor(shifted.det())
    assert sp.simplify(shifted_determinant - (E - 1 / E)) == 0

    return {
        "A": A,
        "B": B,
        "one_dimensional_size": one_dimensional_size,
        "balanced_weight_sum": sum(
            b for b in range(-B, B + 1) for _ in range(A + 1)
        ),
        "wronskian_determinant": str(determinant),
        "independent_of_base_point": not determinant.free_symbols,
        "arity": arity,
        "tensor_space_dimension": total_dimension,
        "total_jet_order_cutoff": total_order_cutoff,
        "tensor_determinant_exponent": kronecker_exponent,
        "integer_shift_determinant": str(shifted_determinant),
        "integer_shift_is_not_constant": True,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--A", type=int, default=2)
    parser.add_argument("--B", type=int, default=1)
    parser.add_argument("--arity", type=int, default=2)
    args = parser.parse_args()
    assert args.A >= 0 and args.B >= 1 and args.arity >= 1
    print(audit(args.A, args.B, args.arity))
    print("PASS: balanced leaf Wronskian is algebraic; integer shifts are not")
