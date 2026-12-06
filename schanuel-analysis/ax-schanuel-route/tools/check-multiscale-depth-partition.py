#!/usr/bin/env python3
"""Exact checks for the multiscale hard-edge partition in Note 1692."""

import sympy as sp


def moment_determinant(k, q):
    return sp.det(sp.Matrix([
        [sp.factorial(q + b - 1) / sp.Integer(a) ** (q + b)
         for b in range(1, k + 1)]
        for a in range(1, k + 1)
    ])) / sp.factorial(k)


def moment_determinant_eta(k, q, eta):
    return sp.det(sp.Matrix([
        [sp.factorial(q + b - 1) / (sp.Integer(a) + eta) ** (q + b)
         for b in range(1, k + 1)]
        for a in range(1, k + 1)
    ])) / sp.factorial(k)


def product_ratio(k, q):
    value = sp.Integer(1)
    for b in range(1, k + 1):
        for ell in range(q):
            value *= sp.Rational(b + ell, b)
    return sp.factor(value)


def check_andreief_and_product():
    for k in range(1, 6):
        z0 = moment_determinant(k, 0)
        assert z0 != 0
        for q in range(0, 6):
            ratio = sp.factor(moment_determinant(k, q) / z0)
            assert sp.factor(ratio - product_ratio(k, q)) == 0

            eta = sp.Rational(2, 7)
            damped = sp.factor(moment_determinant_eta(k, q, eta)
                                / moment_determinant(k, q))
            expected = sp.prod((sp.Rational(a, 1) / (a + eta)) ** (q + k)
                               for a in range(1, k + 1))
            assert sp.factor(damped - expected) == 0


def check_balanced_lower_bound():
    for m in range(2, 11):
        ratio = product_ratio(m, m)
        exponent = m * (m // 2)
        assert ratio >= sp.Rational(3, 2) ** exponent


def check_translation_constant():
    # exp(6/5) > 61/20 proves log(6.1/2) < 6/5.
    lower_exp = sum(sp.Rational(6, 5) ** n / sp.factorial(n) for n in range(5))
    assert lower_exp > sp.Rational(61, 20)

    # For even m, the certified base is (sqrt(3/2)/(6/5))^(m^2).
    # Its square is exactly 25/24 > 1.
    assert sp.Rational(3, 2) / sp.Rational(6, 5) ** 2 == sp.Rational(25, 24)

    for m in range(2, 12, 2):
        certified = (sp.Rational(3, 2) ** (m * m // 2)
                     / sp.Rational(6, 5) ** (m * m))
        assert certified == sp.Rational(25, 24) ** (m * m // 2)
        assert product_ratio(m, m) / sp.Rational(6, 5) ** (m * m) >= certified


def main():
    check_andreief_and_product()
    check_balanced_lower_bound()
    check_translation_constant()
    print("Note 1692 checks passed: exact depth partition and quadratic residual.")


if __name__ == "__main__":
    main()
