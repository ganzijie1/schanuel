"""Verify the first observed failure of the pointwise normalized Kummer bound."""

from math import ceil, gcd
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
    while integer and integer % prime == 0:
        integer //= prime
        order += 1
    return order


def full_kummer_exponent(size: int, prime: int) -> int:
    period = (prime - 1) // gcd(prime - 1, 6)
    counts = [0] * period
    for index in range(size):
        counts[index % period] += 1
    return 2 * sum(length * (length - 1) // 2 for length in counts)


prime = 103
expected = {
    18: (2, -21),
    19: (4, -23),
    20: (6, -25),
}

for size, target in expected.items():
    start_weight = 6 * ceil((2 * size + 1) / 6)
    values = []
    for index in range(2 * size - 1):
        weight = start_weight + 6 * index
        coefficients, _, content = transition.global_polynomial(weight)
        value = sum(
            sp.Rational(coefficient) * sp.Rational(-1, 2) ** power
            for power, coefficient in enumerate(coefficients)
        )
        values.append(value * (2**weight - 1) / content)

    determinant = sp.polys.matrices.DomainMatrix.from_Matrix(
        sp.Matrix(size, size, lambda i, j: values[i + j])
    ).det()
    predicted = full_kummer_exponent(size, prime)
    realized = valuation(abs(int(determinant.p)), prime) - valuation(
        int(determinant.q), prime
    )
    assert (predicted, realized) == target
    print(
        f"size={size}; start_weight={start_weight}; p={prime}; "
        f"predicted={predicted}; realized={realized}"
    )
