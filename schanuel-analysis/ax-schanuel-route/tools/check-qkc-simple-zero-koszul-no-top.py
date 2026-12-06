#!/usr/bin/env python3
"""Exact truncated-Macaulay checks for simple square and underdetermined systems."""

from __future__ import annotations

from itertools import product
from math import factorial

import sympy as sp


def monomials(dimension, maximum):
    return [alpha for alpha in product(range(maximum + 1), repeat=dimension)
            if sum(alpha) <= maximum]


def add(alpha, beta):
    return tuple(a + b for a, b in zip(alpha, beta))


def macaulay_audit(dimension, generators, order):
    basis = monomials(dimension, order)
    index = {alpha: row for row, alpha in enumerate(basis)}
    columns = []
    for generator in generators:
        initial_order = min(sum(alpha) for alpha, value in generator.items() if value)
        for beta in monomials(dimension, order - initial_order):
            vector = [sp.Rational(0)] * len(basis)
            for alpha, value in generator.items():
                target = add(alpha, beta)
                if sum(target) <= order:
                    vector[index[target]] += value
            columns.append(vector)
    M = sp.Matrix(len(basis), len(columns),
                  lambda row, column: columns[column][row])
    top = [alpha for alpha in basis if sum(alpha) == order]
    T = sp.zeros(len(basis), len(top))
    for column, alpha in enumerate(top):
        T[index[alpha], column] = 1
    rank = M.rank()
    top_image_dimension = M.row_join(T).rank() - rank
    return {"order": order, "ambient_dimension": len(basis),
            "macaulay_rank": rank,
            "quotient_dimension": len(basis) - rank,
            "top_image_dimension": top_image_dimension}


def exponential_generator(order):
    # At c=log(2), P(Y)=Y-2 gives F(z)=2(exp(z)-1).
    return {(degree,): sp.Rational(2, factorial(degree))
            for degree in range(1, order + 1)}


if __name__ == "__main__":
    square_exp = []
    square_nonlinear = []
    underdetermined = []
    for order in range(1, 7):
        exp_report = macaulay_audit(1, [exponential_generator(order)], order)
        assert exp_report["quotient_dimension"] == 1
        assert exp_report["top_image_dimension"] == 0
        square_exp.append(exp_report)

        f1 = {(1, 0): sp.Rational(1), (0, 2): sp.Rational(1)}
        f2 = {(0, 1): sp.Rational(1), (2, 0): sp.Rational(1)}
        nonlinear_report = macaulay_audit(2, [f1, f2], order)
        assert nonlinear_report["quotient_dimension"] == 1
        assert nonlinear_report["top_image_dimension"] == 0
        square_nonlinear.append(nonlinear_report)

        g1 = {(1, 0, 0, 0): sp.Rational(1)}
        g2 = {(0, 1, 0, 0): sp.Rational(1)}
        under_report = macaulay_audit(4, [g1, g2], order)
        assert under_report["top_image_dimension"] == order + 1
        underdetermined.append(under_report)

    print({"qkc_toric_simple_zero": square_exp,
           "square_nonlinear_regular_parameters": square_nonlinear,
           "codimension_two_in_four_variables": underdetermined}, flush=True)
    print("PASS over Q: square simple zeros have no positive top symbol; underdetermined CI does")
