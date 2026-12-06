#!/usr/bin/env python3
"""Exact arithmetic checks for Note 1451's factorial-Schur size barrier."""

from fractions import Fraction
from math import comb


def main():
    for D in range(2, 200):
        N = comb(D + 2, 2)
        first_row = comb(D, 2)
        boxes = comb(D + 2, 4)

        assert N + first_row + D == (D + 1) ** 2
        assert boxes == D * (D - 1) * (D + 1) * (D + 2) // 24

        # Every tableau factor is bounded by D + N + lambda_1.
        for entry in (1, N):
            for content in (-D, first_row - 1):
                for x_value in (0, D):
                    factor = abs(x_value - (entry + content - 1))
                    assert factor <= (D + 1) ** 2

    q_leading = Fraction(5, 24)
    psi_upper_leading = Fraction(1, 6)
    assert q_leading - psi_upper_leading == Fraction(1, 24)

    print("PASS: factorial-Schur size leaves a quartic-log denominator")


if __name__ == "__main__":
    main()
