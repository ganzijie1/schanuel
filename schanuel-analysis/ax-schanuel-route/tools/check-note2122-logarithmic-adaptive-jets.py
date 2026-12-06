#!/usr/bin/env python3
"""Exact small-order audits for Note 2122's adaptive logarithmic jets."""

from __future__ import annotations

from itertools import product

import sympy as sp


def multiindices(n, d):
    return sorted(
        [nu for nu in product(range(d + 1), repeat=n) if sum(nu) <= d],
        key=lambda nu: (sum(nu), nu),
    )


def coefficient_matrix(cs, d, row_indices):
    z = sp.symbols("z")
    cutoff = max(row_indices) + 1
    logs = [
        sum(
            (-1) ** (m + 1) * ci**m * z**m / sp.Integer(m)
            for m in range(1, cutoff)
        )
        for ci in cs
    ]
    columns = []
    for nu in multiindices(len(cs), d):
        function = sp.prod(logs[i] ** exponent for i, exponent in enumerate(nu))
        columns.append(sp.series(function, z, 0, cutoff).removeO().expand())
    return sp.Matrix([
        [function.coeff(z, order) for function in columns]
        for order in row_indices
    ])


# Universal n=2,d=2 consecutive determinant and its resonance factors.
c1, c2 = sp.symbols("c1 c2")
consecutive = coefficient_matrix([c1, c2], 2, list(range(6)))
expected = (
    -c1**4 * c2**4 * (c1 - c2) ** 4
    * (c1 - 2 * c2) * (c1 + c2) * (2 * c1 - c2)
    / sp.Integer(4320)
)
assert sp.factor(consecutive.det() - expected) == 0

# At c1=2,c2=1 the consecutive minor drops rank, while one Ferrers gap repairs it.
resonant_consecutive = coefficient_matrix([sp.Integer(2), sp.Integer(1)], 2, list(range(6)))
assert resonant_consecutive.rank() == 5
adaptive_rows = [0, 1, 2, 3, 4, 6]
adaptive = coefficient_matrix([sp.Integer(2), sp.Integer(1)], 2, adaptive_rows)
assert adaptive.det() == sp.Rational(1, 90)

# The polynomialized logarithm vector field differentiates the trajectory correctly.
z, x1, x2 = sp.symbols("z x1 x2")
A = (1 + c1 * z) * (1 + c2 * z)
xi_z = A
xi_x1 = sp.cancel(c1 * A / (1 + c1 * z))
xi_x2 = sp.cancel(c2 * A / (1 + c2 * z))
assert sp.Poly(xi_z, z).is_univariate
assert sp.denom(xi_x1) == sp.denom(xi_x2) == 1
assert xi_z.subs(z, 0) == 1
assert sp.simplify(xi_x1 / xi_z - c1 / (1 + c1 * z)) == 0
assert sp.simplify(xi_x2 / xi_z - c2 / (1 + c2 * z)) == 0

print("PASS: Note 2122 resonance factor, adaptive minor, and vector field")
