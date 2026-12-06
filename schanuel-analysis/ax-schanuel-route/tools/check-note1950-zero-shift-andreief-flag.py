#!/usr/bin/env python3
"""Exact checks for Note 1950's unshifted derivative alternant."""

from math import factorial

import sympy as sp


def theta(polynomial, variable):
    return sp.expand(variable * sp.diff(polynomial, variable))


def falling(value, order):
    out = sp.Integer(1)
    for j in range(order):
        out *= value - j
    return out


def alternant_identity(M, order):
    # Evaluation at exact distinct nodes is enough to audit the polynomial
    # identity after the degree/divisibility proof in the note.
    nodes = [sp.Integer(j + 2) for j in range(order)]
    rows = []
    polynomial = (sp.Symbol("z") - 1) ** M
    z = sp.Symbol("z")
    derivatives = [polynomial]
    for _ in range(1, order):
        derivatives.append(theta(derivatives[-1], z))
    matrix = sp.Matrix(
        order,
        order,
        lambda i, j: derivatives[i].subs(z, nodes[j]),
    )
    lhs = matrix.det(method="domain-ge")
    vandermonde = sp.prod(
        nodes[j] - nodes[i]
        for i in range(order)
        for j in range(i + 1, order)
    )
    constant = sp.prod(falling(M, i) for i in range(order))
    rhs = (
        (-1) ** (order * (order - 1) // 2)
        * constant
        * vandermonde
        * sp.prod((node - 1) ** (M - order + 1) for node in nodes)
    )
    assert lhs == rhs


def parity_certificates(scale):
    length = 59 * scale
    shift = 7 * scale
    moments = [
        sum(
            sp.Rational(
                (-1) ** (length - 1 - n)
                * factorial(n + shift + 1),
                n + length + 1,
            )
            * n**degree
            for n in range(length)
        )
        for degree in range(8 * scale - 1)
    ]
    for order in range(1, 4 * scale + 1):
        if order % 2 == length % 2:
            determinant = sp.Matrix(
                order, order, lambda i, j: moments[i + j]
            ).det(method="domain-ge")
            signed = (-1) ** (order * (order - 1) // 2) * determinant
            assert signed > 0


def main():
    for order in range(1, 7):
        alternant_identity(12, order)
    for scale in (1, 2, 3):
        parity_certificates(scale)
    print("Note 1950 zero-shift Andreief-flag checks: PASS")


if __name__ == "__main__":
    main()
