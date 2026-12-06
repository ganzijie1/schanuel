#!/usr/bin/env python3
"""Exact audits for Note 1891's rank-one Laguerre overlap."""

from math import factorial

import sympy as sp


x, S = sp.symbols("x S")


def functional(poly, which):
    poly = sp.expand(poly)
    ans = 0
    for k in range(sp.degree(poly, x) + 1):
        coefficient = poly.coeff(x, k)
        if which == "A":
            moment = (-1) ** k * sp.subfactorial(k)
        elif which == "B":
            moment = (-1) ** k * factorial(k)
        else:
            moment = (-1) ** k * (
                sp.subfactorial(k) * S - factorial(k)
            )
        ans += coefficient * moment
    return sp.expand(ans)


def laguerre_data(size):
    polys = [
        sp.expand(factorial(j) * sp.laguerre(j, -x))
        for j in range(size)
    ]
    coefficients = sp.Matrix(
        size, size, lambda i, j: polys[i].coeff(x, j)
    )
    translation = sp.zeros(size)
    for i in range(size):
        shifted = sp.expand(polys[i].subs(x, x + 1))
        vector = sp.Matrix([shifted.coeff(x, j) for j in range(size)])
        expansion = coefficients.T.inv() * vector
        for j in range(size):
            translation[i, j] = expansion[j]
    return polys, translation


def main():
    for n in range(1, 9):
        m = n - 1
        polys, translation = laguerre_data(2 * n - 1)
        I = list(range(n))
        J = list(range(m, 2 * m + 1))
        mixed = sp.Matrix(
            n, n, lambda i, j: functional(polys[I[i]] * polys[J[j]], "L")
        )
        F = sp.prod(factorial(j) ** 2 for j in range(n))
        ridge = x**m * (1 - x) ** m
        primitive = sp.cancel(functional(ridge, "L") / factorial(m))
        assert sp.factor(mixed.det() - F * S**m * primitive) == 0

        alpha = translation.extract(
            range(m, 2 * m + 1), range(m + 1)
        ).det()
        beta = (
            translation.extract(range(m + 1, 2 * m + 1), range(m)).det()
            if m
            else sp.Integer(1)
        )
        assert alpha == functional(ridge, "A") / factorial(m)
        assert beta == (-1) ** m * functional(ridge, "B") / factorial(m)

        alpha_sum = sum(
            (-1) ** k * sp.binomial(m, k) * factorial(m + k)
            for k in range(m + 1)
        ) / factorial(m)
        beta_sum = sum(
            sp.binomial(m, k) * factorial(m + k)
            for k in range(m + 1)
        ) / factorial(m)
        assert alpha == alpha_sum
        assert beta == beta_sum

        # Signed Bessel-polynomial recurrence for c_m=|alpha_m|.
        assert (-1) ** m * alpha > 0
        if m >= 2:
            c0 = (-1) ** (m - 2) * sum(
                (-1) ** k * sp.binomial(m - 2, k) * factorial(m - 2 + k)
                for k in range(m - 1)
            ) / factorial(m - 2)
            c1 = (-1) ** (m - 1) * sum(
                (-1) ** k * sp.binomial(m - 1, k) * factorial(m - 1 + k)
                for k in range(m)
            ) / factorial(m - 1)
            assert (-1) ** m * alpha == 2 * (2 * m - 1) * c1 + c0

    print("PASS: Note 1891 rank-one overlap and primitive determinant")


if __name__ == "__main__":
    main()
