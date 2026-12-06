#!/usr/bin/env python3
"""Exact symbolic checks for Note 2128's cardinal exchange identity."""

from __future__ import annotations

import sympy as sp


# Five feature rows in a four-dimensional row space.
t = sp.symbols("t")
h = sp.Matrix([[1, t, t**2, t**3]])
nodes = [sp.Integer(0), sp.Integer(2), sp.Integer(5), sp.Integer(7)]
H = sp.Matrix([[1, node, node**2, node**3] for node in nodes])
assert H.det() != 0

for position, old in enumerate(nodes):
    for new in [sp.Integer(1), sp.Integer(3), sp.Integer(6), sp.Integer(9)]:
        if new in nodes:
            continue
        cardinal = (h.subs(t, new) * H.inv()[:, position])[0]
        changed = H.copy()
        changed[position, :] = h.subs(t, new)
        assert sp.factor(changed.det() / H.det() - cardinal) == 0

# Cardinal interpolation on the retained feature set.
for i, old in enumerate(nodes):
    for j, node in enumerate(nodes):
        value = (h.subs(t, node) * H.inv()[:, i])[0]
        assert value == int(i == j)

# Verify the beta Vandermonde exchange factor exactly without gamma logs.
n, b, q = 4, 3, 2
A = [0, 2, 5, 7]
old, new = 2, 6

def beta_weight(feature):
    return sp.factorial(feature + b) / sp.factorial(feature + b + q + n)

def beta_alternant(features):
    value = sp.prod(beta_weight(feature) for feature in features)
    value *= sp.prod(features[j] - features[i]
                     for i in range(len(features))
                     for j in range(i + 1, len(features)))
    return sp.factor(value)

B_old = beta_alternant(A)
B_new = beta_alternant(sorted((set(A) - {old}) | {new}))
ratio = beta_weight(new) / beta_weight(old)
ratio *= sp.prod(abs(new - z) / abs(old - z) for z in A if z != old)
assert sp.factor(abs(B_new / B_old) - ratio) == 0

print("PASS: Note 2128 cardinal and beta exchange identities")
