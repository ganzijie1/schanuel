#!/usr/bin/env python3
"""Derive symbolic Hahn-jet rational functions and low Wronskians."""

from __future__ import annotations

import argparse

import sympy as sp


K, N, V = sp.symbols("K N V")


def falling(value, count: int):
    return sp.prod(value - index for index in range(count))


def jet_functions(maximum: int):
    # sqrt(v)/atanh(sqrt(v)) is expanded through the required order.
    h = sp.series(sp.sqrt(V) / sp.atanh(sp.sqrt(V)), V, 0, maximum + 1).removeO()
    h_power = sp.series(sp.exp(K * sp.log(h)), V, 0, maximum + 1).removeO()
    hyper = 0
    for degree in range(maximum + 1):
        coefficient = falling(N - K, 2 * degree) / (
            2**degree
            * sp.factorial(degree)
            * sp.prod(2 * K + 3 + 2 * index for index in range(degree))
        )
        hyper += coefficient * V**degree
    product = sp.series(h_power * hyper, V, 0, maximum + 1).removeO().expand()
    return [sp.factor(product.coeff(V, degree)) for degree in range(maximum + 1)]


def wronskian(functions, size: int):
    matrix = sp.Matrix(
        [[sp.diff(functions[column], K, row) for column in range(size)] for row in range(size)]
    )
    return sp.factor(matrix.det(method="domain-ge"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=3)
    args = parser.parse_args()
    functions = jet_functions(args.maximum)
    for index, function in enumerate(functions):
        print(f"g_{index} = {function}", flush=True)
    for size in range(1, args.maximum + 2):
        print(f"W_{size} = {wronskian(functions, size)}", flush=True)
