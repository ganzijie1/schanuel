#!/usr/bin/env python3
"""Verify the positive Rodrigues factor of the centered Hahn transform."""

from __future__ import annotations

import argparse

import sympy as sp


Z, X = sp.symbols("Z X")


def monic_hahn_polynomials(L: int):
    N = 2 * L
    values = [sp.Poly(1, X, domain=sp.QQ), sp.Poly(X - sp.Rational(N, 2), X, domain=sp.QQ)]
    for n in range(1, N + 1):
        beta = sp.Rational(n * n * ((N + 1) ** 2 - n * n), 4 * (4 * n * n - 1))
        centered_x = X - sp.Rational(N, 2)
        values.append(
            sp.Poly(centered_x * values[n].as_expr() - beta * values[n - 1].as_expr(), X, domain=sp.QQ)
        )
    return values


def verify(L: int):
    N = 2 * L
    polynomials = monic_hahn_polynomials(L)
    for degree in range(N + 1):
        transform = sp.Poly(
            sum(polynomials[degree].eval(x) * Z**x for x in range(N + 1)),
            Z,
            domain=sp.QQ,
        )
        quotient, remainder = sp.div(transform, sp.Poly((Z - 1) ** degree, Z, domain=sp.QQ))
        assert remainder.is_zero
        expected = [
            sp.binomial(x + degree, degree) * sp.binomial(N - x, degree)
            for x in range(N - degree + 1)
        ]
        ratios = [quotient.nth(x) / expected[x] for x in range(N - degree + 1)]
        assert all(ratio == ratios[0] for ratio in ratios)
        expected_scalar = sp.Rational(sp.factorial(degree), sp.binomial(2 * degree, degree))
        assert ratios[0] == expected_scalar
        centered_values = [polynomials[degree].eval(x) for x in range(N + 1)]
        leading = sum(
            centered_values[x] * (sp.Rational(2 * x - N, 2) ** degree)
            for x in range(N + 1)
        ) / sp.factorial(degree)
        next_coefficient = sum(
            centered_values[x] * (sp.Rational(2 * x - N, 2) ** (degree + 2))
            for x in range(N + 1)
        ) / sp.factorial(degree + 2)
        first_jet = sp.Rational(
            3 * N * (N + 2) - degree * (degree + 3),
            24 * (2 * degree + 3),
        )
        assert sp.cancel(next_coefficient / leading) == first_jet
    print(f"L={L}: verified all {N + 1} positive Hahn factors")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("degrees", nargs="*", type=int, default=[1, 2, 3, 4, 5, 6])
    for degree in parser.parse_args().degrees:
        verify(degree)
