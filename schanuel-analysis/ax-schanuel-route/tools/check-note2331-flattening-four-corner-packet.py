#!/usr/bin/env python3
"""Check the extended-flattening four-corner Tate-square packet."""

import sympy as sp

ell, emm, t, dilog = sp.symbols("ell m T D")


def flattening(first, second):
    return dilog+sp.Rational(1, 2)*(ell+first*t)*(emm+second*t)


mixed = (flattening(1, 1)-flattening(1, 0)
         -flattening(0, 1)+flattening(0, 0))
assert sp.expand(mixed-sp.Rational(1, 2)*t**2) == 0

weights = {"cusp": 2, "1/3": 1, "2/3": -1,
           "-1/2": 2, "1/2": -2}
assert sum(weights.values()) == 2
assert sum(weight for sheet, weight in weights.items() if sheet != "cusp") == 0
assert sp.expand(sum(weights.values())*mixed-t**2) == 0
assert sp.expand(sum(weight for sheet, weight in weights.items()
                     if sheet != "cusp")*mixed) == 0
assert sp.expand(weights["cusp"]*mixed-t**2) == 0

print("note2331 five-sheet flattening square leaves exactly the cusp Tate square")

