#!/usr/bin/env python3
"""Verify generalized confluent Vandermonde/Schur factorizations."""

from __future__ import annotations

import argparse

import sympy as sp


def complete_homogeneous(variables, max_degree):
    coeffs = [sp.Integer(1)] + [sp.Integer(0)] * max_degree
    for variable in variables:
        updated = []
        for degree in range(max_degree + 1):
            updated.append(
                sp.expand(
                    sum(
                        coeffs[degree - power] * variable**power
                        for power in range(degree + 1)
                    )
                )
            )
        coeffs = updated
    return coeffs


def schur_jacobi_trudi(partition, variables):
    length = len(partition)
    max_degree = max(partition[i] - i + length - 1 for i in range(length))
    h = complete_homogeneous(variables, max_degree)

    def entry(i, j):
        degree = partition[i] - i + j
        if degree < 0:
            return sp.Integer(0)
        return h[degree]

    return sp.expand(sp.det(sp.Matrix(length, length, entry)))


def confluent_matrix(nodes, multiplicities, exponents):
    rows = []
    for node, multiplicity in zip(nodes, multiplicities):
        for derivative in range(multiplicity):
            rows.append(
                [
                    sp.binomial(exponent, derivative)
                    * node ** (exponent - derivative)
                    if exponent >= derivative
                    else sp.Integer(0)
                    for exponent in exponents
                ]
            )
    return sp.Matrix(rows)


def verify(multiplicities, partition):
    size = sum(multiplicities)
    assert len(partition) == size
    assert all(partition[i] >= partition[i + 1] for i in range(size - 1))
    nodes = sp.symbols(f"z0:{len(multiplicities)}")
    variables = [
        node
        for node, multiplicity in zip(nodes, multiplicities)
        for _ in range(multiplicity)
    ]
    base_exponents = [size - 1 - j for j in range(size)]
    generalized_exponents = [
        partition[j] + size - 1 - j for j in range(size)
    ]
    base = sp.factor(
        confluent_matrix(nodes, multiplicities, base_exponents).det()
    )
    generalized = sp.factor(
        confluent_matrix(nodes, multiplicities, generalized_exponents).det()
    )
    schur = schur_jacobi_trudi(partition, variables)
    assert sp.simplify(generalized - base * schur) == 0
    return {
        "multiplicities": multiplicities,
        "partition": partition,
        "base": base,
        "schur": sp.factor(schur),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--extended", action="store_true")
    args = parser.parse_args()
    cases = [
        ([2, 1], [2, 1, 0]),
        ([2, 2], [2, 2, 1, 0]),
        ([3, 1], [3, 1, 1, 0]),
    ]
    if args.extended:
        cases.extend(
            [
                ([2, 1, 1], [3, 2, 1, 0]),
                ([3, 2], [2, 2, 1, 1, 0]),
            ]
        )
    for multiplicities, partition in cases:
        print(verify(multiplicities, partition), flush=True)


if __name__ == "__main__":
    main()
