"""Check the transverse correction contents in Note 379."""

from fractions import Fraction
from math import gcd
import importlib.util


spec = importlib.util.spec_from_file_location(
    "transition", "check-level4-bernoulli-transition.py"
)
transition = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(transition)


def odd_part(n: int) -> int:
    n = abs(n)
    while n and n % 2 == 0:
        n //= 2
    return n


def content(values: list[int]) -> int:
    result = 0
    for value in values:
        result = gcd(result, abs(value))
    return result


for weight in range(6, 80, 2):
    source, _, source_n = transition.global_polynomial(weight)
    target, _, target_n = transition.global_polynomial(weight + 2)
    difference = [
        target_n * value - source_n * target[j]
        for j, value in enumerate(transition.multiply_by_l(source))
    ]
    correction = transition.divide_by_cusp(difference)
    actual = content(correction)

    bernoulli = transition.tower.bernoulli_number(weight - 2)
    predicted = odd_part(bernoulli.denominator)
    assert actual == predicted, (weight, actual, predicted)

print("cusp correction contents equal odd Bernoulli denominators through weight 78")
