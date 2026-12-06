#!/usr/bin/env python3
"""Exponent audit for Note 1478's conditional Massold closure."""

import sympy as sp

D, d = sp.symbols("D d", positive=True)
cS, cT, cDeg, cH, cE, cF = sp.symbols(
    "cS cT cDeg cH cE cF", positive=True
)

S = cS * D
DM = cDeg * D
V = cE * D**2 * sp.log(D)
H_quadratic = cH * D**2
H_factorial = cF * D**2 * sp.log(D)

R_quadratic = sp.factor(S**d * V / (DM**d * (DM + H_quadratic)))
R_factorial = sp.factor(S**d * V / (DM**d * (DM + H_factorial)))

assert sp.simplify(
    sp.limit(R_quadratic / sp.log(D), D, sp.oo)
    - cS**d * cE / (cDeg**d * cH)
) == 0
assert sp.simplify(
    sp.limit(R_factorial, D, sp.oo)
    - cS**d * cE / (cDeg**d * cF)
) == 0
assert sp.limit(V / S, D, sp.oo) == sp.oo
assert sp.limit(H_quadratic / S, D, sp.oo) == sp.oo

print("quadratic low-height packet / Massold exponent audit: passed")

