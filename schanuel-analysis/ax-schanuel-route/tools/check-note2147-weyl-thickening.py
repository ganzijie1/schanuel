#!/usr/bin/env python3
"""Checks for Note 2147's generalized Weyl solutions and Hilbert thickening."""

from __future__ import annotations

import math
import sympy as sp

h1, h2, a, s = sp.symbols("h1 h2 a s", nonzero=True)
phi = sp.exp(s * (a*h1 + a**2*h2))

# P(X,Y)=X^2-Y gives D = d_h1^2 - s*d_h2.
def D(expr):
    return sp.expand(sp.diff(expr, h1, 2) - s * sp.diff(expr, h2))


for r in range(6):
    q = sum((j + 1) * h1**j * h2**(r - j) for j in range(r + 1))
    value = q * phi
    for _ in range(r + 1):
        value = sp.simplify(D(value))
    assert sp.simplify(value) == 0


def thick_count(n, d, r, T):
    degree = (r + 1) * d
    return math.comb(n + T, n) - (
        0 if T < degree else math.comb(n + T - degree, n)
    )


# Fixed thickness gives T^(n-1), growing thickness r~T gives T^n.
for T in range(20, 80, 5):
    fixed = thick_count(2, 2, 1, T)
    growing = thick_count(2, 2, T // 4, T)
    assert fixed < 10 * T
    assert growing > T*T // 4

# Exact enumeration for leading monomial X^((r+1)d).
for d in range(1, 4):
    for r in range(4):
        wall = (r + 1) * d
        for T in range(10):
            enumerated = sum(
                1 for i in range(T + 1) for j in range(T + 1 - i)
                if i < wall
            )
            assert enumerated == thick_count(2, d, r, T)

print("PASS: Note 2147 generalized Weyl annihilation and thick Hilbert count")

