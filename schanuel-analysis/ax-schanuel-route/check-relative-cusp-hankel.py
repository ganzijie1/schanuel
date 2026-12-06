"""Compare the target Hankel determinant with its first lambda-cusp minor."""

from math import ceil, gcd, log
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


def determinant(values: list[sp.Rational], size: int) -> sp.Rational:
    return sp.polys.matrices.DomainMatrix.from_Matrix(
        sp.Matrix(size, size, lambda i, j: values[i + j])
    ).det()


def rational_valuation(value: sp.Rational, prime: int) -> int:
    return valuation(abs(int(value.p)), prime) - valuation(int(value.q), prime)


def relative_determinants(size: int) -> tuple[int, sp.Rational, sp.Rational]:
    start_weight = 6 * ceil((2 * size + 1) / 6)
    target_values = []
    cusp_values = []
    for index in range(2 * size - 1):
        weight = start_weight + 6 * index
        coefficients, _, content = transition.global_polynomial(weight)
        target = sum(
            sp.Rational(coefficient) * sp.Rational(-1, 2) ** power
            for power, coefficient in enumerate(coefficients)
        )
        restored = 2**weight - 1
        target_values.append(target * restored / content)
        cusp_values.append(
            sp.Rational(restored * 2 ** (valuation(weight, 2) - 1), content)
        )

    return start_weight, determinant(target_values, size), determinant(
        cusp_values, size
    )


for n in range(2, 14):
    start, target, cusp = relative_determinants(n)
    ratio = target / cusp
    relative_finite_log = 0.0
    for prime in sp.primerange(3, 6 * n + 10):
        period = (prime - 1) // gcd(prime - 1, 6)
        if period < n:
            relative_finite_log += (
                rational_valuation(cusp, prime)
                - rational_valuation(target, prime)
            ) * log(prime)
    print(
        f"size={n:2d}; start_weight={start:2d}; "
        f"log_target={sp.N(sp.log(abs(target)), 10)}; "
        f"log_cusp={sp.N(sp.log(abs(cusp)), 10)}; "
        f"log_target_over_cusp={sp.N(sp.log(abs(ratio)), 10)}; "
        f"relative_finite_log={relative_finite_log:.6f}"
    )
