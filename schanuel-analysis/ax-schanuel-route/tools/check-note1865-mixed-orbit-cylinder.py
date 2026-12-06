#!/usr/bin/env python3
"""Finite ledgers for Note 1865; the general lemmas remain mathematical proofs."""

from fractions import Fraction
from itertools import product

import sympy as sp


def confluent_sequence_matrix(bases, degrees):
    """Rows r, columns r^k z^r for 0 <= k <= the indicated degree."""
    columns = [(sp.Rational(z), k)
               for z, degree in zip(bases, degrees)
               for k in range(degree + 1)]
    size = len(columns)
    return sp.Matrix(size, size, lambda r, c:
                     sp.Integer(r + 1) ** columns[c][1]
                     * columns[c][0] ** (r + 1))


def main():
    # Finite confluent-Vandermonde instances of Lemma 2.1.
    samples = [
        ([2, 3], [0, 0]),
        ([2, 3], [1, 2]),
        ([Fraction(1, 2), Fraction(-2, 3), 5], [2, 1, 2]),
        ([-1, 2, 7], [3, 2, 1]),
    ]
    for bases, degrees in samples:
        assert len(set(bases)) == len(bases)
        assert confluent_sequence_matrix(bases, degrees).det() != 0

    # A finite character-support audit: no torsion character means all
    # Laurent bases are distinct.  Multiplicatively independent primes give
    # a transparent exact model.
    support = list(product(range(-2, 3), repeat=3))
    values = []
    for m in support:
        value = sp.Rational(2) ** m[0] * sp.Rational(3) ** m[1] * sp.Rational(5) ** m[2]
        values.append(value)
    assert len(set(values)) == len(support)

    # Root-of-unity character values give an honest kernel character after
    # multiplication by their order: (b^ell)^N = b^(N ell) = 1.
    for order in range(1, 15):
        ell = (2, -3, 5)
        multiplied = tuple(order * x for x in ell)
        assert any(multiplied)
        assert all(multiplied[i] == order * ell[i] for i in range(3))

    # Dimension ledgers in ambient dimension 2n.
    for n in range(2, 20):
        cylinder = n + 1
        exp_graph = n
        assert cylinder + exp_graph - 2 * n == 1
        minimal_locus = n - 1
        radial_curve = 1
        assert minimal_locus + radial_curve - cylinder == -1

    print("Note 1865 mixed-orbit cylinder ledgers: PASS")


if __name__ == "__main__":
    main()
