#!/usr/bin/env python3
"""Exact checks for Note 2123's Stirling-integral logarithmic jets."""

from __future__ import annotations

import math
from itertools import product

import sympy as sp


def multiindices(n, d):
    return sorted(
        [nu for nu in product(range(d + 1), repeat=n) if sum(nu) <= d],
        key=lambda nu: (sum(nu), nu),
    )


def stirling_derivative(cs, nu, k):
    total = 0
    n = len(cs)
    for ks in product(range(k + 1), repeat=n):
        if sum(ks) != k or any(ks[i] < nu[i] for i in range(n)):
            continue
        multinomial = math.factorial(k)
        for ki in ks:
            multinomial //= math.factorial(ki)
        term = sp.Integer(multinomial)
        for i in range(n):
            term *= (
                math.factorial(nu[i])
                * sp.functions.combinatorial.numbers.stirling(
                    ks[i], nu[i], kind=1, signed=True
                )
                * cs[i] ** ks[i]
            )
        total += term
    return sp.expand(total)


z = sp.symbols("z")
c1, c2 = sp.symbols("c1 c2")
cs = [c1, c2]
for nu in multiindices(2, 3):
    function = sp.log(1 + c1 * z) ** nu[0] * sp.log(1 + c2 * z) ** nu[1]
    for k in range(8):
        direct = sp.diff(function, z, k).subs(z, 0)
        assert sp.simplify(direct - stirling_derivative(cs, nu, k)) == 0

# The repaired coefficient determinant 1/90 becomes the integer 2304.
rows = [0, 1, 2, 3, 4, 6]
nus = multiindices(2, 2)
matrix = sp.Matrix([
    [stirling_derivative([sp.Integer(2), sp.Integer(1)], nu, k) for nu in nus]
    for k in rows
])
assert matrix.det() == 2304 == 2**8 * 3**2

# Rational parameters are cleared row-by-row by q^k.
q = 6
rational_cs = [sp.Rational(1, 2), sp.Rational(2, 3)]
for nu in multiindices(2, 3):
    for k in range(8):
        cleared = sp.expand(q**k * stirling_derivative(rational_cs, nu, k))
        assert cleared.is_Integer

print("PASS: Note 2123 Stirling formula, integral repair, and row clearing")
