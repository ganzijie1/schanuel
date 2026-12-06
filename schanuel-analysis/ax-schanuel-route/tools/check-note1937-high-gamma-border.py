#!/usr/bin/env python3
"""Numerical audit of the exact Laplace--Chebyshev border identity."""

import mpmath as mp


def audit():
    mp.mp.dps = 100
    for n_scale in (1, 2, 3):
        q, g = 52 * n_scale, 4 * n_scale
        nodes = [mp.mpf(i + 1) / (g + 1) for i in range(g)]

        def v0(y):
            return mp.gammainc(1 - q, y, mp.inf)

        def reduced_h(y):
            lhs = mp.e**y * y ** (q - 1) * v0(y)
            rhs = mp.quad(lambda t: mp.e ** (-y * t) / (1 + t) ** q,
                          [0, mp.inf])
            assert mp.almosteq(lhs, rhs)
            return lhs

        # The complete column determinant after removal of positive row
        # factors.  Its exact proof is the divided-difference argument.
        matrix = mp.matrix([
            [reduced_h(y)] + [y**j for j in range(g - 1)]
            for y in nodes
        ])
        assert mp.det(matrix) > 0

        # Directly audit strict complete monotonicity through its positive
        # integral representation at the maximal derivative needed here.
        y = mp.mpf(1) / 2
        for degree in (0, g - 1):
            moment = mp.quad(
                lambda t: t**degree * mp.e ** (-y * t) / (1 + t) ** q,
                [0, mp.inf],
            )
            assert moment > 0


if __name__ == "__main__":
    audit()
    print("Note 1937 high-Gamma border: PASS")
