"""Exact low-memory checks for p-typical derivative/difference coordinates."""

from __future__ import annotations

from fractions import Fraction
from math import factorial
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-P-TYPICAL-WITT-NEWTON-COORDINATE-AUDIT.md"


def valuation_fraction(value: Fraction, p: int) -> int:
    def valuation_integer(number: int) -> int:
        number = abs(number)
        result = 0
        while number and number % p == 0:
            number //= p
            result += 1
        return result

    return valuation_integer(value.numerator) - valuation_integer(value.denominator)


def compose(left: list[Fraction], right: list[Fraction], order: int) -> list[Fraction]:
    """Return left(right(x)) modulo x^(order+1); constant terms are zero."""
    result = [Fraction(0) for _ in range(order + 1)]
    power = [Fraction(0) for _ in range(order + 1)]
    power[0] = Fraction(1)
    for degree, coefficient in enumerate(left):
        if degree:
            next_power = [Fraction(0) for _ in range(order + 1)]
            for i, first in enumerate(power):
                for j, second in enumerate(right):
                    if i + j <= order:
                        next_power[i + j] += first * second
            power = next_power
        if degree <= order:
            for index, value in enumerate(power):
                result[index] += coefficient * value
    return result


def phi(q: int, order: int) -> list[Fraction]:
    return [Fraction(0)] + [Fraction(q ** (n - 1), factorial(n)) for n in range(1, order + 1)]


def psi(q: int, order: int) -> list[Fraction]:
    return [Fraction(0)] + [Fraction((-1) ** (n + 1) * q ** (n - 1), n) for n in range(1, order + 1)]


def main() -> None:
    assert REPORT.exists()
    cases = 0
    for p in (2, 3, 5, 7):
        for q in range(p, 5 * p + 1, p):
            for order in range(1, 13):
                forward = phi(q, order)
                inverse = psi(q, order)
                assert all(valuation_fraction(value, p) >= 0 for value in forward[1:])
                assert all(valuation_fraction(value, p) >= 0 for value in inverse[1:])
                identity = [Fraction(0), Fraction(1)] + [Fraction(0)] * (order - 1)
                assert compose(inverse, forward, order) == identity
                assert compose(forward, inverse, order) == identity
                cases += 1
    print("P_TYPICAL_WITT_NEWTON_CHECK: PASS")
    print("truncated_unitriangular_cases:", cases)
    print("ARCHIMEDEAN_SHORT_GLOBAL_GLUE=OPEN")


if __name__ == "__main__":
    main()
