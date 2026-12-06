#!/usr/bin/env python3
"""Exact checks for Note 1954's confluent Christoffel formulas."""

import sympy as sp


def endpoint_moments(scale, max_degree):
    length = 59 * scale
    endpoint = length - 1
    parameter = 66 * scale + 1
    rho = [sp.Integer(1)]
    for k in range(endpoint):
        rho.append(
            rho[-1]
            * sp.Rational(
                2 * length - k,
                (parameter - k - 1) * (2 * length - k - 1),
            )
        )
    return [
        sum(
            (-1) ** k * rho[k] * (endpoint - k) ** degree
            for k in range(endpoint + 1)
        )
        for degree in range(max_degree + 1)
    ]


def hankel(moments, order, shift=0):
    return sp.Matrix(
        order, order, lambda i, j: moments[shift + i + j]
    ).det(method="domain-ge")


def monic_polynomial(moments, degree, variable):
    if degree == 0:
        return sp.Integer(1)
    matrix = sp.Matrix(
        degree, degree, lambda i, j: moments[i + j]
    )
    right = sp.Matrix([-moments[degree + i] for i in range(degree)])
    coefficients = matrix.inv() * right
    return sp.expand(
        variable**degree
        + sum(coefficients[j] * variable**j for j in range(degree))
    )


def check_christoffel_formula():
    x = sp.symbols("x")
    moments = endpoint_moments(1, 18)
    polynomials = [
        monic_polynomial(moments, degree, x) for degree in range(7)
    ]
    for order in range(1, 4):
        base = hankel(moments, order)
        for shift in range(1, 4):
            confluent = sp.Matrix(
                shift,
                shift,
                lambda i, j: sp.diff(
                    polynomials[order + j], x, i
                ).subs(x, 0)
                / sp.factorial(i),
            ).det(method="domain-ge")
            assert hankel(moments, order, shift) / base == (
                (-1) ** (order * shift) * confluent
            )


def theta(polynomial, variable):
    return sp.expand(variable * sp.diff(polynomial, variable))


def falling(value, order):
    return sp.prod(value - j for j in range(order))


def check_first_shift_alternant(M, order):
    z = sp.symbols("z")
    nodes = [sp.Integer(j + 2) for j in range(order)]
    derivative = theta((z - 1) ** M, z)
    derivatives = [derivative]
    for _ in range(1, order):
        derivatives.append(theta(derivatives[-1], z))
    lhs = sp.Matrix(
        order,
        order,
        lambda i, j: derivatives[i].subs(z, nodes[j]),
    ).det(method="domain-ge")
    vandermonde = sp.prod(
        nodes[j] - nodes[i]
        for i in range(order)
        for j in range(i + 1, order)
    )
    rhs = (
        (-1) ** (order * (order - 1) // 2)
        * M**order
        * sp.prod(falling(M - 1, i) for i in range(order))
        * vandermonde
        * sp.prod(node * (node - 1) ** (M - order) for node in nodes)
    )
    assert lhs == rhs


def check_first_shift_parity(scale):
    moments = endpoint_moments(scale, 8 * scale)
    for order in range(1, 4 * scale + 1):
        if order % 2 == (scale - 1) % 2:
            signed = (
                (-1) ** (order * (order - 1) // 2)
                * hankel(moments, order, 1)
            )
            assert signed > 0


def check_nonreal_zero_counterexample():
    x = sp.symbols("x")
    moments = endpoint_moments(2, 17)
    polynomial = sp.Poly(monic_polynomial(moments, 8, x), x)
    assert polynomial.count_roots(-sp.oo, sp.oo) == 6
    assert polynomial.count_roots(0, sp.oo) == 6
    assert polynomial.count_roots(-sp.oo, 0) == 0


def main():
    check_christoffel_formula()
    for order in range(1, 7):
        check_first_shift_alternant(12, order)
    for scale in (1, 2, 3):
        check_first_shift_parity(scale)
    check_nonreal_zero_counterexample()
    print("Note 1954 Christoffel-shift checks: PASS")


if __name__ == "__main__":
    main()
