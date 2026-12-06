#!/usr/bin/env python3
"""Symbolic and high-precision audit of Note 1980."""

from math import comb

import mpmath as mp
import sympy as sp


def check_symbolic_square_certificate():
    x, F, G = sp.symbols("x F G")
    pairs = [(sp.Integer(1), sp.Integer(0))]
    for _ in range(7):
        a, b = pairs[-1]
        # theta(a F+b G), using theta F=G and theta G=-x F.
        pairs.append((sp.expand(x * sp.diff(a, x) - x * b),
                      sp.expand(a + x * sp.diff(b, x))))
    matrix = sp.Matrix([
        [pairs[i + j][0] * F + pairs[i + j][1] * G for j in range(4)]
        for i in range(4)
    ])
    expected = x ** 2 * (4 * x * (x * F ** 2 + F * G + G ** 2) ** 2 + G ** 4)
    assert sp.expand(matrix.det() - expected) == 0


def defect_coefficients(N):
    n, A, D = 4 * N, 62 * N + 1, 114 * N
    coefficients = [mp.mpf(1)]
    for r in range(1, n + 1):
        previous = coefficients[-1]
        ratio = -mp.mpf((n - r + 1) ** 2) / (r * r * (A + r - 1))
        # Remove the old Euler correction and attach the new one.
        ratio *= (1 + mp.mpf(r) / D) / (1 + mp.mpf(r - 1) / D)
        coefficients.append(previous * ratio)
    return coefficients


def determinant4(matrix):
    return mp.det(mp.matrix(matrix))


def actual_hankel(N):
    coefficients = defect_coefficients(N)
    moments = [sum(c * r ** power for r, c in enumerate(coefficients))
               for power in range(7)]
    return determinant4([[moments[i + j] for j in range(4)] for i in range(4)])


def bessel_hankel(N):
    x = mp.mpf(16 * N * N) / (62 * N + 1)
    t = mp.sqrt(x)
    F = mp.besselj(0, 2 * t)
    G = -t * mp.besselj(1, 2 * t)
    return x ** 2 * (4 * x * (x * F * F + F * G + G * G) ** 2 + G ** 4)


def check_hypergeometric_coefficients():
    mp.mp.dps = 80
    for N in (1, 3, 10):
        n, A, D = 4 * N, 62 * N + 1, 114 * N
        coefficients = defect_coefficients(N)
        falling = 1
        rising = 1
        for r in range(n + 1):
            if r:
                falling *= n - r + 1
                rising *= A + r - 1
            direct = ((-1) ** r * mp.mpf(comb(n, r) ** 2)
                      * (1 + mp.mpf(r) / D) / rising)
            assert mp.almosteq(coefficients[r], direct)


def check_numerical_saddle_ratio():
    mp.mp.dps = 100
    target = mp.exp(mp.mpf(256) / 961)
    ratios = [actual_hankel(N) / bessel_hankel(N) for N in (100, 500, 1000)]
    assert all(value > 0 for value in ratios)
    assert abs(ratios[-1] / target - 1) < mp.mpf("0.001")
    assert abs(ratios[-1] / target - 1) < abs(ratios[0] / target - 1)


if __name__ == "__main__":
    check_symbolic_square_certificate()
    check_hypergeometric_coefficients()
    check_numerical_saddle_ratio()
    print("Note 1980 Bessel Hankel SOS audit: PASS")

