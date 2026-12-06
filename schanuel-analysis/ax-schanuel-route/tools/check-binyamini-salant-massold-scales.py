#!/usr/bin/env python3
"""Check the exponent ledger in Note 1494.

If t(I_D)=O(D^2), the Binyamini--Salant ideal exponent is 2N/c for fixed
h, and 1+2N/c at the Massold radius h=exp(-Theta(D log D)).
"""

from fractions import Fraction


def fixed_h_exponent(N: int, c: int) -> Fraction:
    return Fraction(2 * N, c)


def massold_radius_exponent(N: int, c: int) -> Fraction:
    return 1 + fixed_h_exponent(N, c)


def audit(max_N: int = 16) -> None:
    for N in range(1, max_N + 1):
        best_fixed = fixed_h_exponent(N, N)
        best_massold = massold_radius_exponent(N, N)
        assert best_fixed == 2
        assert best_massold == 3
        for c in range(1, N + 1):
            assert fixed_h_exponent(N, c) >= best_fixed
            assert massold_radius_exponent(N, c) >= best_massold
            # The Massold-radius lower bound can never beat D^2 log D.
            assert massold_radius_exponent(N, c) > 2

    # Natural compactification of Ga^n x Gm^n has ambient dimension N=2n.
    for n in range(1, 9):
        N = 2 * n
        principal_fixed_h = 2 * N
        assert principal_fixed_h == 4 * n


if __name__ == "__main__":
    audit()
    print("Binyamini--Salant/Massold exponent ledger: OK")
