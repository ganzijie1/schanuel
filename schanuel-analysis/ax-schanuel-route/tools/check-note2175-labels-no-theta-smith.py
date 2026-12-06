#!/usr/bin/env python3
"""Finite lattice models for Note 2175's label/Smith separation."""

from __future__ import annotations

from itertools import combinations
from math import gcd

import sympy as sp

# Label factors are represented by independent nonzero diagonal scalars.
# After localizing at them they cannot change the theta Smith factors.
for Q, p in ((2, 1), (3, 2), (5, 3), (13, 8)):
    for levels in range(1, 6):
        labels = sp.symbols(f"l0:{2*levels}", nonzero=True)
        theta = sp.zeros(levels, 2*levels)
        for j in range(levels):
            theta[j, 2*j] = Q*labels[2*j]
            theta[j, 2*j+1] = p*labels[2*j+1]

        # Selecting all p-coordinates gives a nonzero maximal minor with no
        # Q factor.  Diagonal label scaling cannot force Q-content.
        p_columns = [2*j+1 for j in range(levels)]
        minor = sp.factor(theta[:, p_columns].det())
        assert sp.factor(minor / p**levels
                         / sp.prod(labels[j] for j in p_columns)) == 1

        # At the integral specialization label=1, the maximal-minor divisor
        # remains one exactly as in Note 2174.
        integral = theta.subs({label: 1 for label in labels})
        divisor = 0
        for columns in combinations(range(2*levels), levels):
            divisor = gcd(divisor, abs(int(integral[:, columns].det())))
        assert divisor == 1

print("PASS: diagonal labels and analytic grouping create no theta Q-content")
