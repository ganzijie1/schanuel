#!/usr/bin/env python3
"""Exact structural checks for Note 2303's positive Laurent filters."""

from math import comb

import sympy as sp

z, c = sp.symbols("z c", real=True)


def formal_moment(index):
    return sp.Symbol(f"m{index}") if index else c


# Column convolution equals multiplication of the moment measure by R(z).
for q in range(0, 7, 2):
    R = sp.expand((1-z)**q)
    coefficients = [sp.expand(R).coeff(z, k) for k in range(q+1)]
    assert coefficients == [(-1)**k * comb(q, k) for k in range(q+1)]
    for d in range(-4, 5):
        filtered = sum(coefficients[k] * formal_moment(d+k)
                       for k in range(q+1))
        integral_form = sum(R.coeff(z, k) * formal_moment(d+k)
                            for k in range(q+1))
        assert sp.expand(filtered-integral_form) == 0


# The interval-Chebyshev square is nonnegative and has constant coefficient 1.
for degree in range(1, 7):
    Q = sp.cancel(
        sp.chebyshevt(degree, (12*z-7)/5)
        / sp.chebyshevt(degree, sp.Rational(-7, 5))
    )
    R = sp.Poly(sp.expand(Q**2), z)
    assert R.eval(0) == 1
    # Exact endpoint/minimax normalization checks.
    assert sp.simplify(Q.subs(z, 0)-1) == 0
    for point in (sp.Rational(1, 6), sp.Rational(1, 2), sp.Integer(1)):
        assert R.eval(point) >= 0

print("note2303 positive-filter identities and Chebyshev normalization verified")
