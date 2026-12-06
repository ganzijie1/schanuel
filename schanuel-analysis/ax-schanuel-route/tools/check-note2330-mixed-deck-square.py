#!/usr/bin/env python3
"""Symbolic check of the minimal mixed deck-square contradiction."""

import sympy as sp

x, y, t, q = sp.symbols("x y T q")
relation = x*y-q


def translate(polynomial, first, second):
    return sp.expand(polynomial.subs({x: x+first*t, y: y+second*t},
                                     simultaneous=True))


mixed = (translate(relation, 1, 1)-translate(relation, 1, 0)
         -translate(relation, 0, 1)+translate(relation, 0, 0))
assert sp.expand(mixed-t**2) == 0

# First differences retain the opposite logarithm, so both directions are
# genuinely needed unless one already has a pure deck return theorem.
assert sp.expand(translate(relation, 1, 0)-relation-t*y) == 0
assert sp.expand(translate(relation, 0, 1)-relation-t*x) == 0

print("note2330 mixed 2x2 deck square equals the nonzero Tate square")

