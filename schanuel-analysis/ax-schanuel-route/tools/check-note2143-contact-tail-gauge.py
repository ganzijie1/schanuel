#!/usr/bin/env python3
"""Symbolic checks for Note 2143's contact-tail gauge."""

from __future__ import annotations

import sympy as sp

t = sp.symbols("t")
f = sp.sqrt(1 - t**2)
w = t / (1 + f)

for C in range(3, 7):
    for h in range(3):
        for d in range(5):
            R = (1 - t)**h * t**(C - 1) * w**d
            Rstar = (1 - t)**h * t**(C - 1) * w**(-d) if d else R
            P = (R + Rstar) / 2
            D = t * (Rstar - R) / (2 * f)
            residual = sp.simplify(t * P / f - D)
            assert sp.simplify(residual - t * R / f) == 0
            order = C + d
            series = sp.series(residual, t, 0, order + 6).removeO().expand()
            assert all(series.coeff(t, j) == 0 for j in range(order))
            assert series.coeff(t, order) != 0

            tail = sum(series.coeff(t, j) * t**j
                       for j in range(order, order + 4))
            cleared = sp.Poly(sp.expand(4**(order + 4) * tail), t)
            assert cleared.domain == sp.ZZ

            b, q, k = 2, 3, 1
            gauge = sp.expand(t**(b + k) * (1 - t)**q * tail)
            direct = sp.integrate(gauge, (t, 0, 1))
            beta_sum = sum(
                series.coeff(t, j) * sp.beta(j + b + k + 1, q + 1)
                for j in range(order, order + 4)
            )
            # For integer beta arguments, expand beta into factorials.
            beta_sum = beta_sum.replace(
                lambda z: z.func == sp.beta,
                lambda z: sp.factorial(z.args[0] - 1)
                * sp.factorial(z.args[1] - 1)
                / sp.factorial(z.args[0] + z.args[1] - 1),
            )
            assert sp.simplify(direct - beta_sum) == 0

print("PASS: Note 2143 contact identity, contact order, clearing, and beta tail")

