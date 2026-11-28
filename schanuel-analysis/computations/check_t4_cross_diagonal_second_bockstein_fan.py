"""Independent checks for the two-diagonal second-Bockstein fan."""

from __future__ import annotations

from fractions import Fraction
from math import factorial
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-CROSS-DIAGONAL-SECOND-BOCKSTEIN-FAN-AUDIT.md"


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "TWO_DIAGONAL_SECOND_BOCKSTEIN_FAN:                PROVED",
        "FIRST_ADDITIVE_OVERRUN_ENDPOINT_EQUALITY:          PROVED",
        "PROTOTYPE_6_6_12_LITERAL_JET_EQUALITY:             PROVED",
        "FACTOR_THREE_SOURCE:                               LOGARITHMIC_QUADRATIC_CARRY",
        "GENERAL_THREEFOLD_REDUNDANCY_ODDNESS_THEOREM:      OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def add(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    return [a + b for a, b in zip(left, right)]


def scale(poly: list[Fraction], scalar: int | Fraction) -> list[Fraction]:
    return [scalar * coefficient for coefficient in poly]


def multiply(left: list[Fraction], right: list[Fraction]) -> list[Fraction]:
    order = len(left)
    result = [Fraction(0) for _ in range(order)]
    for i, a in enumerate(left):
        for j, b in enumerate(right[: order - i]):
            result[i + j] += a * b
    return result


def power(poly: list[Fraction], exponent: int) -> list[Fraction]:
    result = [Fraction(1)] + [Fraction(0)] * (len(poly) - 1)
    base = poly
    while exponent:
        if exponent & 1:
            result = multiply(result, base)
        base = multiply(base, base)
        exponent //= 2
    return result


def series_data(order: int) -> tuple[list[Fraction], list[Fraction]]:
    # y=e^z-1 and v=z/y, computed by reciprocal-series recursion.
    y = [Fraction(0)] + [Fraction(1, factorial(n)) for n in range(1, order)]
    y_over_z = [Fraction(1, factorial(n + 1)) for n in range(order)]
    v = [Fraction(1)] + [Fraction(0)] * (order - 1)
    for n in range(1, order):
        v[n] = -sum(y_over_z[k] * v[n - k] for k in range(1, n + 1))
    return y, v


def check_general_fan_identity() -> None:
    for q in range(2, 10):
        for width in range(q, q + 3):
            order = width + q
            y, v = series_data(order)
            one = [Fraction(1)] + [Fraction(0)] * (order - 1)
            v_minus_one = add(v, scale(one, -1))
            r0 = multiply(power(y, width - 1), power(v_minus_one, q - 1))
            r1 = multiply(multiply(power(y, width), v), power(v_minus_one, q - 2))
            fan = add(r1, scale(r0, 2))
            expected = [Fraction(0)] * order
            expected[-1] = Fraction((-1) ** (q - 2), 3 * 2 ** (q - 1))
            assert fan == expected

            # The v-power supports translate to literal old columns.
            assert width - 1 - (q - 1) >= 0
            assert width - (q - 1) >= 0


def check_endpoint_contraction() -> None:
    for q in range(2, 9):
        width = q + 1
        order = width + q
        y, v = series_data(order)
        one = [Fraction(1)] + [Fraction(0)] * (order - 1)
        one_minus_v = add(one, scale(v, -1))
        v_minus_one = scale(one_minus_v, -1)
        r0 = multiply(power(y, width - 1), power(v_minus_one, q - 1))
        r1 = multiply(multiply(power(y, width), v), power(v_minus_one, q - 2))
        fan = add(r1, scale(r0, 2))
        for i in range(q):
            length = q - 1 - i
            geometric = [Fraction(0)] * order
            for exponent in range(length):
                geometric = add(geometric, power(one_minus_v, exponent))
            base = multiply(power(y, width + i), power(v, i))
            old_part = multiply(multiply(power(y, width + i), power(v, i + 1)), geometric)
            tail = multiply(base, power(one_minus_v, length))
            endpoint = base
            multiplier = (-1) ** (q - 2) * 3 * 2**i
            assert add(add(endpoint, scale(old_part, -1)), scale(tail, -1)) == [Fraction(0)] * order
            assert add(tail, scale(fan, -multiplier)) == [Fraction(0)] * order


def jet_matrix(q: int, width: int, order: int) -> fmpz_mat:
    return fmpz_mat(
        [
            [
                0 if h < i else factorial(h) // factorial(h - i) * node ** (h - i)
                for node in range(width)
                for i in range(q)
            ]
            for h in range(order)
        ]
    )


def smith_diagonal(q: int, width: int, order: int) -> list[int]:
    smith = jet_matrix(q, width, order).snf()
    return [abs(int(smith[i, i])) for i in range(order)]


def check_literal_prototype() -> None:
    expected = [1, 1, 1, 1, 2, 2, 2, 2, 8, 24, 24, 24]
    assert smith_diagonal(6, 6, 12) == expected
    assert smith_diagonal(6, 7, 12) == expected


def main() -> None:
    require_markers()
    check_general_fan_identity()
    check_endpoint_contraction()
    check_literal_prototype()
    print("PASS: exact two-diagonal fan contracts the first additive overrun")


if __name__ == "__main__":
    main()
