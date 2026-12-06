"""Audit full Kummer bounds in Euler-restored primitive moving windows."""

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
    collision = sum(length * (length - 1) // 2 for length in counts)
    return 2 * collision


for size in range(3, 14):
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
    deficits = []
    for prime in sp.primerange(3, 6 * size + 10):
        predicted = full_kummer_exponent(size, prime)
        if predicted == 0:
            continue
        realized = (
            valuation(abs(int(determinant.p)), prime)
            - valuation(int(determinant.q), prime)
        )
        if realized < predicted:
            deficits.append((prime, predicted, realized))

    assert not deficits
    print(
        f"size={size:2d}; start_weight={start_weight:2d}; "
        "full Kummer-bound deficits=[]"
    )
