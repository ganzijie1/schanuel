#!/usr/bin/env python3
"""Exact finite checks for the symmetric tower of a rank-one cokernel."""

from __future__ import annotations

import argparse
from math import comb

import sympy as sp


def monomials_of_degree(variables, degree):
    if len(variables) == 1:
        return [variables[0] ** degree]
    result = []
    first, rest = variables[0], variables[1:]
    for exponent in range(degree + 1):
        for tail in monomials_of_degree(rest, degree - exponent):
            result.append(first ** exponent * tail)
    return result


def coefficient_matrix(polynomials, monomials):
    variables = sorted(
        set().union(*(polynomial.free_symbols for polynomial in polynomials)),
        key=lambda symbol: symbol.name,
    )
    if not variables:
        variables = sorted(
            set().union(*(monomial.free_symbols for monomial in monomials)),
            key=lambda symbol: symbol.name,
        )
    rows = []
    for polynomial in polynomials:
        expanded = sp.Poly(sp.expand(polynomial), *variables)
        rows.append([expanded.coeff_monomial(monomial) for monomial in monomials])
    return sp.Matrix(rows)


def unimodular_change(size):
    # Pascal matrix: integral, lower triangular, determinant one.
    return sp.Matrix(size, size, lambda i, j: comb(i, j) if j <= i else 0)


def audit(rank, maximum_degree):
    size = rank + 1
    variables = sp.symbols(f"x0:{size}")
    transform = unimodular_change(size)
    inverse = transform.inv()

    # The injected rank-n subspace is spanned by the first n columns of T.
    linear_generators = [
        sum(transform[row, column] * variables[row] for row in range(size))
        for column in range(rank)
    ]

    # The last row of T^{-1} is the cofactor covector and kills those columns.
    cofactor = inverse.row(size - 1)
    injected = transform[:, :rank]
    assert cofactor * injected == sp.zeros(1, rank)
    assert cofactor * transform[:, size - 1] == sp.ones(1, 1)

    degrees = []
    for degree in range(maximum_degree + 1):
        ambient = monomials_of_degree(list(variables), degree)
        if degree == 0:
            ideal_rank = 0
        else:
            lower = monomials_of_degree(list(variables), degree - 1)
            ideal_polynomials = [
                generator * monomial
                for generator in linear_generators
                for monomial in lower
            ]
            ideal_rank = coefficient_matrix(ideal_polynomials, ambient).rank()
        quotient_dimension = len(ambient) - ideal_rank
        assert quotient_dimension == 1
        degrees.append({
            "degree": degree,
            "ambient_dimension": len(ambient),
            "ideal_rank": ideal_rank,
            "quotient_dimension": quotient_dimension,
        })

    return {
        "injected_rank": rank,
        "normal_rank": size,
        "determinant_of_change": int(transform.det()),
        "cofactor_annihilates_image": True,
        "degrees": degrees,
    }


def main(maximum_rank, maximum_degree):
    reports = [audit(rank, maximum_degree)
               for rank in range(1, maximum_rank + 1)]
    for report in reports:
        print(report)
    print("PASS: every symmetric cokernel degree is one-dimensional over Q")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    # Dense exact SymPy ranks grow quickly; these defaults finish promptly
    # while exercising nontrivial coordinate changes in several ranks.
    parser.add_argument("--maximum-rank", type=int, default=3)
    parser.add_argument("--maximum-degree", type=int, default=5)
    args = parser.parse_args()
    main(args.maximum_rank, args.maximum_degree)
