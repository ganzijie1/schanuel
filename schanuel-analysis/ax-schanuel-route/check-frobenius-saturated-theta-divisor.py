"""Check the genuine Frobenius Wronskian divisor from Note 422."""

import importlib.util
import math
import os


os.chdir(os.path.dirname(__file__))
spec = importlib.util.spec_from_file_location(
    "balanced", "check-balanced-eisenstein-wronskian.py"
)
balanced = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(balanced)
transition = balanced.transition


def valuation(value: int, prime: int) -> int:
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


for prime in (5, 7, 11, 13, 17):
    low_weight = 6
    high_weight = low_weight + prime * (prime - 1)

    first, _, _ = transition.global_polynomial(low_weight)
    for _ in range(prime * (prime - 1) // 2):
        first = balanced.multiply([2, -1], first)
    second, _, _ = transition.global_polynomial(high_weight)

    size = max(len(first), len(second))
    first += [0] * (size - len(first))
    second += [0] * (size - len(second))

    source_content = 0
    for i in range(size):
        for j in range(i + 1, size):
            minor = first[i] * second[j] - first[j] * second[i]
            source_content = math.gcd(source_content, abs(minor))

    wronskian = balanced.subtract(
        balanced.multiply(first, balanced.derivative(second)),
        balanced.multiply(second, balanced.derivative(first)),
    )
    target_content = balanced.content(wronskian)

    assert valuation(source_content, prime) == 0
    assert valuation(target_content, prime) >= 1

print("genuine source-saturated Frobenius divisors verified for p=5,7,11,13,17")

