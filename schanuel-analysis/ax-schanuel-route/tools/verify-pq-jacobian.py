#!/usr/bin/env python3
"""Verify that the rational coordinates P,Q are generically independent."""

import sympy as sp

A, B = sp.symbols("A B")
P = A * (1 + A * B) / B
Q = B * (1 + A * B) / A
jacobian = sp.factor(sp.det(sp.Matrix([[sp.diff(P, A), sp.diff(P, B)],
                                       [sp.diff(Q, A), sp.diff(Q, B)]])))
print("P*Q =", sp.factor(P * Q))
print("P/Q =", sp.factor(P / Q))
print("Jacobian =", jacobian)
assert jacobian != 0

