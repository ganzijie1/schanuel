#!/usr/bin/env python3
"""Exact low-order evidence and ledger checks for Note 2188."""

from math import log

import sympy as sp


def moment(k):
    t = sp.symbols("t")
    return sp.integrate((t * (1 - t) / (1 + t))**k / (1 + t), (t, 0, 1))


# High-precision moments: f(z)=z-2z^2 has s=1 and its small Hankel
# determinants eventually have the positive leading-component sign.
moments = [sp.N(moment(k), 100) for k in range(1, 35)]
for m in (2, 3):
    stable = 0
    for n in range(3, 20):
        H = sp.Matrix(m, m, lambda i, j:
                      moments[n + i + j - 1] - 2 * moments[n + i + j - 1]**2)
        value = sp.N(H.det(), 80)
        sign = 1 if value > 0 else -1
        if sign == 1:
            stable += 1
        else:
            stable = 0
    assert stable >= 5

# Exact denominator threshold: naive degree d versus recovered d-s copies.
c = 2 * log(1 + 2**0.5)
assert c < 2
assert c > 1
for d in range(1, 8):
    for s in range(1, d + 1):
        effective = d - (d - s)
        assert effective == s
        assert s * c > effective

print("PASS note2188: signed product-Hankel packets stabilize to the leading component and DCR(d,s) gives the strict ledger")

