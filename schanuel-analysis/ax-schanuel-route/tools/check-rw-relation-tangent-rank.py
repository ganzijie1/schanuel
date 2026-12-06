#!/usr/bin/env python3
"""Exact ledgers for Note 1644."""

import math
import sympy as sp


def true_logarithmic_rank():
    lam, q, m = sp.symbols("lam q m", nonzero=True)
    v1 = sp.Matrix([lam, lam, q * lam])
    v2 = sp.Matrix([m * q * lam, m * q * lam, m * q**2 * lam])
    w = sp.Matrix([1, 1, q])
    matrix = sp.Matrix.hstack(w, v1, v2)
    assert matrix.rank() == 1
    assert v1 == lam * w
    assert v2 == m * q * v1


def tangent_is_not_second_order():
    tau = sp.symbols("tau")
    x = 1 + tau
    y = 2 - 2 * tau - tau**2
    relation = sp.expand(x**2 + y - 3)
    conormal = sp.expand(2 * (x - 1) + (y - 2))
    tangent_minor = sp.expand(x - 1)
    assert relation == 0
    assert conormal == -tau**2
    assert tangent_minor == tau


def generic_derivative_dichotomy():
    # The model curve Y=3-X^2 has function field Q(X).  A restricted
    # polynomial whose tangent derivative vanishes identically is constant.
    X = sp.symbols("X")
    coefficients = sp.symbols("c0:8")
    restricted = sum(coefficients[k] * X**k for k in range(8))
    derivative = sp.Poly(sp.diff(restricted, X), X)
    equations = derivative.all_coeffs()
    solution = sp.solve(equations, coefficients[1:], dict=True)
    assert solution == [
        {coefficients[k]: 0 for k in range(1, 8)}
    ]


def critical_normalization():
    # Theorem 2.7 divided by D^2*h tends to a positive constant for
    # fixed h and log(D) tending to infinity.
    for h in (10.0, 100.0, 1000.0):
        ratios = [
            math.sqrt((h + log_d) / (math.log(h) + log_d))
            for log_d in (1e2, 1e3, 1e4, 1e5)
        ]
        assert all(value > 1.0 for value in ratios)
        assert all(
            right < left for left, right in zip(ratios, ratios[1:])
        )
        assert abs(ratios[-1] - 1.0) < 0.01


def same_up_to_scalar(f, g, variables):
    pf = sp.Poly(sp.expand(f), *variables)
    pg = sp.Poly(sp.expand(g), *variables)
    assert pf.monoms() == pg.monoms()
    ratios = [
        sp.simplify(a / b) for a, b in zip(pf.coeffs(), pg.coeffs())
    ]
    assert ratios[0] != 0
    assert all(sp.simplify(ratio - ratios[0]) == 0 for ratio in ratios)


def power_images_remain_distinct():
    # The simple relation X-Z has image equations U^n-n^n V.
    U, V, Z = sp.symbols("U V Z")
    equations = []
    for n in range(1, 7):
        resultant = sp.resultant(U - n * Z, Z**n - V, Z)
        expected = U**n - n**n * V
        same_up_to_scalar(resultant, expected, (U, V))
        equations.append(sp.Poly(expected, U, V))
    assert len({tuple(poly.monoms()) for poly in equations}) == len(equations)


if __name__ == "__main__":
    true_logarithmic_rank()
    tangent_is_not_second_order()
    generic_derivative_dichotomy()
    critical_normalization()
    power_images_remain_distinct()
    print("Roy--Waldschmidt relation-tangent rank checks: PASS")
