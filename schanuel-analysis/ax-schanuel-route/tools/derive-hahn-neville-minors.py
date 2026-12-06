#!/usr/bin/env python3
"""Derive symbolic centered-Hahn jets and small initial Neville minors."""

from __future__ import annotations

import argparse

import sympy as sp


N, K, Z = sp.symbols("N K Z", integer=True, nonnegative=True)


def truncate(expression, order: int):
    return sp.series(expression, Z, 0, order + 1).removeO().expand()


def jet_functions(maximum: int):
    """Return B_s(N,K) from the exact hypergeometric Frobenius form."""
    y = truncate(2 * (sp.cosh(sp.sqrt(Z)) - 1), maximum)
    root_factor = truncate(2 * sp.sinh(sp.sqrt(Z) / 2) / sp.sqrt(Z), maximum)
    prefactor = truncate(sp.exp(K * sp.log(root_factor)), maximum)
    hypergeometric = sp.Integer(0)
    coefficient = sp.Integer(1)
    for index in range(maximum + 1):
        if index:
            coefficient *= (
                (N - K - 2 * index + 2)
                * (N + K + 2 * index)
                / (8 * index * (2 * K + 2 * index + 1))
            )
            coefficient = sp.cancel(coefficient)
        hypergeometric += coefficient * y**index
    transformed = truncate(prefactor * hypergeometric, maximum)
    return [sp.factor(transformed.coeff(Z, index)) for index in range(maximum + 1)]


def initial_minor(jets, row_start: int, column_start, size: int):
    matrix = sp.Matrix(
        [
            [
                jets[row_start + row].subs(K, N - column_start - column)
                for column in range(size)
            ]
            for row in range(size)
        ]
    )
    return sp.factor(matrix.det(method="domain-ge"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum", type=int, default=4)
    parser.add_argument("--symbolic-column", action="store_true")
    parser.add_argument("--gap-form", action="store_true")
    parser.add_argument("--domain-form", action="store_true")
    parser.add_argument("--only-size", type=int)
    parser.add_argument("--top-only", action="store_true")
    args = parser.parse_args()
    jets = jet_functions(2 * args.maximum - 1)
    C = sp.symbols("C", integer=True, nonnegative=True)

    for size in range(1, args.maximum + 1):
        if args.only_size is not None and size != args.only_size:
            continue
        column_start = C if args.symbolic_column else 0
        top = initial_minor(jets, 0, column_start, size)
        if args.gap_form and args.symbolic_column:
            D = sp.symbols("D", integer=True, nonnegative=True)
            top = sp.factor(top.subs(C, N - D))
            if args.domain_form:
                E = sp.symbols("E", integer=True, nonnegative=True)
                top = sp.factor(top.subs(N, C + D).subs(D, E + size - 1))
        print(f"top size={size}, column={column_start}: {top}", flush=True)
        if args.top_only:
            continue
        for row_start in range(args.maximum - size + 1):
            left = initial_minor(jets, row_start, 0, size)
            print(f"left size={size}, row={row_start}: {left}", flush=True)
