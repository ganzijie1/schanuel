#!/usr/bin/env python3
"""Finite high-precision audit of the displacement identity in Note 1918."""

from itertools import combinations
from math import comb, factorial

import mpmath as mp


mp.mp.dps = 100


def derangements(limit):
    values = [0] * (limit + 1)
    values[0] = 1
    if limit:
        values[1] = 0
    for n in range(2, limit + 1):
        values[n] = (n - 1) * (values[n - 1] + values[n - 2])
    return values


def audit():
    # A small packet is enough to test the exact identities without
    # catastrophic cancellation in G-F/e.
    g, h, length, c_parameter = 4, 2, 8, 15
    b, q, columns = 2, 2, 6
    ders = derangements(80)

    def g_moment(v):
        return sum(comb(h, ell) * ders[v + ell]
                   for ell in range(h + 1))

    def f_moment(v):
        return sum(comb(h, ell) * factorial(v + ell)
                   for ell in range(h + 1))

    def e_tail(v):
        return mp.quad(
            lambda t: mp.exp(-t) * t ** h * (1 - t) ** v,
            [0, 1],
        )

    def beta(row, column):
        return (mp.factorial(row + b + column)
                * mp.factorial(q)
                / mp.factorial(row + b + column + q + 1))

    z_matrix = mp.matrix(g, columns)
    for exponent in range(g):
        for column in range(columns):
            x_value = mp.mpf("0")
            y_shift = mp.mpf("0")
            z_value = mp.mpf("0")
            for r in range(length + 1):
                index = r + c_parameter - 1 - exponent
                p_value = (-1) ** index * g_moment(index)
                x_value += p_value * beta(r, column)
                z_value += e_tail(index) * beta(r, column)
            for s in range(1, length + 1):
                index = s + c_parameter - 2 - exponent
                d_value = (-1) ** index * f_moment(index)
                y_shift += d_value * beta(s, column - 1)
            boundary_index = length + c_parameter - 1 - exponent
            boundary = (
                (-1) ** boundary_index
                * f_moment(boundary_index)
                * beta(length + 1, column - 1)
            )
            assert mp.almosteq(
                x_value,
                y_shift / mp.e + z_value + boundary / mp.e,
                rel_eps=mp.mpf("1e-80"),
                abs_eps=mp.mpf("1e-80"),
            )
            z_matrix[exponent, column] = z_value

    # Reverse the exponent rows, then every tested minor is positive.
    reversed_z = mp.matrix([
        [z_matrix[g - 1 - i, j] for j in range(columns)]
        for i in range(g)
    ])
    for order in range(1, g + 1):
        for rows in combinations(range(g), order):
            for cols in combinations(range(columns), order):
                minor = mp.det(mp.matrix([
                    [reversed_z[i, j] for j in cols] for i in rows
                ]))
                assert minor > 0


if __name__ == "__main__":
    audit()
    print("Note 1918 shift plus STP remainder: PASS")
