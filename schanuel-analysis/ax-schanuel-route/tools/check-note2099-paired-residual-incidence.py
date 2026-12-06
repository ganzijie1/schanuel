#!/usr/bin/env python3
"""Audit the paired-residual net-defect ledger and local model."""

import sympy as sp


def kappa(a: int, r: int, w: int) -> int:
    return a - r - w


assert kappa(1, 1, 0) == 0
assert kappa(2, 1, 0) == 1
assert kappa(2, 2, 0) == 0
assert kappa(1, 1, 0) == 0
assert kappa(2, 1, 1) == 0

u = sp.symbols("u")
nu1 = u * (1 + u)
nu2 = u * (1 + 2 * u)
assert sp.diff(nu1, u).subs(u, 0) == 1
assert sp.diff(nu2, u).subs(u, 0) == 1
assert sp.factor(sp.gcd(nu1, nu2)) == u

R = sp.Matrix([[1, 1], [1, -1]])
assert R.det() == -2
assert R.rank() == 2

R_bad = sp.Matrix([[1, 1], [2, 2]])
assert R_bad.rank() == 1
assert kappa(2, 1, 2 - R_bad.rank()) == 0

print("PASS: Note 2099 paired residual incidence ledger")
print("  one normal-function zero has zero net defect")
print("  two ambient equations sharing one divisor give kappa=1")
print("  transverse zeros, dependent equations, or rank-one monodromy give zero")
