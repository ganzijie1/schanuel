"""Verify the balanced Wronskian contents in the level-four theta tower."""

import importlib.util
from fractions import Fraction
from math import gcd


spec = importlib.util.spec_from_file_location(
    "transition", "check-level4-bernoulli-transition.py"
)
transition = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(transition)
tower = transition.tower


def multiply(a: list[int], b: list[int]) -> list[int]:
    result = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            result[i + j] += ai * bj
    return result


def derivative(a: list[int]) -> list[int]:
    return [(j + 1) * a[j + 1] for j in range(len(a) - 1)]


def subtract(a: list[int], b: list[int]) -> list[int]:
    size = max(len(a), len(b))
    return [
        (a[j] if j < len(a) else 0) - (b[j] if j < len(b) else 0)
        for j in range(size)
    ]


def content(a: list[int]) -> int:
    return gcd(*(abs(value) for value in a))


def odd_bernoulli_denominator(weight: int) -> int:
    denominator = tower.bernoulli_number(weight).denominator
    while denominator % 2 == 0:
        denominator //= 2
    return denominator


for weight in range(6, 80, 2):
    p, _, _ = transition.global_polynomial(weight)
    previous, _, _ = transition.global_polynomial(weight - 2)
    s = multiply([2, -1], previous)  # (2-lambda) G_(k-2)
    wronskian = subtract(
        multiply(p, derivative(s)),
        multiply(s, derivative(p)),
    )
    divisor = content(wronskian)
    assert divisor == odd_bernoulli_denominator(weight - 4)

    primitive = [coefficient // divisor for coefficient in wronskian]
    assert all((-1) ** j * coefficient >= 0 for j, coefficient in enumerate(primitive))
    target_value = sum(
        Fraction(coefficient) * Fraction(-1, 2) ** j
        for j, coefficient in enumerate(primitive)
    )
    assert target_value > 0

print(
    "balanced Wronskian contents, alternating signs, and positive target values "
    "verified through weight 78"
)
