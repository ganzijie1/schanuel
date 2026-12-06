#!/usr/bin/env python3
"""Symbolic checks for Note 2149's resolvent logarithm."""

from __future__ import annotations

import sympy as sp

b, t = sp.symbols("b t", positive=True)

scalar = sp.integrate((b - 1) / (1 + t * (b - 1)), (t, 0, 1))
assert sp.simplify(scalar - sp.log(b)) == 0


def derivative_matrix(r):
    # Coefficient basis 1,h,...,h^r; columns are images of basis vectors.
    D = sp.zeros(r + 1)
    for j in range(1, r + 1):
        D[j - 1, j] = j
    return D


for r in range(5):
    D = derivative_matrix(r)
    S = sp.zeros(r + 1)
    # Translation q(h) -> q(h+1) is exp(D).
    for j in range(r + 1):
        S += D**j / sp.factorial(j)
    N = S - sp.eye(r + 1)
    assert N ** (r + 1) == sp.zeros(r + 1)

    E = b * S
    a = 1 + t * (b - 1)
    inverse = sp.zeros(r + 1)
    for j in range(r + 1):
        inverse += (-t * b / a) ** j * N**j / a
    assert sp.simplify((sp.eye(r + 1) + t * (E - sp.eye(r + 1)))
                       * inverse - sp.eye(r + 1)) == sp.zeros(r + 1)

    finite_log = sp.log(b) * sp.eye(r + 1)
    for j in range(1, r + 1):
        finite_log += (-1) ** (j + 1) * N**j / sp.Integer(j)
    assert sp.simplify(finite_log - (sp.log(b) * sp.eye(r + 1) + D)) \
        == sp.zeros(r + 1)

    # Integrate the resolvent entrywise for small blocks.
    if r <= 3:
        kernel = sp.simplify((E - sp.eye(r + 1)) * inverse)
        integrated = kernel.applyfunc(lambda entry: sp.integrate(entry, (t, 0, 1)))
        assert sp.simplify(integrated - finite_log) == sp.zeros(r + 1)

print("PASS: Note 2149 scalar and finite-jet resolvent logarithms")

