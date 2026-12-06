#!/usr/bin/env python3
"""Exact checks for Note 2299's polarized Chebyshev installation."""

from math import gcd, log

import sympy as sp

x, S = sp.symbols("x S")
qstar = x * (x**4 - x**3 + 2*x**2 - 2*x + 1)
ideal = x * (x - 1) * (1 + x**2)**2


def phi(poly):
    dpoly = sp.expand(sp.diff(poly, x) + poly)
    endpoint = sp.expand(poly.subs(x, 1))
    quotient = sp.Poly(sp.cancel((dpoly - endpoint) / (1 + x**2)), x)
    rational = 4 * sum(
        coefficient / sp.Rational(power[0] + 1)
        for power, coefficient in quotient.terms()
    )
    return sp.expand(endpoint * S + rational)


def chebyshev_row(index, center, C, h=1):
    signed_degree = index - center
    degree = abs(signed_degree)
    envelope = (1 - x)**h * x**(C - 1)
    P = sp.expand(envelope * sp.chebyshevt(degree, 1/x))
    if degree == 0:
        D = sp.Integer(0)
    else:
        sign = 1 if signed_degree > 0 else -1
        D = sp.expand(sign * envelope * sp.chebyshevu(degree - 1, 1/x))
    return signed_degree, P, D


# The oriented hyperbolic product identity, including opposite signs.
for center in range(1, 4):
    C = 2 * center + 5
    rows = [chebyshev_row(r, center, C) for r in range(2 * center + 1)]
    envelope = (1 - x) * x**(C - 1)
    for mr, Pr, Dr in rows:
        assert sp.rem(Dr, x, domain=sp.QQ) == 0
        for mk, Pk, Dk in rows:
            core = sp.expand(Pr * Pk - (1 - x**2) * Dr * Dk / x**2)
            expected = sp.expand(
                envelope**2 * sp.chebyshevt(abs(mr - mk), 1/x)
            )
            assert sp.expand(core - expected) == 0


# Primitive low-order audit of the two simplest rank-one borders.  The raw
# packet is scalable and nonzero, but it is not an irrationality packet.
for boundary_mode in ("onehot", "ones"):
    for size in range(2, 6):
        center = (size - 1) // 2
        C = size + center + 1
        rows = [chebyshev_row(r, center, C) for r in range(size)]
        boundary = [
            1 if boundary_mode == "ones" or r == 0 else 0
            for r in range(size)
        ]
        matrix = []
        for r, (mr, Pr, Dr) in enumerate(rows):
            line = []
            for k, (mk, Pk, Dk) in enumerate(rows):
                core = sp.expand(
                    Pr * Pk - (1 - x**2) * Dr * Dk / x**2
                )
                product = sp.expand(
                    boundary[r] * boundary[k] * qstar**2
                    + boundary[r] * qstar * ideal * Pk
                    + boundary[k] * qstar * ideal * Pr
                    + ideal**2 * core
                )
                line.append(phi(product))
            matrix.append(line)

        determinant = sp.Poly(sp.factor(sp.Matrix(matrix).det()), S)
        assert determinant.degree() == 1
        A = sp.Rational(determinant.coeff_monomial(S))
        B = sp.Rational(determinant.coeff_monomial(1))
        denominator = sp.ilcm(int(A.q), int(B.q))
        Ai, Bi = int(A * denominator), int(B * denominator)
        content = gcd(abs(Ai), abs(Bi))
        Ai, Bi = Ai // content, Bi // content
        value = abs(float(sp.N(Ai * (sp.E + sp.pi) + Bi, 40)))
        height = max(abs(Ai), abs(Bi))
        root_error = abs(float(sp.N(-sp.Rational(Bi, Ai) - (sp.E + sp.pi), 40)))
        assert root_error > 4
        assert log(value) / log(height) > 1

print("note2299 polarized Chebyshev identity and primitive scans verified")
