"""Check the exact entry denominators after restoring the 2-Euler factor."""

from math import gcd
import importlib.util
import os

import sympy as sp


spec = importlib.util.spec_from_file_location(
    "transition", "check-level4-bernoulli-transition.py"
)
transition = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(transition)


max_weight = int(os.environ.get("SCHANUEL_MAX_WEIGHT", "114"))
for weight in range(6, max_weight + 1, 6):
    coefficients, _, content = transition.global_polynomial(weight)
    target_value = sum(
        sp.Rational(coefficient) * sp.Rational(-1, 2) ** power
        for power, coefficient in enumerate(coefficients)
    )
    corrected = (2**weight - 1) * target_value / content
    bernoulli = sp.bernoulli(weight)
    bernoulli_numerator = abs(int(bernoulli.p))
    reduced_bernoulli_numerator = (
        bernoulli_numerator
        // gcd(bernoulli_numerator, weight // 6)
    )
    target_numerator = abs(int(target_value * 2 ** (weight // 2)))
    exact_denominator = (
        2 ** (weight // 2)
        * reduced_bernoulli_numerator
        // gcd(reduced_bernoulli_numerator, target_numerator)
    )
    assert corrected.q == exact_denominator
    # This extra coprimality is experimental, not used in the exact formula.
    assert gcd(reduced_bernoulli_numerator, target_numerator) == 1

print(
    "exact Euler-restored denominator formula and target coprimality "
    f"hold through weight {max_weight}"
)
