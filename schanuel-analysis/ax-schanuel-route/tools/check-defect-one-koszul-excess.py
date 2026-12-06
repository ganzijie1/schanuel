#!/usr/bin/env python3
"""Degreewise exact audit of the defect-one Koszul excess normal form."""

from __future__ import annotations

import argparse
from itertools import combinations
from math import comb

from sympy import Matrix


def monomials(n, degree):
    if n == 1:
        return [(degree,)]
    out = []
    for first in range(degree + 1):
        for tail in monomials(n - 1, degree - first):
            out.append((first,) + tail)
    return out


def states(n, homological, total_degree):
    """States monomial*e_S of internal total degree total_degree."""
    polynomial_degree = total_degree - homological
    if polynomial_degree < 0:
        return []
    generators = range(n + 1)  # last generator has value zero
    return [(alpha, wedge)
            for wedge in combinations(generators, homological)
            for alpha in monomials(n, polynomial_degree)]


def differential(n, homological, total_degree):
    source = states(n, homological, total_degree)
    target = states(n, homological - 1, total_degree)
    lookup = {state: row for row, state in enumerate(target)}
    matrix = Matrix.zeros(len(target), len(source))
    for column, (alpha, wedge) in enumerate(source):
        for position, generator in enumerate(wedge):
            if generator == n:  # the extra zero generator
                continue
            beta = list(alpha)
            beta[generator] += 1
            reduced = wedge[:position] + wedge[position + 1:]
            matrix[lookup[(tuple(beta), reduced)], column] += (-1) ** position
    return matrix


def audit(n, maximum_degree):
    homology = []
    for degree in range(maximum_degree + 1):
        for h in range(n + 2):
            current = len(states(n, h, degree))
            incoming = differential(n, h + 1, degree)
            outgoing = differential(n, h, degree) if h else Matrix.zeros(0, current)
            assert outgoing * incoming == Matrix.zeros(outgoing.rows, incoming.cols)
            dimension = current - outgoing.rank() - incoming.rank()
            if dimension:
                homology.append((h, degree, dimension))
    assert homology == [(0, 0, 1), (1, 1, 1)]
    return {"variables": n, "koszul_generators": n + 1,
            "maximum_internal_degree": maximum_degree,
            "nonzero_homology": homology,
            "expected_degreewise_state_count": comb(n + maximum_degree, n)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-variables", type=int, default=4)
    parser.add_argument("--maximum-degree", type=int, default=6)
    args = parser.parse_args()
    reports = [audit(n, args.maximum_degree)
               for n in range(1, args.maximum_variables + 1)]
    print(reports)
    print("PASS: defect-one clean Koszul intersection has exactly H0=k and H1=k")

