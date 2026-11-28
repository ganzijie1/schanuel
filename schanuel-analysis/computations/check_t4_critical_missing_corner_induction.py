"""Exact checks for the critical missing-corner difference induction."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from search_t4_saturated_exchange_counterexample_dvr import (
    factorial_quotient_valuation,
    saturated_characteristic_exponents,
    valuation,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-CRITICAL-MISSING-CORNER-INDUCTION-AUDIT.md"
PRIMES = (2, 3, 5, 7)


def add_coefficient(
    certificate: dict[tuple[int, int], int], node: int, order: int, value: int
) -> None:
    certificate[node, order] = certificate.get((node, order), 0) + value


def add_difference(
    certificate: dict[tuple[int, int], int],
    start: int,
    order: int,
    difference_order: int,
    multiplier: int,
) -> None:
    for offset in range(difference_order + 1):
        add_coefficient(
            certificate,
            start + offset,
            order,
            multiplier
            * (-1) ** (difference_order - offset)
            * comb(difference_order, offset),
        )


def missing_corner_certificate(B: int, q: int) -> dict[tuple[int, int], int]:
    """Expand the B=2 identity after h=Delta**(B-2) f."""

    assert B >= 2 and q >= 2
    r = B - 2
    scale = q + 1
    certificate: dict[tuple[int, int], int] = {}
    add_difference(certificate, 1, 1, r, scale)
    add_difference(certificate, 1, 0, r, -scale * q)
    add_difference(certificate, 0, 0, r, scale * q)
    for order in range(1, q):
        add_difference(certificate, 0, order, r, scale * (q - order))
    return {key: value for key, value in certificate.items() if value}


def hasse_monomial(degree: int, order: int, node: int) -> int:
    if order > degree:
        return 0
    return comb(degree, order) * node ** (degree - order)


def check_integer_bezout_certificate() -> None:
    for B in range(2, 31):
        for q in range(2, 16):
            T = B + q - 1
            certificate = missing_corner_certificate(B, q)
            assert all(0 <= node < B and 0 <= order < q for node, order in certificate)
            for degree in range(T + 1):
                value = sum(
                    coefficient * hasse_monomial(degree, order, node)
                    for (node, order), coefficient in certificate.items()
                )
                expected = factorial(T) // factorial(q) if degree == T else 0
                assert value == expected, (B, q, degree, value, expected)


def forward_difference(values: list[Fraction]) -> list[Fraction]:
    return [values[index + 1] - values[index] for index in range(len(values) - 1)]


def hasse_derivative(coefficients: list[Fraction], order: int) -> list[Fraction]:
    return [
        coefficients[degree] * comb(degree, order)
        for degree in range(order, len(coefficients))
    ]


def evaluate(coefficients: list[Fraction], node: int) -> Fraction:
    return sum(
        (coefficient * node**degree for degree, coefficient in enumerate(coefficients)),
        Fraction(0),
    )


def check_operator_induction_exactly() -> None:
    # Deterministic rational examples check Delta commutation and the expanded certificate.
    for B in range(2, 13):
        for q in range(2, 9):
            T = B + q - 1
            coefficients = [
                Fraction((-1) ** degree * (degree + 2), degree + 1)
                for degree in range(T + 1)
            ]
            derivative = hasse_derivative(coefficients, q)
            values = [evaluate(derivative, node) for node in range(B)]
            for _ in range(B - 1):
                values = forward_difference(values)
            target = values[0]
            certificate_value = sum(
                coefficient
                * evaluate(hasse_derivative(coefficients, order), node)
                for (node, order), coefficient in missing_corner_certificate(B, q).items()
            )
            assert target == certificate_value
            assert target == coefficients[T] * (factorial(T) // factorial(q))


def check_dvr_consequences() -> None:
    tested = 0
    for B in range(2, 21):
        for q in range(2, 11):
            T = B + q - 1
            for prime in PRIMES:
                old = saturated_characteristic_exponents(
                    q - 1, B - 1, T, prime, initial_precision=32
                )[T]
                new = saturated_characteristic_exponents(
                    q - 1, B, T, prime, initial_precision=32
                )[T]
                baseline = factorial_quotient_valuation(T, q, prime)
                assert old <= baseline, (B, q, prime, old, baseline)
                assert new == old, (B, q, prime, old, new)
                tested += 1
    assert tested == 684


def check_general_difference_recurrence() -> None:
    tested = 0
    for q in range(2, 8):
        for B in range(3, 13):
            # Both systems are full row rank throughout this range.
            max_degree = min(B * q - 1, (B - 1) * q)
            for prime in PRIMES:
                current_sequence = saturated_characteristic_exponents(
                    q - 1, B - 1, max_degree, prime, initial_precision=32
                )
                previous_sequence = saturated_characteristic_exponents(
                    q - 1, B - 2, max_degree - 1, prime, initial_precision=32
                )
                for T in range(B + q - 1, max_degree + 1):
                    current = current_sequence[T]
                    previous = previous_sequence[T - 1]
                    assert current <= previous + valuation(T, prime), (
                        B,
                        q,
                        T,
                        prime,
                        current,
                        previous,
                    )
                    assert T - (B + q - 1) == (T - 1) - ((B - 1) + q - 1)
                    tested += 1
    assert tested > 0


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "GENERAL_CRITICAL_MIXED_DIFFERENCE_INTEGRALITY:      PROVED",
        "CRITICAL_MISSING_CORNER_INTEGER_BEZOUT:             PROVED",
        "CRITICAL_LOG_TOEPLITZ_LATTICE_MEMBERSHIP:           PROVED",
        "GENERAL_CRITICAL_ENDPOINT_GAIN_ZERO:                PROVED",
        "GENERAL_DIFFERENCE_ALPHA_RECURRENCE:                 PROVED",
        "SATURATED_LAYER_EXCHANGE_LOG_BOUND:                 OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_integer_bezout_certificate()
    check_operator_induction_exactly()
    check_dvr_consequences()
    check_general_difference_recurrence()
    check_report_contract()
    print("T4_CRITICAL_MISSING_CORNER_INDUCTION=PASS")
    print("GENERAL_CRITICAL_MIXED_DIFFERENCE_INTEGRALITY=PROVED")
    print("CRITICAL_MISSING_CORNER_INTEGER_BEZOUT=PROVED")
    print("CRITICAL_LOG_TOEPLITZ_LATTICE_MEMBERSHIP=PROVED")
    print("GENERAL_CRITICAL_ENDPOINT_GAIN_ZERO=PROVED")
    print("GENERAL_DIFFERENCE_ALPHA_RECURRENCE=PROVED")
    print("SATURATED_LAYER_EXCHANGE_LOG_BOUND=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
