#!/usr/bin/env python3
"""Exact symbolic verification for Note 1487."""

from __future__ import annotations

import sympy as sp


def monomial_exponents(total_degree: int):
    return [
        (a, b, c, d)
        for a in range(total_degree + 1)
        for b in range(total_degree + 1 - a)
        for c in range(total_degree + 1 - a - b)
        for d in range(total_degree + 1 - a - b - c)
    ]


def hasse_matrix_degree_two_order_three():
    u, z1, z2, kappa = sp.symbols("u z1 z2 kappa")
    # Terms through total z-degree two are exact with these truncations.
    e1 = 1 + z1 + z1**2 / 2
    e2 = 1 + z2 + z2**2 / 2
    substitutions = (u + z1, u + z2, e1, (1 + kappa * u**2) * e2)

    exponents = monomial_exponents(2)
    columns = []
    keys = set()
    for exponent in exponents:
        expression = sp.prod(
            substitutions[i] ** exponent[i] for i in range(4)
        )
        polynomial = sp.Poly(sp.expand(expression), u, z1, z2)
        column = {
            monomial: coefficient
            for monomial, coefficient in polynomial.terms()
            if monomial[1] + monomial[2] < 3
        }
        columns.append(column)
        keys.update(column)

    selected_keys = [
        (0, 0, 0), (0, 0, 1), (0, 0, 2),
        (0, 1, 0), (0, 1, 1), (0, 2, 0),
        (1, 0, 0), (1, 0, 1), (1, 0, 2),
        (1, 1, 0), (1, 2, 0),
        (2, 0, 0), (2, 0, 1), (2, 0, 2), (2, 1, 0),
    ]
    matrix = sp.Matrix([
        [column.get(key, 0) for column in columns]
        for key in selected_keys
    ])
    assert matrix.shape == (15, 15)
    determinant = sp.factor(matrix.det())
    assert determinant == -kappa**4 / 2
    assert matrix.subs(kappa, 1).rank() == 15
    return determinant, exponents, selected_keys


def split_terminal_vector():
    z1, z2 = sp.symbols("z1 z2")
    # L=x2-x1+y1-y2 on the split leaf.
    order = 6
    e1 = sum(z1**r / sp.factorial(r) for r in range(order))
    e2 = sum(z2**r / sp.factorial(r) for r in range(order))
    ell = sp.expand(z2 - z1 + e1 - e2)
    square = sp.expand(ell**2)
    polynomial = sp.Poly(square, z1, z2)
    low = {
        monomial: coefficient
        for monomial, coefficient in polynomial.terms()
        if sum(monomial) < 5
    }
    assert all(sum(monomial) >= 4 for monomial in low)
    degree_four = {
        monomial: coefficient
        for monomial, coefficient in polynomial.terms()
        if sum(monomial) == 4
    }
    assert degree_four
    assert degree_four == {
        (4, 0): sp.Rational(1, 4),
        (2, 2): sp.Rational(-1, 2),
        (0, 4): sp.Rational(1, 4),
    }


def tangent_and_excess_curvature():
    # Coordinates are (x1,x2,y1,y2) at p=(0,0,1,1).
    tangent = sp.Matrix([1, 1, 0, 0])
    delta1 = sp.Matrix([1, 0, 1, 0])
    delta2 = sp.Matrix([0, 1, 0, 1])
    curvature = sp.Matrix([0, 0, 0, 2])
    first_order = sp.Matrix.hstack(tangent, delta1, delta2)
    assert first_order.rank() == 3
    assert sp.Matrix.hstack(first_order, curvature).rank() == 4

    # Direct transversality: tangent is not in the distribution.
    assert sp.Matrix.hstack(delta1, delta2).rank() == 2
    assert sp.Matrix.hstack(delta1, delta2, tangent).rank() == 3


def main():
    determinant, exponents, selected = hasse_matrix_degree_two_order_three()
    split_terminal_vector()
    tangent_and_excess_curvature()
    print(f"determinant = {determinant}")
    print(f"columns = {len(exponents)}, selected rows = {len(selected)}")
    print("PASS: curved terminal Mahler obstruction")


if __name__ == "__main__":
    main()
