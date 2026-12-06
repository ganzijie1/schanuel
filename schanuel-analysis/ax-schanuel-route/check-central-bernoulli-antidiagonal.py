"""Check the unique central Bernoulli-prime obstruction in Hankel blocks."""

from math import gcd
import importlib.util

import sympy as sp


spec = importlib.util.spec_from_file_location(
    "transition", "check-level4-bernoulli-transition.py"
)
transition = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(transition)


def valuation(integer: int, prime: int) -> int:
    order = 0
    while integer % prime == 0:
        integer //= prime
        order += 1
    return order


values = []
odd_denominators = []
for index in range(19):
    weight = 6 * (index + 1)
    coefficients, _, content = transition.global_polynomial(weight)
    target = sum(
        sp.Rational(coefficient) * sp.Rational(-1, 2) ** power
        for power, coefficient in enumerate(coefficients)
    )
    values.append((2**weight - 1) * target / content)
    numerator = abs(int(sp.bernoulli(weight).p))
    odd_denominators.append(numerator // gcd(numerator, index + 1))

for size in range(2, 11):
    determinant = sp.polys.matrices.DomainMatrix.from_Matrix(
        sp.Matrix(size, size, lambda i, j: values[i + j])
    ).det()
    central_factors = sp.factorint(odd_denominators[size - 1])
    for prime, order in central_factors.items():
        occurrences = [
            index for index in range(2 * size - 1)
            if odd_denominators[index] % prime == 0
        ]
        assert occurrences == [size - 1]
        assert valuation(int(determinant.q), prime) == size * order
    print(f"size={size}: central factors={central_factors}")

print("all central Bernoulli primes are unique and occur n-fold through size ten")
