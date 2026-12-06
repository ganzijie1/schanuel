#!/usr/bin/env python3
"""Checks the offset pairing and rank-one boundary of Note 1919."""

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

    residual = mp.matrix(g, columns)
    compact = mp.matrix(g, columns)
    boundary = mp.matrix(g, columns)
    for exponent in range(g):
        d_zero_index = c_parameter - 2 - exponent
        u_value = (-1) ** d_zero_index * f_moment(d_zero_index)
        for column in range(columns):
            x_value = mp.mpf("0")
            y_value = mp.mpf("0")
            z_value = mp.mpf("0")
            for r in range(length + 1):
                index = r + c_parameter - 2 - exponent
                p_value = (-1) ** index * g_moment(index)
                x_value += p_value * beta(r, column)
                z_value += e_tail(index) * beta(r, column)
                if r:
                    d_value = (-1) ** index * f_moment(index)
                    y_value += d_value * beta(r, column)
            residual[exponent, column] = x_value - y_value / mp.e
            compact[exponent, column] = z_value
            boundary[exponent, column] = (
                u_value * beta(0, column) / mp.e
            )
            assert mp.almosteq(
                residual[exponent, column],
                compact[exponent, column] + boundary[exponent, column],
                rel_eps=mp.mpf("1e-80"),
                abs_eps=mp.mpf("1e-80"),
            )

    # All 2x2 minors of the boundary vanish: it is rank one.
    for rows in combinations(range(g), 2):
        for cols in combinations(range(columns), 2):
            assert mp.almosteq(
                mp.det(mp.matrix([
                    [boundary[i, j] for j in cols] for i in rows
                ])),
                0,
                abs_eps=mp.mpf("1e-90"),
            )

    # Reverse the paired rows; the compact block is STP.
    reversed_compact = mp.matrix([
        [compact[g - 1 - i, j] for j in range(columns)]
        for i in range(g)
    ])
    for order in range(1, g + 1):
        for rows in combinations(range(g), order):
            for cols in combinations(range(columns), order):
                assert mp.det(mp.matrix([
                    [reversed_compact[i, j] for j in cols] for i in rows
                ])) > 0


if __name__ == "__main__":
    audit()
    print("Note 1919 offset pairing rank one: PASS")
