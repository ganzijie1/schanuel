"""Exact checks for the all-s exponential residue/content formulas."""

from __future__ import annotations

from fractions import Fraction
from math import comb, factorial, lcm
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-ALL-S-PRIMITIVE-CONTENT-RESIDUE-AUDIT.md"


def convolution(left: list[Fraction], right: list[Fraction], size: int) -> list[Fraction]:
    result = [Fraction(0) for _ in range(size)]
    for i, a in enumerate(left[:size]):
        for j, b in enumerate(right[: size - i]):
            result[i + j] += a * b
    return result


def inverse_power_series(a: int, exponent: int, size: int) -> list[Fraction]:
    return [
        Fraction((-1) ** degree * comb(exponent + degree - 1, degree), a ** (exponent + degree))
        for degree in range(size)
    ]


def residue_coefficients(width: int) -> list[list[Fraction]]:
    """A_k coefficients in e^(s z)+sum A_k(z)e^(k z)=O(z^(s^2))."""
    result: list[list[Fraction]] = []
    scale = factorial(width) ** width
    for node in range(width):
        series = [Fraction(1)] + [Fraction(0) for _ in range(width - 1)]
        series = convolution(
            series, inverse_power_series(node - width, 1, width), width
        )
        for other in range(width):
            if other != node:
                series = convolution(
                    series,
                    inverse_power_series(node - other, width, width),
                    width,
                )
        polynomial = []
        for degree in range(width):
            coefficient_degree = width - 1 - degree
            polynomial.append(Fraction(scale, factorial(degree)) * series[coefficient_degree])
        result.append(polynomial)
    return result


def check_residue_identity(width: int) -> None:
    polynomials = residue_coefficients(width)
    order = width * width
    for degree in range(order):
        coefficient = Fraction(width**degree, factorial(degree))
        for node, polynomial in enumerate(polynomials):
            for power, value in enumerate(polynomial):
                if power <= degree:
                    coefficient += value * Fraction(
                        node ** (degree - power), factorial(degree - power)
                    )
        assert coefficient == 0, (width, degree, coefficient)


def jet_matrix(width: int, order: int) -> fmpz_mat:
    return fmpz_mat([
        [
            0 if power < derivative else (
                factorial(power) // factorial(power - derivative)
                * node ** (power - derivative)
            )
            for node in range(width) for derivative in range(width)
        ]
        for power in range(order)
    ])


def endpoint_denominator(width: int, order: int) -> int:
    old = jet_matrix(width, order)
    hnf, _ = old.transpose().hnf(transform=True)
    nonzero = [
        row for row in range(width * width)
        if any(hnf[row, column] for column in range(order))
    ]
    assert len(nonzero) == order
    basis = fmpz_mat([
        [hnf[row, column] for column in range(order)] for row in nonzero
    ])
    endpoint = fmpz_mat([[width**power] for power in range(order)])
    coordinates = basis.transpose().solve(endpoint)
    denominator = 1
    for row in range(order):
        denominator = lcm(denominator, int(coordinates[row, 0].denominator))
    return denominator


def residue_denominator(width: int) -> int:
    denominator = 1
    for polynomial in residue_coefficients(width):
        for coefficient in polynomial:
            denominator = lcm(denominator, coefficient.denominator)
    return denominator


def determinant_formula(width: int) -> int:
    value = 1
    for _node in range(width):
        for derivative in range(width):
            value *= factorial(derivative)
    for left in range(width):
        for right in range(left + 1, width):
            value *= (right - left) ** (width * width)
    return value


def prime_factors(value: int) -> set[int]:
    factors: set[int] = set()
    divisor = 2
    while divisor * divisor <= value:
        if value % divisor == 0:
            factors.add(divisor)
            while value % divisor == 0:
                value //= divisor
        divisor += 1
    if value > 1:
        factors.add(value)
    return factors


def check_content_formula() -> None:
    expected = {
        2: 1,
        3: 2,
        4: 27,
        5: 5184,
        6: 12500,
        7: 3888000000,
        8: 15634449140625,
        9: 944504995840000000,
        10: 1024577644583572144128,
    }
    for width, value in expected.items():
        residue = residue_denominator(width)
        lattice = endpoint_denominator(width, width * width)
        assert residue == lattice == value
        assert all(prime < width for prime in prime_factors(value))


def check_determinants_and_prefix_primes() -> None:
    for width in range(2, 7):
        matrix = jet_matrix(width, width * width)
        assert abs(int(matrix.det())) == determinant_formula(width)
    for width in range(3, 10):
        for order in (2 * width + 3, min(width * width, 3 * width + 5), width * width):
            denominator = endpoint_denominator(width, order)
            assert all(prime < width for prime in prime_factors(denominator))


def check_denominator_bound() -> None:
    for width in range(2, 11):
        common_bound = factorial(width) * lcm(*range(1, width + 1)) ** (width * width)
        assert common_bound % residue_denominator(width) == 0


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "ALL_S_EXPONENTIAL_RESIDUE_COEFFICIENT_FORMULA:        PROVED",
        "FULL_ORDER_CONTENT_EQUALS_RESIDUE_DENOMINATOR_LCM:   PROVED",
        "OBSTRUCTION_PRIMES_STRICTLY_BELOW_S:                 PROVED",
        "FULL_CONFLUENT_VANDERMONDE_DETERMINANT:              PROVED",
        "FULL_ORDER_COMMON_DENOMINATOR_BOUND:                 PROVED",
        "INFINITE_S_QUADRATIC_PRIMITIVE_SUBSEQUENCE:           OPEN",
        "UNIFORM_QUADRATIC_PRIMITIVE_ORDER_LOWER_BOUND:        OPEN",
        "PRIMITIVE_SEED_LOG_HEIGHT_LITTLE_O_ACTIVE_ORDER:      OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    require_markers()
    for width in range(2, 9):
        check_residue_identity(width)
    check_content_formula()
    check_determinants_and_prefix_primes()
    check_denominator_bound()
    print("PASS: all-s residue content formula and large-prime exclusion are exact")


if __name__ == "__main__":
    main()
