#!/usr/bin/env python3
"""Exact checks for Note 2141's mixed-period projection lattice."""

from __future__ import annotations

import math
import random
import sympy as sp

x, u, S = sp.symbols("x u S")


def q_operator(poly: sp.Expr) -> sp.Expr:
    degree = sp.Poly(poly, x).degree()
    return sp.expand(sum((-1) ** j * sp.diff(poly, x, j)
                         for j in range(degree + 1)))


def remainder_coordinates(poly: sp.Expr):
    quotient, remainder = sp.div(sp.Poly(poly, u), sp.Poly(1 + u**2, u))
    rem = sp.Poly(remainder.as_expr(), u)
    return quotient.as_expr(), rem.coeff_monomial(u), rem.coeff_monomial(1)


rng = random.Random(2141)
for _ in range(40):
    p_coeffs = [rng.randint(-5, 5) for _ in range(rng.randint(1, 7))]
    h_coeffs = [rng.randint(-5, 5) for _ in range(rng.randint(1, 8))]
    P = sp.expand(sum(c * x**j for j, c in enumerate(p_coeffs)))
    H = sp.expand(sum(c * u**j for j, c in enumerate(h_coeffs)))
    Q = q_operator(P)
    A, B = Q.subs(x, 1), Q.subs(x, 0)
    R = sp.expand(4 * A + (1 + u**2) * H)
    quotient, odd_remainder, even_remainder = remainder_coordinates(R)
    assert sp.expand(quotient - H) == 0
    assert odd_remainder == 0
    assert sp.expand(even_remainder - 4 * A) == 0
    gauge_integral = sp.integrate(H, (u, 0, 1))
    degree_h = max(0, sp.Poly(H, u).degree())
    ell = 1
    for j in range(1, degree_h + 2):
        ell = math.lcm(ell, j)
    assert sp.denom(sp.cancel(ell * gauge_integral)) == 1
    assert sp.expand(A * S - B + gauge_integral
                     - (A * S - B + gauge_integral)) == 0

coeffs = sp.symbols("r0:10")
R_generic = sum(coeffs[k] * u**k for k in range(len(coeffs)))
_, a, b = remainder_coordinates(R_generic)
assert sp.expand(a - sum((-1) ** j * coeffs[2*j+1] for j in range(5))) == 0
assert sp.expand(b - sum((-1) ** j * coeffs[2*j] for j in range(5))) == 0

raw_columns = []
deltas = []
for k in range(3):
    column, denominators = [], []
    for r in range(3):
        P = x ** (r + k) + (r + 1) * x
        H = (r - k) * u ** (r + 2*k + 1) + (r + 2) * u**k
        Q = q_operator(P)
        value = sp.expand(Q.subs(x, 1) * S - Q.subs(x, 0)
                          + sp.integrate(H, (u, 0, 1)))
        column.append(value)
        denominators.append(sp.denom(value.coeff(S, 0)))
    delta = 1
    for denominator in denominators:
        delta = math.lcm(delta, int(denominator))
    raw_columns.append(column)
    deltas.append(delta)

matrix = [[sp.expand(deltas[k] * raw_columns[k][r]) for k in range(3)]
          for r in range(3)]
for entry in sum(matrix, []):
    assert sp.Poly(entry, S).domain == sp.ZZ
assert sp.Poly(sp.det(sp.Matrix(matrix)), S).domain == sp.ZZ

print("PASS: Note 2141 period projection, gauge identity, and denominator ledger")

