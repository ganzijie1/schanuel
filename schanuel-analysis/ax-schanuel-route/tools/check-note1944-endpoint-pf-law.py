#!/usr/bin/env python3
"""Exact checks for Note 1944's endpoint law and derivative sign crossing."""

from math import factorial

import sympy as sp


def endpoint_identity(scale):
    L, s = 59 * scale, 7 * scale
    M, A = L - 1, L + s + 1

    def coefficient(n):
        return sp.Rational(factorial(n + s + 1), n + L + 1)

    endpoint = coefficient(M)
    for k in range(M + 1):
        moment = (
            sp.Rational(factorial(A - k - 1), factorial(A - 1))
            * sp.Rational(2 * L, 2 * L - k)
        )
        assert coefficient(M - k) == endpoint * moment

    # Compare the original finite exponential sum with the geometric boundary form.
    u, r = sp.symbols("u r")
    original = sum((-r) ** k * u ** (M - k) for k in range(M + 1))
    boundary = (u**M - (-r) ** L / u) / (1 + r / u)
    assert sp.cancel(original - boundary) == 0


def derivative_flag_crossing():
    z = sp.symbols("z")
    M = 58
    h = (z - 1) ** M
    theta_h = sp.expand(z * sp.diff(h, z))

    def determinant(z1, z2):
        return sp.expand(
            h.subs(z, z1) * theta_h.subs(z, z2)
            - h.subs(z, z2) * theta_h.subs(z, z1)
        )

    assert determinant(sp.Rational(1, 10), sp.Rational(1, 2)) < 0
    assert determinant(sp.Rational(1, 10), sp.Rational(11, 10)) > 0

    z1, z2 = sp.symbols("z1 z2")
    symbolic = sp.factor(
        h.subs(z, z1) * theta_h.subs(z, z2)
        - h.subs(z, z2) * theta_h.subs(z, z1)
    )
    expected = M * (z1 - z2) * (z1 - 1) ** (M - 1) * (z2 - 1) ** (M - 1)
    assert sp.expand(symbolic - expected) == 0


def gaussian_pf_counterexample():
    # T = exp(sigma^2/2); T=3/2 is attained by a positive variance.
    T = sp.Rational(3, 2)
    mu0 = T**4 - 2 * T + 1
    mu1 = 2 * T**4 - 2 * T
    mu2 = 4 * T**4 - 2 * T
    determinant = sp.factor(mu1**2 - mu0 * mu2)
    formula = 2 * T * (T - 1) * (T**3 - T**2 - T - 1)
    assert determinant == formula == sp.Rational(-33, 16)


def audit():
    for scale in (1, 2):
        endpoint_identity(scale)
    derivative_flag_crossing()
    gaussian_pf_counterexample()


if __name__ == "__main__":
    audit()
    print("Note 1944 endpoint PF law and crossing audit: PASS")
