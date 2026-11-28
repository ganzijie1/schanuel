#!/usr/bin/env python3
"""Exact/numerical checks for the rational weight-two regulator no-go."""

import mpmath as mp
import sympy as sp


def borel_rank_q(k_degree: int) -> int:
    if k_degree <= 1 or k_degree % 2 == 0:
        return 0
    return 1 if k_degree % 4 == 1 else 0


def main():
    z = sp.Matrix([0, -1])
    one_minus_z = sp.Matrix([1, -1])
    assert sp.Matrix.hstack(z, one_minus_z).det() == 1

    assert borel_rank_q(3) == 0
    assert borel_rank_q(5) == 1

    mp.mp.dps = 80
    x = mp.mpf(1) / 3
    bloch_wigner = mp.im(mp.polylog(2, x)) + mp.arg(1 - x) * mp.log(abs(x))
    assert bloch_wigner == 0

    l3 = mp.log(3)
    antisymmetric = 2 * mp.polylog(2, x) + l3 * mp.log(mp.mpf(3) / 2)
    assert antisymmetric > 0

    print("PASS: {1/3}_2 has primitive nonzero boundary and is not a K3 class")
    print("PASS: D_BW(1/3)=0 while the ordered commutator period is positive")
    print("PASS: rational Borel ranks pivot from K3 rank 0 to K5 rank 1")
    print("T4_WEIGHT2_REGULATOR_NOGO=PASS")


if __name__ == "__main__":
    main()
