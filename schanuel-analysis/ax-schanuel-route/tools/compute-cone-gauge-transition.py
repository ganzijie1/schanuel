"""Compute the iterative logarithm of the cone gauge transition."""

from __future__ import annotations

import argparse

import sympy as sp


def truncate(expression, variable, order):
    return sp.series(expression, variable, 0, order).removeO().expand()


def composition_matrix(change, variable, order):
    columns = []
    for power in range(order):
        image = truncate(change**power, variable, order)
        columns.append([image.coeff(variable, row) for row in range(order)])
    return sp.Matrix(order, order, lambda row, column: columns[column][row])


def iterative_logarithm(order: int):
    x = sp.symbols("x")
    change = truncate(sp.sqrt(sp.exp(x**2) - 1), x, order)
    composition = composition_matrix(change, x, order)
    nilpotent = composition - sp.eye(order)
    logarithm = sp.zeros(order)
    power = sp.eye(order)
    for index in range(1, order + 1):
        power = power * nilpotent
        if power.is_zero_matrix:
            break
        logarithm += (-1) ** (index + 1) * power / index
    generator_vector = logarithm[:, 1]
    generator = sum(generator_vector[row] * x**row for row in range(order))
    inverse = truncate(sp.sqrt(sp.log(1 + x**2)), x, order)
    return {
        "order": order,
        "change": change,
        "inverse": inverse,
        "generator": sp.factor(generator),
        "inverse_check": truncate(change.subs(x, inverse), x, order),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--order", type=int, default=16)
    args = parser.parse_args()
    for key, value in iterative_logarithm(args.order).items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
