#!/usr/bin/env python3
"""Exact audit for Note 1903; the all-order Riordan congruence stays open."""

from math import comb

import sympy as sp


x, y, z = sp.symbols("x y z")


def stirling1_table(nmax):
    table = [[0] * (nmax + 1) for _ in range(nmax + 1)]
    table[0][0] = 1
    for n in range(1, nmax + 1):
        for j in range(1, n + 1):
            table[n][j] = table[n - 1][j - 1] + (n - 1) * table[n - 1][j]
    return table


def basis_column(size, r, j, stirling):
    return sp.Matrix([
        0 if n < r else comb(n, r) * stirling[n - r][j]
        for n in range(size)
    ])


def cardinal_polynomials(D, k):
    answer = []
    P1 = (1 - y) ** D * (1 + y) ** k
    for ell in range(D):
        inverse = sp.series(1 / P1, y, 0, D - ell).removeO()
        local = sp.expand(y**ell * P1 * inverse)
        answer.append(sp.expand(local.subs(y, x + 1)))
    A = (1 - y) * (1 - y / sp.Integer(2))
    P2 = A**D
    for ell in range(k):
        inverse = sp.series(1 / P2, y, 0, k - ell).removeO()
        local = sp.expand(y**ell * P2 * inverse)
        answer.append(sp.expand(local.subs(y, x + 2)))
    return answer


def audit_cardinal_conditions(D, k, cardinal):
    nodes = [(-1, D), (-2, k)]
    for row, polynomial in enumerate(cardinal):
        expected_node = 0 if row < D else 1
        expected_order = row if row < D else row - D
        for node_index, (node, multiplicity) in enumerate(nodes):
            shifted = sp.expand(polynomial.subs(x, node + z))
            for order in range(multiplicity):
                wanted = int(
                    node_index == expected_node and order == expected_order
                )
                assert shifted.coeff(z, order) == wanted


def cardinal_residue(D, k):
    cardinal = cardinal_polynomials(D, k)
    audit_cardinal_conditions(D, k, cardinal)
    size = D + k

    def R(node_number, order):
        return sp.Matrix([
            sp.expand(H.subs(x, -node_number + z)).coeff(z, order)
            for H in cardinal
        ])

    X = sp.zeros(size)
    Y = sp.zeros(size)
    for j in range(D):
        unit = sp.zeros(size, 1)
        unit[j] = 1
        X[:, j] = unit - sp.Rational(1, 2) * R(2, j)
        Y[:, j] = (
            sp.Rational(1, 2) * unit
            - sp.Rational(1, 2) * R(2, j)
            + sp.Rational(1, 6) * R(3, j)
        )
    for j in range(k):
        column = D + j
        unit = sp.zeros(size, 1)
        unit[column] = 1
        X[:, column] = unit - sp.Rational(2, 3) * R(3, j)
        Y[:, column] = (
            sp.Rational(1, 2) * unit
            - sp.Rational(2, 3) * R(3, j)
            + sp.Rational(1, 4) * R(4, j)
        )
    Q = sp.expand(
        2 * sp.trace(Y) + sp.trace(X) ** 2 - sp.trace(X * X)
    )
    return Q


def direct_residue(D, k):
    size = 2 * D + k
    stirling = stirling1_table(size)

    def b(r, j):
        return basis_column(size, r, j, stirling)

    zero = sp.zeros(size, 1)
    K0 = sp.Matrix.hstack(*(
        [b(0, j) for j in range(D)]
        + [b(1, j) for j in range(D)]
        + [b(2, j) for j in range(k)]
    ))
    K1 = sp.Matrix.hstack(*(
        [zero for _ in range(D)]
        + [b(2, j) for j in range(D)]
        + [2 * b(3, j) for j in range(k)]
    ))
    K2 = sp.Matrix.hstack(*(
        [zero for _ in range(D)]
        + [2 * b(3, j) for j in range(D)]
        + [6 * b(4, j) for j in range(k)]
    ))
    A1 = K0.inv() * K1
    A2 = K0.inv() * K2
    return sp.expand(
        sp.trace(A2) + sp.trace(A1) ** 2 - sp.trace(A1 * A1)
    )


def main():
    for D in range(1, 7):
        for k in range(1, D + 1):
            explicit = cardinal_residue(D, k)
            direct = direct_residue(D, k)
            assert explicit == direct
            assert explicit.q == 1                 # evidence for HD
            predicted_parity = 0 if k == D else k % 2
            assert int(explicit) % 2 == predicted_parity
    print("PASS: Note 1903 exact cardinal--Riordan residue and finite parity")


if __name__ == "__main__":
    main()
