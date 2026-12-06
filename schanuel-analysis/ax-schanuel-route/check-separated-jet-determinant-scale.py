"""Finite-scale audit of the exact determinant in Notes 419--420."""

import importlib.util
import math
import os
from fractions import Fraction


os.chdir(os.path.dirname(__file__))
spec = importlib.util.spec_from_file_location(
    "balanced", "check-balanced-eisenstein-wronskian.py"
)
balanced = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(balanced)
transition = balanced.transition

values = {0: Fraction(1)}
for level in range(1, 39):
    weight = 2 * level + 4
    current, _, _ = transition.global_polynomial(weight)
    previous, _, _ = transition.global_polynomial(weight - 2)
    second = balanced.multiply([2, -1], previous)
    wronskian = balanced.subtract(
        balanced.multiply(current, balanced.derivative(second)),
        balanced.multiply(second, balanced.derivative(current)),
    )
    divisor = balanced.content(wronskian)
    values[level] = sum(
        Fraction(coefficient // divisor) * Fraction(-1, 2) ** power
        for power, coefficient in enumerate(wronskian)
    )

target_q = math.log(2) * math.log(3)
totals: dict[int, float] = {}
ratios: dict[int, float] = {}

for degree in range(2, 77):
    coordinate_exponent = math.comb(degree + 3, 4)
    relation_exponent = sum(
        level * (degree + 2 - 2 * level) ** 2
        for level in range((degree + 1) // 2 + 1)
    )
    base_log = (
        -coordinate_exponent * math.log(2)
        + relation_exponent * math.log(target_q)
    )
    carrier_log = sum(
        (degree - 2 * level + 1) ** 2 * math.log(abs(float(values[level])))
        for level in range(degree // 2 + 1)
    )
    totals[degree] = base_log + carrier_log
    ratios[degree] = carrier_log / (-base_log)

assert totals[20] < 0 < totals[24]
assert ratios[20] < 1 < ratios[24]

print("standalone carrier determinant changes sign in log scale between m=20 and m=24")
for degree in (20, 24, 40, 76):
    print(degree, round(totals[degree], 3), round(ratios[degree], 3))

