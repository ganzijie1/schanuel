"""Exact checks for the origin-content increment audit."""

from math import ceil, factorial
from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_t4_confluent_barycentric_christoffel_recurrence import (  # noqa: E402
    determinantal_divisor,
    origin_matrix,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-CONTENT-INCREMENT-SUBCRITICAL-AUDIT.md"


def valuation(number: int, prime: int) -> int:
    value = abs(int(number))
    result = 0
    while value and value % prime == 0:
        result += 1
        value //= prime
    return result


def characteristic_increment(A: int, B: int, T: int) -> int:
    return determinantal_divisor(A, B, T + 1) // determinantal_divisor(A, B, T)


def gamma_increment(A: int, B: int, T: int) -> int:
    numerator = characteristic_increment(A, B - 1, T)
    denominator = characteristic_increment(A, B, T)
    assert numerator % denominator == 0
    return numerator // denominator


def newton_polynomial(B: int, degree: int, x: sp.Symbol) -> sp.Expr:
    nodes = B + 1
    repeats, partial = divmod(degree, nodes)
    period = sp.prod(x - node for node in range(nodes))
    prefix = sp.prod(x - node for node in range(partial))
    return sp.expand(period**repeats * prefix)


def check_prefix_compatible_newton_basis() -> None:
    x = sp.symbols("x")
    for A, B, T in ((3, 2, 7), (4, 3, 11)):
        nodes = B + 1
        original = sp.Matrix(origin_matrix(A, B, T))
        derivative_first = [
            node * (A + 1) + derivative
            for derivative in range(A + 1)
            for node in range(nodes)
        ]
        reordered_original = original[:, derivative_first]
        coefficient_change = sp.zeros(T)
        transformed_rows = []
        for degree in range(T):
            polynomial = sp.Poly(newton_polynomial(B, degree, x), x)
            for power in range(degree + 1):
                coefficient_change[degree, power] = polynomial.nth(power)
            transformed_rows.append(
                [
                    sp.diff(polynomial.as_expr(), x, derivative).subs(x, node)
                    for derivative in range(A + 1)
                    for node in range(nodes)
                ]
            )
        transformed = sp.Matrix(transformed_rows)
        assert coefficient_change.det() == 1
        assert transformed == coefficient_change * reordered_original

        for degree in range(T):
            repeats, partial = divmod(degree, nodes)
            row_factor = factorial(repeats)
            assert all(int(entry) % row_factor == 0 for entry in transformed.row(degree))
            assert all(transformed[degree, column] == 0 for column in range(degree))
            diagonal = transformed[degree, degree]
            expected = row_factor
            expected *= sp.prod(partial - node for node in range(nodes) if node != partial) ** repeats
            expected *= sp.prod(partial - node for node in range(partial))
            assert diagonal == expected


def check_large_prime_formula_and_compact_scan() -> None:
    total = 0
    failures = []
    high_multiplicity = 0
    high_failures = 0
    for A in range(1, 10):
        for B in range(2, 7):
            upper = min(25, (A + 1) * B - 1)
            for T in range(1, upper + 1):
                gamma = gamma_increment(A, B, T)
                quotient = factorial(T // B) // factorial(T // (B + 1))

                # Equality of the complete prime-to-B parts is stronger
                # than checking a preselected finite list of large primes.
                gamma_large = sp.prod(
                    prime**exponent
                    for prime, exponent in sp.factorint(gamma).items()
                    if prime > B
                )
                quotient_large = sp.prod(
                    prime**exponent
                    for prime, exponent in sp.factorint(quotient).items()
                    if prime > B
                )
                assert gamma_large == quotient_large

                total += 1
                failed = quotient % gamma != 0
                if failed:
                    failures.append((A, B, T, gamma, quotient))
                if A + 1 >= 2 * ceil(T / B):
                    high_multiplicity += 1
                    high_failures += int(failed)

    assert total == 814
    assert len(failures) == 79
    assert failures[0] == (1, 4, 7, 9, 1)
    assert high_multiplicity == 495
    assert high_failures == 0


def check_selected_valuation_formula_directly() -> None:
    # Directly check v_p Delta_T and its increment, not only the gamma ratio.
    for A, B, T in ((3, 2, 6), (4, 3, 9), (6, 4, 13)):
        nodes = B + 1
        delta = determinantal_divisor(A, B, T)
        increment = characteristic_increment(A, B, T)
        for prime in list(sp.primerange(B + 1, 20)):
            expected_delta = sum(
                valuation(factorial(degree // nodes), prime)
                for degree in range(T)
            )
            expected_increment = valuation(factorial(T // nodes), prime)
            assert valuation(delta, prime) == expected_delta
            assert valuation(increment, prime) == expected_increment


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "LARGE_PRIME_CHARACTERISTIC_INCREMENT:              PROVED",
        "LARGE_PRIME_ORIGIN_CONTENT_SUBCRITICAL:             PROVED",
        "SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL:             OPEN",
        "HIGH_MULTIPLICITY_FACTORIAL_QUOTIENT_DIVISIBILITY:  FALSE",
        "ORIGIN_CONTENT_INCREMENT_SUBCRITICAL:               NOT_PROVED",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_prefix_compatible_newton_basis()
    check_selected_valuation_formula_directly()
    check_large_prime_formula_and_compact_scan()
    check_report_contract()
    print("T4_ORIGIN_CONTENT_INCREMENT_SUBCRITICAL=PASS")
    print("LARGE_PRIME_CHARACTERISTIC_INCREMENT=PROVED")
    print("LARGE_PRIME_ORIGIN_CONTENT_SUBCRITICAL=PROVED")
    print("SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL=OPEN")
    print("HIGH_MULTIPLICITY_FACTORIAL_QUOTIENT_DIVISIBILITY=FALSE")
    print("ORIGIN_CONTENT_INCREMENT_SUBCRITICAL=NOT_PROVED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
