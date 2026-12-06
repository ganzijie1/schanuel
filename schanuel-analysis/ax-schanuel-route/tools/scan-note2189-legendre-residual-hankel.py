#!/usr/bin/env python3
"""Exact primitive scan for J_k=P_k(3) I_k(log 2)."""

from itertools import combinations
from math import gcd, lcm, log

import sympy as sp


S = sp.symbols("S")


def form(k):
    t = sp.symbols("t")
    integrand = t**k * (1-t)**k / (1+t)**(k+1)
    value = sp.integrate(integrand, (t, 0, 1))
    poly = sp.Poly(sp.expand(value).subs(sp.log(2), S), S)
    assert poly.degree() == 1
    return sp.expand(value.subs(sp.log(2), S))


forms = [None] + [form(k) for k in range(1, 40)]

for m in range(2, 7):
    for n in (1, m, 2*m):
        matrix = sp.Matrix(m, m, lambda i, j:
            sp.legendre(n+i+j, 3) * forms[n+i+j])
        determinant = sp.Poly(sp.expand(matrix.det()), S)
        denominator = 1
        for coefficient in determinant.all_coeffs():
            denominator = lcm(denominator, int(sp.denom(coefficient)))
        integers = [int(coefficient * denominator)
                    for coefficient in determinant.all_coeffs()]
        content = 0
        for coefficient in integers:
            content = gcd(content, abs(coefficient))
        primitive = sp.Poly(sum(
            sp.Integer(integers[i] // content) * S**(determinant.degree()-i)
            for i in range(len(integers))), S)
        value = abs(float(sp.N(primitive.as_expr().subs(S, sp.log(2)), 80)))
        degree = primitive.degree()
        height = max(abs(int(c)) for c in primitive.all_coeffs())
        energy = log(value) / (m*m)
        print(m, n, "degree", degree, "log|primitive|/m^2", f"{energy:.6f}",
              "logH/m^2", f"{log(max(height,1))/(m*m):.6f}")

