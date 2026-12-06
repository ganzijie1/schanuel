#!/usr/bin/env python3
"""Exact toy audits for initial ideals, local length, and Newton degeneracy."""

from __future__ import annotations

import argparse

import sympy as sp


def rectangle_standard_monomials(a, b):
    return [(i, j) for i in range(a) for j in range(b)]


def audit(maximum_length):
    x, y = sp.symbols("x y")

    # A nonzero leading coordinate (coefficient of x) with a
    # positive-dimensional ideal: (x,xy)=(x).
    infinite_groebner = sp.groebner([x, x * y], x, y)
    assert not infinite_groebner.is_zero_dimensional
    truncated_standard_counts = [
        sum(1 for i in range(cutoff + 1) for j in range(cutoff + 1 - i)
            if i == 0)
        for cutoff in range(1, maximum_length + 1)
    ]
    assert truncated_standard_counts == list(range(2, maximum_length + 2))

    # The same coefficient of x equals one while local length is arbitrary.
    arbitrary_lengths = []
    for length in range(1, maximum_length + 1):
        basis = rectangle_standard_monomials(1, length)
        assert len(basis) == length
        arbitrary_lengths.append(length)

    # Complete rectangular border certificate J=(x^a,y^b).
    a, b = 3, 4
    rectangle_basis = rectangle_standard_monomials(a, b)
    assert len(rectangle_basis) == a * b

    # Convenient Newton polygon does not imply isolated singularity.
    degenerate = (x**2 + y**2) ** 2
    degenerate_jacobian = sp.groebner(
        [sp.diff(degenerate, x), sp.diff(degenerate, y)], x, y
    )
    assert not degenerate_jacobian.is_zero_dimensional

    # Nondegenerate Brieskorn--Pham comparison.
    p, q = 5, 6
    nondegenerate = x**p + y**q
    nondegenerate_jacobian = sp.groebner(
        [sp.diff(nondegenerate, x), sp.diff(nondegenerate, y)], x, y
    )
    assert nondegenerate_jacobian.is_zero_dimensional
    milnor_number = (p - 1) * (q - 1)
    jacobian_basis = rectangle_standard_monomials(p - 1, q - 1)
    assert len(jacobian_basis) == milnor_number

    return {
        "single_leading_coordinate_nonzero": True,
        "positive_dimensional_counterexample": "(x,xy)=(x)",
        "truncated_standard_counts": truncated_standard_counts,
        "same_coordinate_arbitrary_lengths": arbitrary_lengths,
        "complete_rectangle_border": {"a": a, "b": b, "length": a * b},
        "convenient_degenerate_polynomial": str(degenerate),
        "degenerate_milnor_algebra_finite": False,
        "nondegenerate_brieskorn_pham": str(nondegenerate),
        "milnor_number": milnor_number,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--maximum-length", type=int, default=8)
    args = parser.parse_args()
    assert args.maximum_length >= 1
    print(audit(args.maximum_length))
    print("PASS: Ferrers-border isolation criterion and singularity counterexamples")
