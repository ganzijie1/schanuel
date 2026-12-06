#!/usr/bin/env python3
"""Exact audit of the high-factorial Gosper collapse in Note 1926."""

from math import comb, factorial

import sympy as sp


def audit():
    n_scale = 1
    h, s_value, length = 2 * n_scale, 7 * n_scale, 59 * n_scale
    beta, anchor = 59 * n_scale + 1, 59 * n_scale
    r, v = sp.symbols("r v")
    p_poly = sp.Poly(3 - 2 * r + 5 * r ** 2 - r ** 3 + 4 * r ** 5 - 2 * r ** 7, r)
    phi_expr = sp.expand(sum(
        comb(h, ell) * sp.rf(v + 1, ell) for ell in range(h + 1)
    ))

    def phi(argument):
        return sp.expand(phi_expr.subs(v, argument))

    def gosper_operator(poly):
        expression = poly.as_expr() if isinstance(poly, sp.Poly) else poly
        return sp.Poly(sp.expand(
            -(r + s_value + 1) * expression.subs(r, r + 1) - expression
        ), r)

    def decompose(poly):
        remainder = sp.Poly(poly, r)
        certificate = sp.Poly(0, r)
        for degree in range(remainder.degree(), 0, -1):
            coefficient = remainder.nth(degree)
            if coefficient:
                addition = sp.Poly(-coefficient * r ** (degree - 1), r)
                certificate += addition
                remainder -= gosper_operator(addition)
        assert remainder.degree() <= 0
        scalar = remainder.nth(0)
        assert sp.Poly(poly, r) == gosper_operator(certificate) + sp.Poly(scalar, r)
        return certificate, scalar

    def bell_lambda(poly):
        poly = sp.Poly(poly, r)
        total = 0
        for degree in range(poly.degree() + 1):
            moment = (-1) ** degree * sum(
                comb(degree, index) * (s_value + 1) ** (degree - index)
                * int(sp.bell(index))
                for index in range(degree + 1)
            )
            total += poly.nth(degree) * moment
        return sp.expand(total)

    residual_sum = sum(
        (-1) ** index * factorial(index + s_value)
        for index in range(1, length + 1)
    )

    def check_polynomial_row(row_poly):
        certificate, scalar = decompose(row_poly)
        assert scalar == bell_lambda(row_poly)
        direct = sum(
            (-1) ** index * factorial(index + s_value) * row_poly.eval(index)
            for index in range(1, length + 1)
        )
        endpoint = (
            (-1) ** (length + 1) * factorial(length + s_value + 1)
            * certificate.eval(length + 1)
            + factorial(s_value + 1) * certificate.eval(1)
            + residual_sum * scalar
        )
        assert direct == endpoint

    # These are all ordinary high rows for N=1.
    for displacement in range(0, 3):
        row_poly = sp.Poly(sp.expand(
            p_poly.as_expr() * sp.rf(r + beta, displacement)
            * phi(r + anchor + displacement)
        ), r)
        check_polynomial_row(row_poly)

    assert phi(-1) == 1
    exceptional_numerator = sp.Poly(sp.expand(
        p_poly.as_expr() * phi(r + anchor - 1)
    ), r)
    quotient, remainder = sp.div(exceptional_numerator, sp.Poly(r + anchor, r))
    assert remainder == sp.Poly(p_poly.eval(-anchor), r)
    check_polynomial_row(quotient)

    rho = sum(
        sp.Rational((-1) ** index * factorial(index + s_value), index + anchor)
        for index in range(1, length + 1)
    )
    direct_exceptional = sum(
        sp.Rational(
            (-1) ** index * factorial(index + s_value)
            * exceptional_numerator.eval(index),
            index + anchor,
        )
        for index in range(1, length + 1)
    )
    certificate, scalar = decompose(quotient)
    collapsed_exceptional = (
        (-1) ** (length + 1) * factorial(length + s_value + 1)
        * certificate.eval(length + 1)
        + factorial(s_value + 1) * certificate.eval(1)
        + residual_sum * scalar
        + rho * p_poly.eval(-anchor)
    )
    assert direct_exceptional == collapsed_exceptional
    assert residual_sum != 0 and rho != 0
    assert (1 if residual_sum > 0 else -1) == (-1) ** length
    assert (1 if rho > 0 else -1) == (-1) ** length


if __name__ == "__main__":
    audit()
    print("Note 1926 high-factorial Gosper collapse: PASS")

