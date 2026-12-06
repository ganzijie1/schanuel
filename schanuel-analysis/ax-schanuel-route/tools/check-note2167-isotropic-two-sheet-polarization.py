#!/usr/bin/env python3
"""Exact checks for Note 2167's isotropic two-sheet polarization."""

from __future__ import annotations

import sympy as sp

x, S = sp.symbols("x S")
i = sp.I

qstar = x * (x**4 - x**3 + 2*x**2 - 2*x + 1)
ideal = x * (x - 1) * (1 + x**2)**2
rho = 4 * (1 + x)**2 / (1 + x**2)**2


def in_v(q: sp.Expr) -> bool:
    return all(sp.simplify(value) == 0 for value in (
        q.subs(x, 0),
        q.subs(x, i) - q.subs(x, 1),
        q.subs(x, -i) - q.subs(x, 1),
        sp.diff(q, x).subs(x, i),
        sp.diff(q, x).subs(x, -i),
    ))


def phi_polynomial(q: sp.Expr) -> sp.Expr:
    """Return Phi(q) as an exact polynomial in S."""
    dq = sp.expand(sp.diff(q, x) + q)
    endpoint = sp.expand(q.subs(x, 1))
    quotient = sp.cancel((dq - endpoint) / (1 + x**2))
    assert sp.denom(quotient) == 1
    rational = -q.subs(x, 0) + 4 * sp.integrate(quotient, (x, 0, 1))
    assert not rational.has(sp.pi, sp.log(2))
    return sp.expand(endpoint * S + rational)


assert in_v(qstar)
assert qstar.subs(x, 1) == 1
for degree in range(7):
    assert in_v(sp.expand(ideal * x**degree))

samples = [qstar, ideal, ideal*x, qstar + 2*ideal*x**2]
for q in samples:
    for r in samples:
        product = sp.expand(q*r)
        dq = sp.expand(sp.diff(product, x) + product)
        assert sp.simplify(dq.subs(x, i) - product.subs(x, 1)) == 0
        assert sp.simplify(dq.subs(x, -i) - product.subs(x, 1)) == 0
        projected = phi_polynomial(product)
        assert sp.Poly(projected, S).degree() <= 1
        assert sp.Poly(projected, S).coeff_monomial(S) == product.subs(x, 1)

assert sp.simplify(ideal**2 * rho - 4*x**2*(1 - x**4)**2) == 0
for n in range(20):
    direct = sp.integrate(sp.cancel(ideal**2 * x**n * rho), (x, 0, 1))
    formula = 4 * (sp.Rational(1, n+3) - sp.Rational(2, n+7)
                   + sp.Rational(1, n+11))
    assert sp.simplify(direct - formula) == 0
    assert not direct.has(sp.pi, sp.log(2))

for size in range(2, 6):
    alpha = [1] + [0] * (size - 1)
    beta = [1] + [0] * (size - 1)
    matrix = []
    matrix_without_second_sheet = []
    for r in range(size):
        row = []
        row0 = []
        for k in range(size):
            plus_product = sp.expand(
                (alpha[r] * qstar + ideal*x**r)
                * (beta[k] * qstar + ideal*x**k)
            )
            signed_correction = sp.expand((-1)**r * ideal**2*x**(r+k))
            row.append(phi_polynomial(plus_product + signed_correction))
            row0.append(phi_polynomial(plus_product))
        matrix.append(row)
        matrix_without_second_sheet.append(row0)
    determinant = sp.Poly(sp.expand(sp.det(sp.Matrix(matrix))), S)
    determinant0 = sp.Poly(
        sp.expand(sp.det(sp.Matrix(matrix_without_second_sheet))), S)
    assert determinant.degree() <= 1
    assert determinant != determinant0

print("PASS: isotropic border, rank-one period coefficient, and explicit signed Hankel sheet")
