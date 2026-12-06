"""Audit Kummer-period divisibility in normalized Eisenstein Hankel minors."""

from math import gcd, log
import importlib.util

import sympy as sp


spec = importlib.util.spec_from_file_location(
    "transition", "check-level4-bernoulli-transition.py"
)
transition = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(transition)


def residue_collision_exponent(size: int, period: int) -> int:
    """Vandermonde exponent from colliding row indices modulo period."""
    multiplicities = [0] * period
    for index in range(size):
        multiplicities[index % period] += 1
    return sum(length * (length - 1) // 2 for length in multiplicities)


values = []
euler_restored_values = []
for index in range(19):
    weight = 6 + 6 * index
    coefficients, _, content = transition.global_polynomial(6 + 6 * index)
    value = sum(
        sp.Rational(coefficient) * sp.Rational(-1, 2) ** power
        for power, coefficient in enumerate(coefficients)
    )
    normalized_value = value / content
    values.append(normalized_value)
    euler_restored_values.append(normalized_value * (2**weight - 1))

primes = list(sp.primerange(3, 200))


def valuation(integer: int, prime: int) -> int:
    order = 0
    while integer % prime == 0:
        integer //= prime
        order += 1
    return order


def audit(sequence: list[sp.Rational], label: str) -> None:
    print(label)
    for size in range(2, 11):
        determinant = sp.polys.matrices.DomainMatrix.from_Matrix(
            sp.Matrix(size, size, lambda i, j: sequence[i + j])
        ).det()
        failures = []
        predicted_log_volume = 0.0
        realized_log_volume = 0.0
        for prime in primes:
            period = (prime - 1) // gcd(prime - 1, 6)
            # A Hankel block admits both row and column differences.
            predicted = 2 * residue_collision_exponent(size, period)
            if predicted == 0:
                continue
            numerator_order = valuation(abs(int(determinant.p)), prime)
            denominator_order = valuation(int(determinant.q), prime)
            net_order = numerator_order - denominator_order
            predicted_log_volume += predicted * log(prime)
            realized_log_volume += min(predicted, net_order) * log(prime)
            if net_order < predicted:
                failures.append((prime, period, predicted, net_order))
        print(
            f"size={size}: predicted_log={predicted_log_volume:.2f}; "
            f"realized_log={realized_log_volume:.2f}; deficits={failures}"
        )


audit(values, "Bernoulli normalized")
audit(euler_restored_values, "2-Euler factor restored")
