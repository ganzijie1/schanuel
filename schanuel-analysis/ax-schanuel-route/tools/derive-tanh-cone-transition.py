#!/usr/bin/env python3
"""Exact series for the Cayley-symmetric tanh cone gauge."""

from __future__ import annotations

import argparse

import sympy as sp


X, Y = sp.symbols("X Y")


def truncate(expression, variable, order: int):
    return sp.series(expression, variable, 0, order).removeO().expand()


def reversion(series, variable, order: int):
    coefficients = {1: sp.Integer(1)}
    inverse = variable
    for degree in range(2, order):
        symbol = sp.symbols(f"c_{degree}")
        candidate = inverse + symbol * variable**degree
        composed = truncate(series.subs(variable, candidate), variable, degree + 1)
        solution = sp.solve(sp.Eq(composed.coeff(variable, degree), 0), symbol)[0]
        coefficients[degree] = solution
        inverse = sp.expand(inverse + solution * variable**degree)
    return truncate(inverse, variable, order)


def composition_matrix(change, variable, order: int):
    columns = []
    for power in range(order):
        image = truncate(change**power, variable, order)
        columns.append([image.coeff(variable, row) for row in range(order)])
    return sp.Matrix(order, order, lambda row, column: columns[column][row])


def iterative_logarithm(change, variable, order: int):
    composition = composition_matrix(change, variable, order)
    nilpotent = composition - sp.eye(order)
    logarithm = sp.zeros(order)
    power = sp.eye(order)
    for index in range(1, order + 1):
        power = power * nilpotent
        if power.is_zero_matrix:
            break
        logarithm += (-1) ** (index + 1) * power / index
    return sp.factor(
        sum(logarithm[row, 1] * variable**row for row in range(order))
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--order", type=int, default=16)
    args = parser.parse_args()
    order = args.order
    cayley = truncate(2 * sp.tanh(X / 2), X, order)
    kappa = truncate(sp.sqrt(2 * sp.tanh(X**2 / 2)), X, order)
    inverse = reversion(kappa, X, order)
    generator = iterative_logarithm(kappa, X, order)
    print(f"W(A)={cayley}")
    print(f"kappa(x)={kappa}")
    print(f"kappa_inverse(x)={inverse}")
    print(f"iterative_logarithm(x)={generator}")
    print(
        "inverse_check=",
        truncate(kappa.subs(X, inverse), X, order),
    )
