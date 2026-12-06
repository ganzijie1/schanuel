#!/usr/bin/env python3
"""Exact finite checks for Note 1768's confluent Wronskian."""

from math import factorial

import sympy as sp


def wronskian_at_zero(betas, multiplicity):
    n = len(betas) * multiplicity
    columns = [(beta, j) for beta in betas for j in range(multiplicity)]
    return sp.Matrix(
        [
            [
                0
                if r < j
                else sp.factorial(r) * beta ** (r - j) / sp.factorial(r - j)
                for beta, j in columns
            ]
            for r in range(n)
        ]
    )


def expected(betas, multiplicity):
    value = sp.Integer(1)
    for _ in betas:
        for j in range(multiplicity):
            value *= factorial(j)
    for i in range(len(betas)):
        for j in range(i + 1, len(betas)):
            value *= (betas[j] - betas[i]) ** (multiplicity**2)
    return sp.expand(value)


def main():
    cases = [([sp.Integer(-2), sp.Integer(3)], 2),
             ([sp.Integer(0), sp.Integer(2)], 3),
             ([sp.Integer(-1), sp.Integer(2), sp.Integer(5)], 2)]
    for betas, multiplicity in cases:
        actual = sp.expand(wronskian_at_zero(betas, multiplicity).det())
        target = expected(betas, multiplicity)
        assert actual == target, (betas, multiplicity, actual, target)

    x, y = sp.symbols("x y")
    symbolic = sp.factor(wronskian_at_zero([x, y], 2).det())
    assert symbolic == (x - y) ** 4 or symbolic == (y - x) ** 4
    print("fixed-support Wronskian checks: ok")


if __name__ == "__main__":
    main()
