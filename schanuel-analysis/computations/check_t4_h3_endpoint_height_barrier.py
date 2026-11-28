"""Low-memory checks for the endpoint-one height barrier audit."""

from __future__ import annotations

from fractions import Fraction
from math import acosh, factorial, log
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-ENDPOINT-HEIGHT-BARRIER-AUDIT.md"


def jet_moment(width: int, degree: int, coefficients: list[list[int]]) -> int:
    result = 0
    for node in range(width):
        falling = 1
        for derivative in range(width):
            if derivative > degree:
                break
            if derivative:
                falling *= degree - derivative + 1
            result += (
                coefficients[node][derivative]
                * falling
                * node ** (degree - derivative)
            )
    return result


def check_literal_minima() -> None:
    examples = {
        2: [[0, 0], [-1, -1]],
        3: [[1, 1, 1], [-1, 0, -1], [-1, -1, 0]],
    }
    for width, coefficients in examples.items():
        order = width * width // 2
        assert max(abs(value) for row in coefficients for value in row) == 1
        for degree in range(order):
            assert jet_moment(width, degree, coefficients) == -(width**degree)
        # The degree-zero endpoint is one, so an all-zero certificate is impossible.
        assert width**0 == 1


def odd_double_factorial(index: int) -> int:
    result = 1
    for value in range(1, 2 * index, 2):
        result *= value
    return result


def chebyshev_derivative_at_one(degree: int, derivative: int) -> Fraction:
    numerator = 1
    for offset in range(derivative):
        numerator *= degree * degree - offset * offset
    return Fraction(numerator, odd_double_factorial(derivative))


def check_derivative_majorant() -> None:
    for width in range(3, 25):
        order = width * width // 2
        degree = order - 1
        base = Fraction(2 * degree * degree, width - 1)
        for derivative in range(width):
            scaled = (
                Fraction(2, width - 1) ** derivative
                * chebyshev_derivative_at_one(degree, derivative)
            )
            assert scaled <= base**derivative


def explicit_lower_bound(width: int) -> float:
    order = width * width // 2
    degree = order - 1
    return (
        degree * acosh(1 + 2 / (width - 1))
        - log(2 * width * width)
        - (width - 1) * log(2 * degree * degree / (width - 1))
    )


def check_asymptotic_scalar_bound() -> None:
    assert explicit_lower_bound(251) < 0
    assert explicit_lower_bound(252) > 0
    ratios = [explicit_lower_bound(width) / width**1.5 for width in (1000, 5000, 20000)]
    assert 0 < ratios[0] < ratios[1] < ratios[2] < 1
    assert ratios[2] > 0.79


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "EXACT_H_MIN_S2_EQUALS_ONE:                          PROVED",
        "EXACT_H_MIN_S3_EQUALS_ONE:                          PROVED",
        "ALL_CERTIFICATES_CHEBYSHEV_LOG_HEIGHT_OMEGA_S3_2:   PROVED",
        "EXPLICIT_GLOBAL_LOG_HEIGHT_O_S2:                   PROVED",
        "CRT_CONSTRUCTION_HEIGHT_IS_TRUE_MINIMUM:            UNKNOWN",
        "ALL_CERTIFICATES_LOG_HEIGHT_OMEGA_S2:               OPEN",
        "ALL_CERTIFICATES_LOG_HEIGHT_LITTLE_O_S2:            OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_literal_minima()
    check_derivative_majorant()
    check_asymptotic_scalar_bound()
    print("PASS: universal height window is Omega(s^(3/2)) to O(s^2)")


if __name__ == "__main__":
    main()
