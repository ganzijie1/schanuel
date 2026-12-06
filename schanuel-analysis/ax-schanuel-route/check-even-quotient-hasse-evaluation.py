"""Finite checks for the structural statements in Note 482.

These checks illustrate the group-sum cancellation and the confluent
Vandermonde isomorphism.  The proofs in the note are geometric and do not
depend on these finite examples.
"""

from itertools import product
from math import gcd

import sympy as sp


def primitive_vectors(q):
    return [
        (a, b)
        for a, b in product(range(q), repeat=2)
        if gcd(gcd(a, b), q) == 1
    ]


def check_primitive_sum():
    for q in range(3, 21):
        pts = primitive_vectors(q)
        assert len(pts) == q * q * sp.prod(
            sp.Rational(p * p - 1, p * p) for p in sp.factorint(q)
        )
        assert sum(a for a, _ in pts) % q == 0
        assert sum(b for _, b in pts) % q == 0


def hasse_matrix(nodes, multiplicities):
    n = sum(multiplicities)
    rows = []
    for x, multiplicity in zip(nodes, multiplicities):
        for r in range(multiplicity):
            rows.append(
                [sp.binomial(j, r) * x ** (j - r) if j >= r else 0 for j in range(n)]
            )
    return sp.Matrix(rows)


def check_confluent_vandermonde():
    examples = [([1, 3, 7], [1, 1, 1]), ([2, 5], [2, 2]), ([-1, 4, 9], [3, 1, 2])]
    for nodes, multiplicities in examples:
        matrix = hasse_matrix(nodes, multiplicities)
        expected = sp.prod(
            (nodes[j] - nodes[i]) ** (multiplicities[i] * multiplicities[j])
            for i in range(len(nodes))
            for j in range(i + 1, len(nodes))
        )
        assert sp.expand(matrix.det()) == sp.expand(expected)


if __name__ == "__main__":
    check_primitive_sum()
    check_confluent_vandermonde()
    print("even-quotient Hasse evaluation checks passed")

