#!/usr/bin/env python3
"""Audits the unified Laplace and bivariate formulas of Note 1939."""

import mpmath as mp


def audit():
    mp.mp.dps = 60
    q = 52
    for y in (mp.mpf("0.3"), mp.mpf("1.7")):
        border = mp.quad(
            lambda t: mp.e ** (-y * t) * (t - 1) ** (q - 1)
            / (mp.factorial(q - 1) * t),
            [1, mp.inf],
        )
        assert mp.almosteq(border, mp.gammainc(1 - q, y, mp.inf))

        for j in (1, 2, 3):
            ordinary = mp.quad(
                lambda t: mp.e ** (-y * t) * (t - 1) ** (q - j - 1)
                / mp.factorial(q - j - 1),
                [1, mp.inf],
            )
            assert mp.almosteq(ordinary, mp.e ** (-y) * y ** (j - q))

    # The reduced column family in z is triangular with positive diagonal.
    nodes = [mp.mpf(i + 1) / 7 for i in range(4)]
    matrix = mp.matrix([
        [1, 1 + z, z * (1 + z), z**2 * (1 + z)] for z in nodes
    ])
    assert mp.det(matrix) > 0


if __name__ == "__main__":
    audit()
    print("Note 1939 positive Cauchy bimoment: PASS")
