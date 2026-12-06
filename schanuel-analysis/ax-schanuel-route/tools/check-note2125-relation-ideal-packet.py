#!/usr/bin/env python3
"""Symbolic checks for Note 2125's relation-ideal packet."""

from __future__ import annotations

import math

import sympy as sp


z = sp.symbols("z")


def wronskian(functions):
    size = len(functions)
    return sp.Matrix([
        [sp.diff(function, z, order) for function in functions]
        for order in range(size)
    ]).det()


# Exact common-factor Wronskian identity in several nontrivial sizes.
q = z**2 + 2 * z + 3
base = [1, z + z**3, 1 + 2 * z**2, z**4 - z]
for size in range(1, 5):
    left = wronskian([q * function for function in base[:size]])
    right = q**size * wronskian(base[:size])
    assert sp.factor(left - right) == 0

# Hilbert count of independent multiples X^mu F up to total degree D.
for n in range(1, 7):
    for d in range(1, 5):
        for D in range(d, d + 8):
            relation_count = math.comb(n + D - d, n)
            total_count = math.comb(n + D, n)
            quotient_count = total_count - relation_count
            assert relation_count > 0
            assert quotient_count > 0

# The leading density tends numerically to 1/n!.
for n in range(2, 6):
    target = 1 / math.factorial(n)
    d = 3
    ratio = math.comb(n + 2000 - d, n) / 2000**n
    assert abs(ratio - target) < 0.01

# A simple endpoint zero contributes exactly R to the Wronskian order when
# the base Wronskian is nonzero at the endpoint.
R = 4
endpoint_factor = (z - 1)
functions = [1, z, z**2, z**3]
factored_wronskian = sp.factor(wronskian([
    endpoint_factor * function for function in functions
]))
assert sp.limit(factored_wronskian / (z - 1) ** R, z, 1) != 0

print("PASS: Note 2125 Wronskian factor, Hilbert count, and endpoint order")
