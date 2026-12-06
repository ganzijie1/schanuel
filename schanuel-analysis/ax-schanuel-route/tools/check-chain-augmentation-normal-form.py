#!/usr/bin/env python3
"""Verify the integral augmentation normal form of the chain cofactors."""

from __future__ import annotations

import argparse

import sympy as sp


def audit(s: int):
    z = sp.symbols("z")
    polynomials = []
    for m in range(1, s + 1):
        polynomials.extend([
            sp.expand((2 + z) ** (m - 1) * (1 + z) ** m),
            sp.expand((2 + z) ** (m - 1) * (1 + z) ** (m + 1)),
        ])
    coefficient = sp.Matrix([
        [polynomial.coeff(z, degree) for polynomial in polynomials]
        for degree in range(1, 2 * s + 1)
    ])
    assert coefficient.det() == 1
    upper = polynomials[0::2]
    lower = polynomials[1::2]
    upper_parity = sp.Matrix([
        [polynomial.coeff(z, 2 * i - 1) for polynomial in upper]
        for i in range(1, s + 1)
    ])
    lower_parity = sp.Matrix([
        [polynomial.coeff(z, 2 * i) for polynomial in lower]
        for i in range(1, s + 1)
    ])
    assert upper_parity.det() == 1
    assert lower_parity.det() == 1
    transform = coefficient.inv()
    assert all(entry.q == 1 for entry in transform)
    transformed = []
    for j in range(2 * s):
        value = sp.expand(sum(polynomials[k] * transform[k, j]
                              for k in range(2 * s)))
        expected = z ** (j + 1) + (-1) ** (j + 2)
        assert sp.expand(value - expected) == 0
        transformed.append(value)
    return {"s": s, "determinant": 1,
            "upper_parity_determinant": 1,
            "lower_parity_determinant": 1,
            "normal_form": [str(value) for value in transformed]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("s", nargs="*", type=int, default=[1, 2, 3, 4])
    args = parser.parse_args()
    for value in args.s:
        print(audit(value))
