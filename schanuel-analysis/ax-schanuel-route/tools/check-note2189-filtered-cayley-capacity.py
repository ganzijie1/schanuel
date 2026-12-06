#!/usr/bin/env python3
"""Checks the Chebyshev capacity bound and nested-lcm cancellation."""

from math import gcd, lcm

import sympy as sp


v = sp.symbols("v")

# Verify the monic shifted-Chebyshev normalization and its sup bound on a
# dense rational mesh through representative degrees.
for j in range(1, 10):
    p = sp.expand(sp.Rational(1, 2**(2*j-1)) * sp.chebyshevt(j, 2*v-1))
    assert sp.Poly(p, v).LC() == 1
    for a in range(101):
        value = abs(p.subs(v, sp.Rational(a, 100)))
        assert value <= sp.Rational(1, 2**(2*j-1))

# Directly verify the squared Vandermonde bound on exact sample grids.
for m in range(2, 9):
    points = [sp.Rational(a, m-1) for a in range(m)]
    vandermonde2 = sp.prod((points[b]-points[a])**2
                           for a in range(m) for b in range(a+1, m))
    bound = sp.Integer(m)**m * sp.Rational(1, 2)**(2*(m-1)**2)
    assert vandermonde2 <= bound

# Every column lcm divides the common terminal lcm, so their product divides
# one recovered copy per row.
for n in range(1, 8):
    for m in range(1, 8):
        deltas = []
        for j in range(m):
            top = 2*(n+m-1+j)-1
            d = 1
            for odd in range(1, top+1, 2):
                d = lcm(d, odd)
            deltas.append(d)
        L = deltas[-1]
        product = sp.prod(deltas)
        assert L**m % product == 0

print("PASS note2189: shifted Chebyshev gives the interval-capacity bound and one derivative lcm per row clears every column")

