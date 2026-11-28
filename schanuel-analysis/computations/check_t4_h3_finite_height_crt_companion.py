"""Exact CRT/Bezout construction of global endpoint-one certificates."""

from __future__ import annotations

from math import gcd, lcm
from pathlib import Path

from check_t4_h3_global_half_quadratic_primitive import (
    nonuniform_residue_coefficients,
    prime_profile,
    primes_below,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-FINITE-HEIGHT-CRT-COMPANION-AUDIT.md"


def extended_gcd(left: int, right: int) -> tuple[int, int, int]:
    if right == 0:
        return left, 1, 0
    common, x_next, y_next = extended_gcd(right, left % right)
    return common, y_next, x_next - (left // right) * y_next


def bezout_coefficients(values: list[int]) -> list[int]:
    coefficients = [1]
    common = values[0]
    for value in values[1:]:
        new_common, left, right = extended_gcd(common, value)
        coefficients = [left * coefficient for coefficient in coefficients]
        coefficients.append(right)
        common = new_common
    assert common == 1

    modulus = values[0]
    if modulus == 1:
        return [1] + [0] * (len(values) - 1)
    reduced = [0]
    reduced.extend(coefficient % modulus for coefficient in coefficients[1:])
    reduced[0] = (
        1 - sum(coefficient * value for coefficient, value in zip(reduced, values))
    ) // modulus
    assert sum(coefficient * value for coefficient, value in zip(reduced, values)) == 1
    assert max(abs(coefficient) for coefficient in reduced) <= len(values) * max(values)
    return reduced


def local_cleared_certificate(
    width: int, prime: int
) -> tuple[int, int, list[int]]:
    _level, _remainder, multiplicities = prime_profile(width, prime)
    polynomials = nonuniform_residue_coefficients(width, multiplicities)
    denominator = 1
    for polynomial in polynomials:
        for coefficient in polynomial:
            denominator = lcm(denominator, coefficient.denominator)

    flattened = [0] * (width * width)
    for node, polynomial in enumerate(polynomials):
        for degree, coefficient in enumerate(polynomial):
            value = coefficient * denominator
            assert value.denominator == 1
            flattened[node * width + degree] = value.numerator
    return sum(multiplicities), denominator, flattened


def jet_moment(width: int, degree: int, coefficients: list[int]) -> int:
    result = 0
    falling = 1
    for derivative in range(width):
        if derivative > degree:
            break
        if derivative:
            falling *= degree - derivative + 1
        for node in range(width):
            result += (
                coefficients[node * width + derivative]
                * falling
                * node ** (degree - derivative)
            )
    return result


def check_global_certificates() -> None:
    for width in range(3, 9):
        local_data = [
            local_cleared_certificate(width, prime)
            for prime in primes_below(width)
        ]
        orders = [item[0] for item in local_data]
        denominators = [item[1] for item in local_data]
        local_vectors = [item[2] for item in local_data]
        common_lcm = lcm(*range(1, width + 1))

        for prime, order, denominator in zip(
            primes_below(width), orders, denominators
        ):
            assert denominator % prime != 0
            assert pow(common_lcm, order, denominator) == 0 if denominator > 1 else True
        assert gcd(*denominators) == 1

        bezout = bezout_coefficients(denominators)
        global_vector = [
            sum(
                coefficient * local_vector[index]
                for coefficient, local_vector in zip(bezout, local_vectors)
            )
            for index in range(width * width)
        ]
        common_order = width * width // 2
        assert all(order > common_order for order in orders)
        for degree in range(common_order):
            assert jet_moment(width, degree, global_vector) == -width**degree


def check_arbitrary_prime_level_bound() -> None:
    for width in range(3, 129):
        all_primes = primes_below(width)
        for profile_prime in all_primes:
            _level, remainder, multiplicities = prime_profile(
                width, profile_prime
            )
            for denominator_prime in all_primes:
                modulus = denominator_prime
                while modulus <= width:
                    def interval_count(length: int, residue: int) -> int:
                        return (
                            0 if residue >= length
                            else 1 + (length - 1 - residue) // modulus
                        )

                    endpoint_residue = width % modulus
                    endpoint_light = interval_count(remainder, endpoint_residue)
                    endpoint_total = interval_count(width, endpoint_residue)
                    endpoint_count = (
                        endpoint_light
                        + width * (endpoint_total - endpoint_light)
                    )
                    for node, multiplicity in enumerate(multiplicities):
                        node_residue = node % modulus
                        node_light = interval_count(remainder, node_residue)
                        node_total = interval_count(width, node_residue)
                        old_count = (
                            node_light
                            + width * (node_total - node_light)
                            - multiplicity
                        )
                        endpoint_pole = int((width - node) % modulus == 0)
                        assert (
                            endpoint_count - endpoint_pole - old_count
                            >= -(width + 1)
                        )
                    modulus *= denominator_prime


def check_width_two() -> None:
    # e^(2z)-e^z-z e^z=O(z^2).
    coefficients = [0, 0, -1, -1]
    for degree in range(2):
        assert jet_moment(2, degree, coefficients) == -(2**degree)


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "LOCAL_RESIDUE_COMMON_DENOMINATOR_DIVIDES_LCM_POWER: PROVED",
        "INTERVAL_LEVEL_DENOMINATOR_LOG_O_S2:                PROVED",
        "LOCAL_CLEARED_ENDPOINT_MULTIPLIER_D_P:              PROVED",
        "GCD_OF_LOCAL_ENDPOINT_MULTIPLIERS_IS_ONE:           PROVED",
        "BOUNDED_BEZOUT_GLOBAL_ENDPOINT_MULTIPLIER_ONE:       PROVED",
        "EXPLICIT_GLOBAL_INTEGER_ORDINARY_JET_CERTIFICATE:   PROVED",
        "GLOBAL_CERTIFICATE_LOG_HEIGHT_O_S2:                 PROVED",
        "GLOBAL_CERTIFICATE_LOG_HEIGHT_O_S4_LOG_S:           SUPERSEDED",
        "GLOBAL_CERTIFICATE_LOG_HEIGHT_LITTLE_O_S2:          OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_width_two()
    check_global_certificates()
    check_arbitrary_prime_level_bound()
    print("PASS: CRT/Bezout gives global integer endpoint-one certificates")


if __name__ == "__main__":
    main()
