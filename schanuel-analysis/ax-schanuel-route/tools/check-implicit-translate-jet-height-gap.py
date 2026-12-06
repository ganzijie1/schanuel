#!/usr/bin/env python3
"""Finite-order checks for Note 1583."""

import sympy as sp


# One implicit inversion: A*y+y^2=x has denominator A^(2m-1).
x = sp.symbols("x")
A = sp.symbols("A", positive=True)
exact_branch = (-A + sp.sqrt(A**2 + 4 * x)) / 2
series = sp.series(exact_branch, x, 0, 7).removeO().expand()
expected = [
    1 / A,
    -1 / A**3,
    2 / A**5,
    -5 / A**7,
    14 / A**9,
    -42 / A**11,
]
for order, coefficient in enumerate(expected, 1):
    assert sp.simplify(series.coeff(x, order) - coefficient) == 0


# Gauge ambiguity: multiplication by 1+c*x preserves the zero germ and
# differential but changes the quadratic jet by an arbitrary parameter c.
y, c, b = sp.symbols("y c b")
F = y - x - b * x**2
F_tilde = sp.expand((1 + c * x) * F)
origin = {x: 0, y: 0}
assert F.subs(origin) == F_tilde.subs(origin) == 0
assert sp.diff(F, x).subs(origin) == sp.diff(F_tilde, x).subs(origin)
assert sp.diff(F, y).subs(origin) == sp.diff(F_tilde, y).subs(origin)
quadratic_change = sp.expand(F_tilde - F)
assert sp.expand(quadratic_change).coeff(x, 2) == -c
assert sp.expand(quadratic_change).coeff(x, 1).coeff(y, 1) == c


# Function-field model (4.1): its first sigma coefficient is
# 2*a-1/(1+a), a nonconstant rational function with a controlled pole.
a, sigma, yy = sp.symbols("a sigma yy")
phi = (1 + a) * sp.exp(yy + 2 * a * sigma + sigma**2) / (1 + a + sigma) - 1
linear_sigma = sp.simplify(sp.diff(phi, sigma).subs({sigma: 0, yy: 0}))
assert sp.simplify(linear_sigma - (2 * a - 1 / (1 + a))) == 0
num, den = sp.cancel(linear_sigma).as_numer_denom()
assert sp.degree(num, a) == 2
assert sp.degree(den, a) == 1
assert sp.simplify(den.subs(a, -1)) == 0

print("implicit inversion: A^(2m-1) denominators verified through order 6")
print("gauge test: fixed differential, arbitrary quadratic coefficient")
print("function-field jet: nonconstant rational coefficient with one pole")
print("PASS: symbolic jet control does not imply number-field height")
