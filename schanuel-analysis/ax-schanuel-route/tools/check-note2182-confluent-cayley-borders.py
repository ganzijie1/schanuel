#!/usr/bin/env python3
"""Exact checks for polynomial-exponential confluent boundary rank."""

from itertools import combinations

import sympy as sp


t, lam = sp.symbols("t lam", nonzero=True)

for r in range(0, 7):
    coeffs = sp.symbols(f"c0:{r + 1}")
    p = sum(coeffs[h] * t**h / sp.factorial(h) for h in range(r + 1))
    f = p * sp.exp(lam * t)
    for j in range(0, 10):
        jet = sp.diff(f, t, j).subs(t, 0)
        formula = sum(sp.binomial(j, h) * lam**(j-h) * coeffs[h]
                      for h in range(min(r, j) + 1))
        assert sp.simplify(jet - formula) == 0

    # Consecutive confluent geometric vectors have full rank r+1.
    V = sp.Matrix(r + 1, r + 1, lambda j, h:
                  sp.binomial(j, h) * lam**(j-h))
    assert sp.factor(V.det()) == 1

# A rank-d update cannot contribute more than d selected update columns.
# Check the Q^(m-d) divisibility on generic exact examples.
Q, pvar = sp.symbols("Q p", integer=True)
for m in range(2, 7):
    C = sp.diag(*range(2, m + 2))
    for d in range(1, m + 1):
        U = sp.Matrix(m, d, lambda i, j: (i + 1) ** j)
        V = sp.Matrix(m, d, lambda i, j: (i + 2) ** j)
        determinant = sp.Poly(sp.expand((Q * C + pvar * U * V.T).det()), Q, pvar)
        for (q_power, p_power), coefficient in determinant.terms():
            if coefficient:
                assert q_power >= m - d

print("PASS note2182: degree-r polynomial-exponential jets have exact confluent rank r+1 and cost at most r+1 Q factors")

