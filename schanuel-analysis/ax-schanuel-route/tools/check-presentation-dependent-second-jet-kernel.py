#!/usr/bin/env python3
"""Exact counterexample to presentation invariance of the higher jet kernel."""

from __future__ import annotations

import sympy as sp


x, y = sp.symbols("x y")


def leaf_derivative(g):
    """D = d/dx + (1+y)d/dy, whose integral leaf has y=e^x-1."""
    return sp.expand(sp.diff(g, x) + (1 + y) * sp.diff(g, y))


def at_origin(g):
    return sp.expand(g).subs({x: 0, y: 0})


def jet_matrix(columns, order_exclusive):
    rows = []
    current = list(columns)
    for _ in range(order_exclusive):
        rows.append([at_origin(g) for g in current])
        current = [leaf_derivative(g) for g in current]
    return sp.Matrix(rows)


def audit():
    y_prime = (1 + x) * y

    # The two presentations generate the same ideal in the local ring at 0.
    # They also induce the same conormal frame because y'-y=xy lies in I^2.
    assert sp.expand(y_prime - y) == x * y
    assert at_origin(leaf_derivative(y_prime)) == at_origin(leaf_derivative(y)) == 1
    assert at_origin(leaf_derivative(x)) == 1

    second_y = at_origin(leaf_derivative(leaf_derivative(y)))
    second_y_prime = at_origin(leaf_derivative(leaf_derivative(y_prime)))
    second_xy = at_origin(leaf_derivative(leaf_derivative(x * y)))
    assert (second_y, second_y_prime, second_xy) == (1, 3, 2)

    old_columns = [1, x, y, x**2, x * y, y**2]
    new_columns = [1, x, y_prime, x**2, x * y_prime, y_prime**2]
    old_matrix = jet_matrix(old_columns, 3)
    new_matrix = jet_matrix(new_columns, 3)

    expected_old = sp.Matrix(
        [[1, 0, 0, 0, 0, 0], [0, 1, 1, 0, 0, 0], [0, 0, 1, 2, 2, 2]]
    )
    expected_new = sp.Matrix(
        [[1, 0, 0, 0, 0, 0], [0, 1, 1, 0, 0, 0], [0, 0, 3, 2, 2, 2]]
    )
    assert old_matrix == expected_old
    assert new_matrix == expected_new

    # Since y'=y mod I^2, the normal-cone identification of these displayed
    # monomials is the identity.  Nevertheless, the two kernel subspaces differ.
    old_only = sp.Matrix([0, -1, 1, 0, 0, -sp.Rational(1, 2)])
    new_only = sp.Matrix([0, -1, 1, 0, 0, -sp.Rational(3, 2)])
    assert old_matrix * old_only == sp.zeros(3, 1)
    assert new_matrix * old_only != sp.zeros(3, 1)
    assert new_matrix * new_only == sp.zeros(3, 1)
    assert old_matrix * new_only != sp.zeros(3, 1)

    # The first-order cofactor member is unchanged.
    assert old_matrix[:2, :3] == new_matrix[:2, :3]

    # Second jets kill I^3 but not I^2: the intrinsic source is a second
    # infinitesimal neighbourhood, not merely I/I^2 or its symmetric powers.
    degree_three = [x**3, x**2 * y, x * y**2, y**3]
    for g in degree_three:
        assert [at_origin(g), at_origin(leaf_derivative(g)),
                at_origin(leaf_derivative(leaf_derivative(g)))] == [0, 0, 0]

    return {
        "old_matrix": old_matrix.tolist(),
        "new_matrix": new_matrix.tolist(),
        "ranks": (old_matrix.rank(), new_matrix.rank()),
        "second_jets_y_yprime_xy": (second_y, second_y_prime, second_xy),
        "kernel_dimensions": (len(old_matrix.nullspace()), len(new_matrix.nullspace())),
    }


if __name__ == "__main__":
    print(audit())
    print("PASS: identical Rees/normal data do not determine the second-jet kernel")
