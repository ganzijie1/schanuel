#!/usr/bin/env python3
"""Exact parity obstruction for Note 2090."""

import sympy as sp


# If phi intertwines -I on an odd exterior power with +I on a Tate scalar,
# then phi = -phi.
phi = sp.symbols("phi")
equivariance_equation = sp.Eq(-phi, phi)
assert sp.solve(equivariance_equation, phi) == [0]

# Exterior parity.
for degree in range(1, 7):
    central_action = (-1) ** degree
    if degree == 3:
        assert central_action == -1

# One plumbing logarithm gives an identically zero graph residual.
dlog_q, dT = sp.symbols("dlog_q dT")
residual = dlog_q - 2 * sp.pi * sp.I * dT
assert sp.simplify(residual.subs(dT, dlog_q / (2 * sp.pi * sp.I))) == 0

print("Note 2090 checks passed: no symplectic scalar and one-node cancellation.")

