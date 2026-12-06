"""Compare balanced Wronskian and saturated source Pluecker contents."""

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


for weight in range(6, 80, 2):
    first, _, _ = transition.global_polynomial(weight)
    previous, _, _ = transition.global_polynomial(weight - 2)
    second = balanced.multiply([2, -1], previous)

    size = max(len(first), len(second))
    first += [0] * (size - len(first))
    second += [0] * (size - len(second))

    pluecker_content = 0
    for i in range(size):
        for j in range(i + 1, size):
            minor = first[i] * second[j] - first[j] * second[i]
            pluecker_content = math.gcd(pluecker_content, abs(minor))

    wronskian = balanced.subtract(
        balanced.multiply(first, balanced.derivative(second)),
        balanced.multiply(second, balanced.derivative(first)),
    )
    assert pluecker_content == balanced.content(wronskian)

print("balanced source Pluecker content equals Wronskian content through weight 78")

