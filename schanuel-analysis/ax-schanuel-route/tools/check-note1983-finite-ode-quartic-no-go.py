#!/usr/bin/env python3
"""Exact symbolic audit of Note 1983's finite-ODE no-go results."""

import sympy as sp


def build_quartic():
    N = sp.symbols("N", positive=True, integer=True)
    n, A, D = 4 * N, 62 * N + 1, 114 * N
    t = sp.symbols("t")

    moments = [sp.eye(3)[:, i] for i in range(3)]
    for k in range(5):
        shifted = sp.Poly(sp.expand((t + 1) ** k * (t - n) ** 2), t)
        value = -(A - 1) * moments[k + 2]
        for (power,), coefficient in shifted.terms():
            value -= coefficient * moments[power]
        moments.append(sp.expand(value))

    f_moments = [moments[k] + moments[k + 1] / D for k in range(7)]
    X0, X1, X2 = sp.symbols("X0 X1 X2")
    state = sp.Matrix([X0, X1, X2])
    entries = [vector.dot(state) for vector in f_moments]
    quartic = sp.factor(sp.Matrix([
        [entries[i + j] for j in range(4)] for i in range(4)
    ]).det())
    return N, (X0, X1, X2), quartic


def check_negative_direction(N, variables, quartic):
    X0, X1, X2 = variables
    P = (305695862784 * N ** 6 - 121091281536 * N ** 5
         + 3702529664 * N ** 4 - 78004444 * N ** 3
         + 1298340 * N ** 2 - 9923 * N + 4)
    value = sp.factor(quartic.subs({X0: 0, X1: 1, X2: 0}))
    assert sp.factor(value + 16 * P / (10556001 * N)) == 0

    j = sp.symbols("j", nonnegative=True, integer=True)
    shifted = sp.Poly(sp.expand(P.subs(N, j + 1)), j)
    assert all(coefficient > 0 for coefficient in shifted.all_coeffs())

    cleared = sp.factor(8 * 10556001 * N ** 4 * value)
    assert sp.factor(cleared + 128 * N ** 3 * P) == 0


def check_raw_bessel_plane(N, variables, quartic):
    X0, X1, X2 = variables
    rho = 16 * N ** 2 / (62 * N + 1)
    binary = sp.Poly(sp.factor(quartic.subs(X2, -rho * X0)), X0, X1)
    j = sp.symbols("j", nonnegative=True, integer=True)

    expected_monomials = [(4 - k, k) for k in range(5)]
    assert [monomial for monomial, _ in binary.terms()] == expected_monomials
    for _, coefficient in binary.terms():
        numerator = sp.fraction(sp.cancel(coefficient))[0]
        # Every coefficient itself is negative.  Its negated numerator,
        # shifted from N>=1 to j>=0, is coefficientwise positive.
        shifted = sp.Poly(sp.expand((-numerator).subs(N, j + 1)), j)
        assert all(value > 0 for value in shifted.all_coeffs())


if __name__ == "__main__":
    N, variables, quartic = build_quartic()
    check_negative_direction(N, variables, quartic)
    check_raw_bessel_plane(N, variables, quartic)
    print("Note 1983 finite ODE quartic no-go audit: PASS")

