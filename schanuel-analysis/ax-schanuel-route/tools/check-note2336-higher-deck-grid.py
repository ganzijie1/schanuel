#!/usr/bin/env python3
"""Check the all-order mixed deck finite-difference identity."""

from math import factorial

import sympy as sp

x, y, t, q = sp.symbols("x y T q")


def difference(polynomial, variable, order):
    result = polynomial
    for _ in range(order):
        result = sp.expand(result.subs(variable, variable+t)-result)
    return sp.expand(result)


for order in range(1, 9):
    relation_power = (x*y-q)**order
    mixed = difference(difference(relation_power, x, order), y, order)
    expected = factorial(order)**2*t**(2*order)
    assert sp.expand(mixed-expected) == 0

    # One fewer difference cannot isolate a constant Tate anchor.
    lower = difference(difference(relation_power, x, order-1), y, order)
    assert sp.Poly(lower, x, y).total_degree() > 0

print("note2336 kth mixed deck grid leaves (k!)^2 T^(2k)")

