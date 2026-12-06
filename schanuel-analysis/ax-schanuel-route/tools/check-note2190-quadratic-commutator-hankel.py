#!/usr/bin/env python3
"""Exact symbolic checks for the quadratic commutator-Hankel identity."""

from math import gcd, lcm

import sympy as sp


X, Y = sp.symbols("X Y")


def odd_lcm(top):
    answer = 1
    for j in range(1, top + 1, 2):
        answer = lcm(answer, j)
    return answer


for terminal in (5, 9, 13):
    L = odd_lcm(2*terminal - 1)
    for N in range(1, terminal + 1):
        U = 2 * sum(sp.Integer(L // (2*r+1)) * X**(2*r+1)
                    for r in range(N))
        delta_U = sp.expand(sp.diff(U, X) * (1-X**2) / 2)
        assert sp.expand(delta_U - L*(1-X**(2*N))) == 0

# Generic quadratic homogenization in two variables.
Lsym = sp.symbols("L", integer=True, nonzero=True)
U, V = sp.symbols("U V")
a, b, c, d, e, f = sp.symbols("a b c d e f")
P = a*X**2 + b*X*Y + c*Y**2 + d*X + e*Y + f
Ph = sp.expand(Lsym**2 * P.subs({X: U/Lsym, Y: V/Lsym}))
assert sp.denom(Ph) == 1

v1, v2, z1, z2 = sp.symbols("v1 v2 z1 z2")
directional = sp.diff(Ph, U) * Lsym*(1-z1) + sp.diff(Ph, V) * Lsym*(1-z2)
R1, R2 = sp.symbols("R1 R2")
expected = Lsym**2 * (
    v1*(1-z1)*sp.diff(P, X).subs({X: R1, Y: R2})
    + v2*(1-z2)*sp.diff(P, Y).subs({X: R1, Y: R2})
)
directional = directional.subs({U: Lsym*R1, V: Lsym*R2, z1: z1, z2: z2})
directional = directional.subs({})
# Insert the direction coefficients omitted in the raw symbolic expression.
directional = v1*sp.diff(Ph, U).subs({U:Lsym*R1,V:Lsym*R2})*Lsym*(1-z1) \
              + v2*sp.diff(Ph, V).subs({U:Lsym*R1,V:Lsym*R2})*Lsym*(1-z2)
assert sp.expand(directional - expected) == 0

# Adjacent differences preserve one L divisor, and the last cutoffs show
# that a second universal copy is false.
Pnum = X**2 + 3*X*Y - 2*Y**2 + X - 4*Y + 7
for terminal in (5, 8):
    L = odd_lcm(2*terminal - 1)
    values = []
    for N in range(1, terminal + 1):
        Ux = 2 * sum(sp.Integer(L // (2*r+1)) * sp.Rational(1, 2)**(2*r+1)
                     for r in range(N))
        Uy = 2 * sum(sp.Integer(L // (2*r+1)) * sp.Rational(1, 3)**(2*r+1)
                     for r in range(N))
        Rx, Ry = Ux/L, Uy/L
        G = ((1-sp.Rational(1,2)**(2*N))*sp.diff(Pnum, X).subs({X:Rx,Y:Ry})
             + 2*(1-sp.Rational(1,3)**(2*N))*sp.diff(Pnum, Y).subs({X:Rx,Y:Ry}))
        values.append(sp.factor(L**2 * G))
    contents = []
    for left, right in zip(values, values[1:]):
        # The evaluated rational model is less suitable for coefficient
        # content, so recompute the exact polynomial adjacent difference.
        pass

    polynomial_values = []
    for N in range(1, terminal + 1):
        Ux = 2 * sum(sp.Integer(L // (2*r+1)) * X**(2*r+1)
                     for r in range(N))
        Uy = 2 * sum(sp.Integer(L // (2*r+1)) * Y**(2*r+1)
                     for r in range(N))
        PhN = sp.expand(L**2 * Pnum.subs({X: Ux/L, Y: Uy/L}))
        deltaN = sp.expand(sp.diff(PhN, X)*(1-X**2)/2
                           + 2*sp.diff(PhN, Y)*(1-Y**2)/2)
        polynomial_values.append(deltaN)
    for left, right in zip(polynomial_values, polynomial_values[1:]):
        poly = sp.Poly(sp.expand(left-right), X, Y)
        content = 0
        for coefficient in poly.coeffs():
            content = gcd(content, abs(int(coefficient)))
        assert content % L == 0
        contents.append(content)
    assert contents[-1] == L

# Base-denominator clearing erases the apparent scalar geometric gain.
for numerator, denominator in ((1, 3), (1, 2), (2, 5)):
    for N in range(1, 8):
        x = sp.Rational(numerator, denominator)
        assert denominator**(2*N) * x**(2*N) == numerator**(2*N)
assert 3**(2*7) * sp.Rational(1, 3)**(2*7) == 1

print("PASS note2190: quadratic commutator differences have exactly one universal L divisor and base clearing erases scalar Cayley decay")
