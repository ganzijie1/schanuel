#!/usr/bin/env python3
"""Exact moments and uniform numerical bound for Note 1933."""

from fractions import Fraction
from math import factorial

import sympy as sp


def moments(n_scale, count):
    length, s = 59 * n_scale, 7 * n_scale
    return [sum((-1) ** (length - r) * factorial(r + s + q)
                for r in range(1, length + 1)) for q in range(count)]


def audit():
    # Exact positive solid minors through the order actually required by the
    # high packet at the first two scales.
    for n_scale in (1, 2):
        order = 4 * n_scale
        sequence = moments(n_scale, 2 * order + 3)
        for shift in (0, 1, 2):
            for size in range(1, order + 1):
                matrix = sp.Matrix([[sequence[shift + i + j]
                                     for j in range(size)]
                                    for i in range(size)])
                assert matrix.det() > 0

    # The elementary all-scale upper bound from (3.1), checked exactly over
    # a broad initial interval; its displayed ratio estimate proves the tail.
    previous = None
    for n_scale in range(1, 101):
        bound = (Fraction(245 * n_scale * (10 * n_scale + 1)
                          * 2 ** (81 * n_scale + 3),
                          (7 * n_scale + 2) ** (59 * n_scale)))
        assert bound < 1
        if previous is not None:
            assert bound < previous
        previous = bound


if __name__ == "__main__":
    audit()
    print("Note 1933 alternating-factorial Hankel wall: PASS")
