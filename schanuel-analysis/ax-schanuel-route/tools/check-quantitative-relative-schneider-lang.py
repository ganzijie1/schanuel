#!/usr/bin/env python3
"""Finite symbolic ledgers for Note 1659."""

from math import ceil, sqrt
import sympy as sp


def dimension_ledger():
    for points in range(1, 20):
        for order in range(1, 100):
            r = ceil(sqrt(2 * points * order))
            assert r * r >= 2 * points * order


def derivative_entry():
    z, alpha, lam = sp.symbols("z alpha lambda")
    i, j, t, n = 3, 2, 5, 4
    lhs = sp.diff(sp.exp((i + j * alpha) * z), z, t).subs(z, n * lam)
    rhs = (i + j * alpha) ** t * sp.exp(i * n * lam) * sp.exp(j * alpha * n * lam)
    assert sp.simplify(lhs - rhs) == 0


def vandermonde_bound():
    frequencies = [sp.Integer(1), sp.Integer(2), sp.Integer(4), sp.Integer(7), sp.Integer(11)]
    matrix = sp.Matrix([[x ** derivative for x in frequencies]
                        for derivative in range(len(frequencies))])
    assert matrix.det() != 0


def exponent_ledgers():
    measure_power = sp.Rational(3, 2) + 1
    assert measure_power == sp.Rational(5, 2)
    assert measure_power - 1 == sp.Rational(3, 2)
    assert 3 + 3 == 6 and 6 - 3 == 3


def anisotropic_tradeoff():
    # T/(I+J) = AIJ/(S(I+J)); either A or J must grow when J or A is fixed.
    for scale in (10, 100, 1000):
        A, I, J, S = scale, scale**2, 1, 2
        ratio = A * I * J / (S * (I + J))
        assert ratio > A / (4 * S)
        A, J = 1, scale
        ratio = A * I * J / (S * (I + J))
        assert ratio > J / (4 * S)


if __name__ == "__main__":
    dimension_ledger()
    derivative_entry()
    vandermonde_bound()
    exponent_ledgers()
    anisotropic_tradeoff()
    print("quantitative relative Schneider--Lang ledger: PASS")
