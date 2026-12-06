"""Exact finite checks for Note 1619.

This script checks only the elementary determinant ledger used in the note.
It does not verify the OpenAI preprint and does not prove an open
transcendence statement.
"""

from fractions import Fraction
from math import comb, gcd


def lcm(a: int, b: int) -> int:
    return a // gcd(a, b) * b


def check_log_denominators() -> None:
    for truncation in range(2, 18):
        common = 1
        for k in range(1, truncation):
            common = lcm(common, k)
        coefficients = [Fraction((-1) ** (k + 1), k) for k in range(1, truncation)]
        assert all((common * value).denominator == 1 for value in coefficients)


def check_collision_minimum() -> None:
    for number_of_rows in range(12):
        distinct_degrees = list(range(number_of_rows))
        assert sum(distinct_degrees) == comb(number_of_rows, 2)
        shifted = [d + 3 for d in distinct_degrees]
        assert sum(shifted) >= comb(number_of_rows, 2)


def check_transverse_gap_monotonicity() -> None:
    nu = Fraction(5, 2)
    theta = Fraction(1, 5)
    cutoff = Fraction(3, 5)
    eta = Fraction(1, 20)
    gap = nu * (cutoff * (1 - eta) - theta) - (1 - theta)
    assert gap > 0
    for average_b in (Fraction(0), theta / 2, theta):
        saving = nu * (cutoff * (1 - eta) - average_b) - (1 - average_b)
        assert saving >= gap


def check_parameter_limits() -> None:
    # A rational model with theta < A < B, B < 1/C, and B < C*theta < 1.
    # The ratios can be close to one, so inspect a genuinely asymptotic range.
    theta = Fraction(9, 10)
    A = Fraction(189, 200)
    B = Fraction(473, 500)
    C = Fraction(211, 200)
    assert theta < A < B < 1
    assert B < 1 / C
    assert B < C * theta < 1
    assert C * B < 1
    assert C * theta / B > 1
    assert B / A > 1
    assert (C * B) ** 2000 < (C * B) ** 1000
    assert (C * theta / B) ** 2000 > (C * theta / B) ** 1000
    assert (B / A) ** 2000 / 2001 > (B / A) ** 1000 / 1001


def check_field_ledger() -> None:
    rows = {
        "geometric_interpolation": "portable",
        "collision": "portable",
        "fixed_number_field": "missing",
        "denominator_height": "missing",
        "small_value_exponent": "missing",
    }
    assert [name for name, status in rows.items() if status == "missing"] == [
        "fixed_number_field",
        "denominator_height",
        "small_value_exponent",
    ]


def main() -> None:
    check_log_denominators()
    check_collision_minimum()
    check_transverse_gap_monotonicity()
    check_parameter_limits()
    check_field_ledger()
    print("Note 1619 finite ledger checks passed.")


if __name__ == "__main__":
    main()
