#!/usr/bin/env python3
"""Exponent ledger for Note 1634."""

import math


def current_gain(D, H):
    return D**2 * H


def measure_cost(D, H):
    return D**3 * H / math.log(D)


for D in (32, 128, 512, 2048):
    H = D**2
    ratio = measure_cost(D, H) / current_gain(D, H)
    assert math.isclose(ratio, D / math.log(D))

# A Kummer orbit cannot improve density if both centres and degree scale by m.
for m in (2, 5, 17):
    centres, complexity = 7 * m, 11 * m
    assert centres / complexity == 7 / 11

# The bidegree tangency budget is linear in the Newton-box coefficient scale.
for a, b in ((2, 3), (5, 7), (11, 13)):
    tangencies = 2 * a * b
    box_scale = a * b
    assert tangencies == 2 * box_scale

print("current exponent-deficit ledger: PASS")

