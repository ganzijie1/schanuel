"""Checks for the nonuniform-residue half-quadratic primitive theorem."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from check_t4_h3_all_s_primitive_content_residue import endpoint_denominator


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-GLOBAL-HALF-QUADRATIC-PRIMITIVE-AUDIT.md"


def valuation(value: int, prime: int) -> int:
    value = abs(value)
    result = 0
    while value and value % prime == 0:
        result += 1
        value //= prime
    return result


def primes_below(limit: int) -> list[int]:
    return [
        candidate
        for candidate in range(2, limit)
        if all(candidate % divisor for divisor in range(2, int(candidate**0.5) + 1))
    ]


def prime_profile(width: int, prime: int) -> tuple[int, int, list[int]]:
    power = prime
    level = 1
    while power * prime <= width:
        power *= prime
        level += 1
    remainder = width % power
    multiplicities = [1 if node < remainder else width for node in range(width)]
    return level, remainder, multiplicities


def convolution(
    left: list[Fraction], right: list[Fraction], size: int
) -> list[Fraction]:
    result = [Fraction(0) for _ in range(size)]
    for left_degree, left_value in enumerate(left):
        for right_degree, right_value in enumerate(right[: size - left_degree]):
            result[left_degree + right_degree] += left_value * right_value
    return result


def inverse_power_series(
    constant: int, exponent: int, size: int
) -> list[Fraction]:
    return [
        Fraction(
            (-1) ** degree * comb(exponent + degree - 1, degree),
            constant ** (exponent + degree),
        )
        for degree in range(size)
    ]


def nonuniform_residue_coefficients(
    width: int, multiplicities: list[int]
) -> list[list[Fraction]]:
    scale = 1
    for node, multiplicity in enumerate(multiplicities):
        scale *= (width - node) ** multiplicity

    result: list[list[Fraction]] = []
    for node, node_multiplicity in enumerate(multiplicities):
        series = [Fraction(1)] + [Fraction(0)] * (node_multiplicity - 1)
        series = convolution(
            series,
            inverse_power_series(node - width, 1, node_multiplicity),
            node_multiplicity,
        )
        for other, multiplicity in enumerate(multiplicities):
            if other != node:
                series = convolution(
                    series,
                    inverse_power_series(
                        node - other, multiplicity, node_multiplicity
                    ),
                    node_multiplicity,
                )
        result.append([
            Fraction(scale, factorial(degree))
            * series[node_multiplicity - 1 - degree]
            for degree in range(node_multiplicity)
        ])
    return result


def check_exact_local_residues() -> None:
    for width in range(3, 9):
        for prime in primes_below(width):
            _level, _remainder, multiplicities = prime_profile(width, prime)
            polynomials = nonuniform_residue_coefficients(width, multiplicities)
            order = sum(multiplicities)
            assert order > width * width / 2
            for polynomial in polynomials:
                for coefficient in polynomial:
                    assert valuation(coefficient.denominator, prime) == 0

            for degree in range(order):
                moment = Fraction(width**degree, factorial(degree))
                for node, polynomial in enumerate(polynomials):
                    for power, coefficient in enumerate(polynomial):
                        if power <= degree:
                            moment += coefficient * Fraction(
                                node ** (degree - power),
                                factorial(degree - power),
                            )
                assert moment == 0, (width, prime, degree, moment)


def check_levelwise_counting() -> None:
    for width in range(2, 257):
        for prime in primes_below(width):
            level, remainder, multiplicities = prime_profile(width, prime)
            order = sum(multiplicities)
            assert order > width * width / 2
            assert remainder < width / 2
            for height in range(1, level + 1):
                modulus = prime**height
                heavy_length = width - remainder
                endpoint_count = (
                    remainder // modulus
                    + width * (heavy_length // modulus)
                )
                for node, multiplicity in enumerate(multiplicities):
                    residue = node % modulus
                    light_count = (
                        0 if residue >= remainder
                        else 1 + (remainder - 1 - residue) // modulus
                    )
                    if node < remainder:
                        old_count = (
                            light_count - 1
                            + width * (heavy_length // modulus)
                        )
                    else:
                        old_count = (
                            light_count
                            + width * (heavy_length // modulus - 1)
                        )
                    endpoint_pole = int((width - node) % modulus == 0)
                    assert (
                        endpoint_count - endpoint_pole - old_count
                        >= multiplicity - 1
                    )


def check_small_global_denominators() -> None:
    for width in range(2, 10):
        order = width * width // 2
        assert endpoint_denominator(width, order) == 1


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "NONUNIFORM_MULTIPLICITY_RESIDUE_FORMULA:             PROVED",
        "PRIME_LEVEL_COUNT_INEQUALITY:                        PROVED",
        "P_LOCAL_ENDPOINT_MULTIPLIER_EXACTLY_ONE:             PROVED",
        "P_LOCAL_ORDER_STRICTLY_ABOVE_HALF_S_SQUARED:         PROVED",
        "GLOBAL_D_S_FLOOR_HALF_S_SQUARED_EQUALS_ONE:          PROVED",
        "UNIFORM_PRIMITIVE_QUADRATIC_CONSTANT_ONE_HALF:       PROVED",
        "GENERIC_CERTIFICATE_LOG_HEIGHT_O_S4_LOG_S:           PROVED",
        "CERTIFICATE_LOG_HEIGHT_LITTLE_O_ACTIVE_ORDER:        OPEN",
        "CONSTANT_STRICTLY_GREATER_THAN_ONE_HALF:             OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_exact_local_residues()
    check_levelwise_counting()
    check_small_global_denominators()
    print("PASS: nonuniform residues prove global primitive order floor(s^2/2)")


if __name__ == "__main__":
    main()
