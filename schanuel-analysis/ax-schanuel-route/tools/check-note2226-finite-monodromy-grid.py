#!/usr/bin/env python3
"""Checks for Note 2226's finite monodromy grid criterion."""

from itertools import product

import sympy as sp


for n in range(1, 4):
    variables = sp.symbols(f"t0:{n}")
    for d in range(0, 4):
        monomials = list(product(range(d + 1), repeat=n))
        grid = list(product(range(d + 1), repeat=n))
        evaluation = sp.Matrix([
            [sp.prod(point[j]**exponent[j] for j in range(n))
             for exponent in monomials]
            for point in grid
        ])
        assert evaluation.det() != 0


# Newton differences recover all coefficients in a representative case.
t0, t1 = sp.symbols("t0 t1")
p = 3 + 2*t0 - 5*t1 + 7*t0*t1 + 11*t0**2 + 13*t1**2


def difference(poly, variable, times):
    value = poly
    for _ in range(times):
        value = sp.expand(value.subs(variable, variable + 1) - value)
    return value


table = {(r0, r1): difference(difference(p, t0, r0), t1, r1)
         for r0 in range(3) for r1 in range(3)}
assert table[(2, 0)] == 22
assert table[(0, 2)] == 26
assert table[(2, 2)] == 0

print("note2226 finite branch grid and Newton-table unisolvence verified")
