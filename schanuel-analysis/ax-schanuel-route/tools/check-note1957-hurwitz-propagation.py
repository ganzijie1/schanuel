#!/usr/bin/env python3
"""Exact checks for Note 1957's Hurwitz/Christoffel propagation."""

import sympy as sp


def endpoint_moments(scale, maximum):
    length = 59 * scale
    endpoint = length - 1
    parameter = 66 * scale + 1
    rho = [sp.Integer(1)]
    for k in range(endpoint):
        rho.append(rho[-1] * sp.Rational(
            2 * length - k,
            (parameter - k - 1) * (2 * length - k - 1),
        ))
    return [sum(
        (-1) ** k * rho[k] * (endpoint - k) ** degree
        for k in range(endpoint + 1)
    ) for degree in range(maximum + 1)]


def monic(moment, shift, degree, x):
    if degree == 0:
        return sp.Poly(1, x)
    matrix = sp.Matrix(degree, degree,
                       lambda i, j: moment[shift + i + j])
    right = sp.Matrix([-moment[shift + degree + i]
                       for i in range(degree)])
    coefficients = matrix.inv() * right
    return sp.Poly(x**degree + sum(
        coefficients[j] * x**j for j in range(degree)
    ), x)


def recurrence_coefficients(polynomials, x):
    alpha, gamma = [], []
    for n in range(len(polynomials) - 1):
        pn, pnext = polynomials[n], polynomials[n + 1]
        cn = pn.nth(n - 1) if n else 0
        alpha.append(sp.factor(cn - pnext.nth(n)))
        if n:
            residual = sp.Poly(
                pnext.as_expr() - (x - alpha[n]) * pn.as_expr(), x
            )
            gamma.append(sp.factor(residual.nth(n - 1)))
    return alpha, gamma


def check_actual_small_triangles():
    x = sp.symbols("x")
    for scale in (1, 2):
        moment = endpoint_moments(scale, 10 * scale)
        for shift in range(10 * scale - 1):
            order = min(4 * scale, (10 * scale - shift) // 2)
            if not order:
                continue
            polynomials = [monic(moment, shift, degree, x)
                           for degree in range(order + 1)]
            alpha, gamma = recurrence_coefficients(polynomials, x)
            assert all(value > 0 for value in alpha)
            assert all(value > 0 for value in gamma)
            assert all((-1) ** degree * polynomials[degree].eval(0) > 0
                       for degree in range(1, order + 1))


def check_abstract_continued_fraction():
    z = sp.symbols("z")
    alpha = [sp.Rational(1, 3), 2, sp.Rational(7, 5), 4]
    gamma = [sp.Rational(5, 2), sp.Rational(2, 7), 3]
    q = [sp.Integer(1), z + alpha[0]]
    for n in range(1, 4):
        q.append(sp.expand((z + alpha[n]) * q[n]
                           + gamma[n - 1] * q[n - 1]))
    for polynomial in q[1:]:
        assert polynomial.subs(z, 0) > 0
        assert all(sp.re(root) < 0
                   for root in sp.nroots(polynomial, n=40, maxsteps=200))


if __name__ == "__main__":
    check_abstract_continued_fraction()
    check_actual_small_triangles()
    print("Note 1957 Hurwitz propagation checks: PASS")

