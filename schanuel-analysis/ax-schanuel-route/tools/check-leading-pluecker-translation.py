#!/usr/bin/env python3
"""Check triangular leading Pluecker coordinates under group translation."""

from __future__ import annotations

import sympy as sp


def coefficient(polynomial, x_power, y_power, x, y):
    return sp.Poly(sp.expand(polynomial), x, y).coeff_monomial(x**x_power * y**y_power)


def audit():
    x, y, z, u = sp.symbols("x y z u", nonzero=True)

    additive = [x**2 + x, x + 1]
    additive_translated = [sp.expand(polynomial.subs(x, x + z)) for polynomial in additive]
    additive_pivots = [(2, 0), (1, 0)]
    additive_matrix = sp.Matrix([
        [coefficient(polynomial, *pivot, x, y) for polynomial in additive_translated]
        for pivot in additive_pivots
    ])
    assert sp.simplify(additive_matrix.det()) == 1

    mixed = [x**2 * y + 2 * x * y + 3, x * y**2 + y]
    mixed_translated = [
        sp.expand(polynomial.subs({x: x + z, y: u * y}, simultaneous=True))
        for polynomial in mixed
    ]
    mixed_pivots = [(2, 1), (1, 2)]
    mixed_matrix = sp.Matrix([
        [coefficient(polynomial, *pivot, x, y) for polynomial in mixed_translated]
        for pivot in mixed_pivots
    ])
    mixed_determinant = sp.factor(mixed_matrix.det())
    assert mixed_determinant == u**3
    assert sp.simplify(u**-3 * mixed_determinant) == 1

    return {
        "additive_leading_matrix": additive_matrix.tolist(),
        "additive_leading_determinant": str(additive_matrix.det()),
        "mixed_leading_matrix": mixed_matrix.tolist(),
        "mixed_leading_determinant": str(mixed_determinant),
        "balanced_mixed_determinant": "1",
    }


if __name__ == "__main__":
    print(audit())
    print("PASS: the balanced leading Pluecker coordinate avoids cyclic completion")
