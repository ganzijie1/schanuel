#!/usr/bin/env python3
"""Check the constants and spot tests in Note 1677."""

from fractions import Fraction
from math import comb, exp, log, sqrt

import mpmath as mp


def beta_density(t, T):
    return t ** (T - 1) * (1 - t) ** (T - 1) / mp.beta(T, T)


def two_centre_det(T, x1, x2, p1, p2):
    def moment(row, p):
        f = lambda t: (t if row == 2 else 1 - t) * (x1 + (x2 - x1) * t) ** p
        return 2 * mp.quad(lambda t: f(t) * beta_density(t, T), [0, 0.5, 1])

    return moment(1, p1) * moment(2, p2) - moment(1, p2) * moment(2, p1)


def two_centre_bound(T, x1, x2, p1, p2):
    H = max(abs(log(x1)), abs(log(x2)))
    u = (p2 - p1) * (x2 - x1) / (4 * x2 * sqrt(T))
    return 9 / (1024 * sqrt(T)) * exp(-H * (abs(p1) + abs(p2))) * (1 - exp(-u))


def check_beta_window():
    for T in range(1, 101):
        center = comb(2 * T - 2, T - 1) * (2 * T - 1) / 4 ** (T - 1)
        assert center + 1e-15 >= sqrt(T)
        ratio = (1 - Fraction(1, 4 * T)) ** (T - 1)
        assert ratio >= Fraction(3, 4)


def check_three_centre_constants():
    # T=1 box: volume, conditional determinant, density product, Delta(z).
    c = Fraction(2, 5)
    z1 = c / 4
    z2 = 3 * c / 8
    z3 = c + (1 - c) / 4
    deth1 = (z2 - z1) * (z3 - c) / (2 * c * (1 - c))
    assert deth1 >= Fraction(1, 64)
    rho1 = 2 * z1 / c
    rho2 = 2 * z2 / c
    rho3 = 2 * (1 - (c + (1 - c) / 2)) / (1 - c)
    assert rho1 * rho2 * rho3 >= Fraction(3, 16)
    dz1 = Fraction(3, 8) * c - Fraction(1, 4) * c
    dz2 = c + (1 - c) / 4 - c / 2
    dz3 = c + (1 - c) / 4 - c / 4
    assert dz1 * dz2 * dz3 >= c / 128

    # T=2 left box and density lower bound.
    gap12 = c / 3 - c / 6
    gap23 = 2 * c / 3 - 3 * c / 8
    gap13 = 2 * c / 3 - c / 6
    assert gap12 * gap23 * gap13 == 7 * c**3 / 288
    deth2_lower = (1 - c) * (7 * c**3 / 288) / (20 * c**2)
    assert deth2_lower == 7 * c * (1 - c) / 5760
    z = c / 8
    delta_l_lower = c / 2
    rho_lower = 10 * z**3 * delta_l_lower / c**3
    assert rho_lower == 5 * c / 512

    C2 = Fraction(27 * 875 * 7, 6912 * 5760 * 512**3 * 576)
    assert C2 > 0


def stress_two_centre():
    mp.mp.dps = 50
    cases = [
        (1, 1.0, 3.0, -3.0, 0.5),
        (2, 0.7, 2.2, -5.0, 1.25),
        (5, 1.2, 4.0, -10.0, -2.0),
        (12, 0.8, 1.7, -24.0, 3.0),
    ]
    for args in cases:
        actual = two_centre_det(*args)
        bound = two_centre_bound(*args)
        assert actual > 0
        assert actual >= bound * (1 - mp.mpf("1e-30")), (args, actual, bound)


if __name__ == "__main__":
    check_beta_window()
    check_three_centre_constants()
    stress_two_centre()
    print("Note 1677 checks passed")
