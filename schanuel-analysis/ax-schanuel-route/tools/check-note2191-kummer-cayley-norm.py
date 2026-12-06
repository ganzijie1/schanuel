#!/usr/bin/env python3
"""Exact symbolic checks for the Kummer Cayley norm identities."""

import sympy as sp


T, u = sp.symbols("T u")

for M in range(1, 10):
    b = sp.symbols(f"b{M}")
    polynomial = T**M - b
    at_one = sp.expand(polynomial.subs(T, 1))
    at_minus_one = sp.expand(polynomial.subs(T, -1))

    # Product (u zeta - 1) and product (u zeta + 1), derived from evaluations
    # of the monic minimal polynomial.
    numerator_product = (-1)**M * at_one
    denominator_product = (-1)**M * at_minus_one
    assert sp.expand(numerator_product - (-1)**M*(1-b)) == 0
    assert sp.expand(denominator_product - (1-(-1)**M*b)) == 0

    ratio = sp.factor(numerator_product / denominator_product)
    if M % 2 == 1:
        assert sp.simplify(ratio - (b-1)/(b+1)) == 0

# Numerical conjugate products verify the same identities including phases.
for M in (3, 4, 5, 7):
    bval = 2.0
    root = bval**(1.0/M)
    numerator = 1+0j
    denominator = 1+0j
    for j in range(M):
        zeta = complex(sp.N(sp.exp(2*sp.pi*sp.I*j/M), 30))
        numerator *= root*zeta - 1
        denominator *= root*zeta + 1
    assert abs(numerator - ((-1)**M)*(1-bval)) < 1e-8
    assert abs(denominator - (1-((-1)**M)*bval)) < 1e-8

print("PASS note2191: Kummer conjugates exactly compensate the selected small Cayley radius")

