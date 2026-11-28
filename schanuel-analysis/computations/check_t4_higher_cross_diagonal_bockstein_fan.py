"""Exact audit of higher maximal-difference Bockstein fan coordinates."""

from __future__ import annotations

from fractions import Fraction
from math import factorial
from pathlib import Path

from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-HIGHER-CROSS-DIAGONAL-BOCKSTEIN-FAN-AUDIT.md"


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "HIGHER_FAN_COMMON_FACTOR_COORDINATE:                PROVED",
        "LOGARITHMIC_CAUCHY_REVERSION_MATRIX:                PROVED",
        "H1_MAXIMAL_FAN_INTEGRAL_CONTRACTION:                PROVED",
        "H2_MAXIMAL_FAN_2LOCAL_CONTRACTION:                  PROVED",
        "H3_MAXIMAL_FAN_2LOCAL_CONTRACTION:                  FALSE",
        "H3_LITERAL_ENDPOINT_ODDNESS:                        COMPUTATIONALLY_VERIFIED",
        "GENERAL_THREEFOLD_REDUNDANCY_ODDNESS_THEOREM:       OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def add(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    return [x + y for x, y in zip(a, b)]


def multiply(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    order = len(a)
    result = [Fraction(0)] * order
    for i, x in enumerate(a):
        for j, y in enumerate(b[: order - i]):
            result[i + j] += x * y
    return result


def power(a: list[Fraction], exponent: int) -> list[Fraction]:
    result = [Fraction(1)] + [Fraction(0)] * (len(a) - 1)
    for _ in range(exponent):
        result = multiply(result, a)
    return result


def reciprocal(a: list[Fraction]) -> list[Fraction]:
    assert a[0]
    result = [1 / a[0]] + [Fraction(0)] * (len(a) - 1)
    for n in range(1, len(a)):
        result[n] = -sum(a[k] * result[n - k] for k in range(1, n + 1)) / a[0]
    return result


def compose(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    result = [Fraction(0)] * len(a)
    for coefficient in reversed(a):
        result = multiply(result, b)
        result[0] += coefficient
    return result


def w_series(order: int) -> list[Fraction]:
    # v=log(1+y)/y and u=1-v, with the leading y removed from u.
    v = [Fraction((-1) ** n, n + 1) for n in range(order)]
    u_over_y = [Fraction((-1) ** n, n + 2) for n in range(order)]
    return multiply(v, reciprocal(u_over_y))


def check_reversion() -> list[Fraction]:
    order = 7
    w = w_series(order)
    assert w[:5] == [
        Fraction(2), Fraction(1, 3), Fraction(-1, 9),
        Fraction(8, 135), Fraction(-31, 810),
    ]
    t = w[:]
    t[0] -= 2
    y_of_t = [
        Fraction(0), Fraction(3), Fraction(3), Fraction(6, 5),
        Fraction(3, 10), Fraction(12, 175), Fraction(3, 700),
    ]
    identity = compose(t, y_of_t)
    assert identity == [Fraction(0), Fraction(1)] + [Fraction(0)] * (order - 2)
    return y_of_t


def v2_integer(number: int) -> int:
    number = abs(number)
    return 10**6 if number == 0 else (number & -number).bit_length() - 1


def v2_rational(number: Fraction) -> int:
    return v2_integer(number.numerator) - v2_integer(number.denominator)


def check_coordinate_matrix(y_of_t: list[Fraction]) -> None:
    order = len(y_of_t)
    t = [Fraction(0), Fraction(1)] + [Fraction(0)] * (order - 2)
    w = t[:]
    w[0] = 2
    for i in range(9):
        coordinates = multiply(y_of_t, power(w, i))
        assert all(v2_rational(coordinates[r]) >= 0 for r in range(1, 4))
        if i == 0:
            assert coordinates[1:5] == [
                Fraction(3), Fraction(3), Fraction(6, 5), Fraction(3, 10)
            ]
            assert v2_rational(coordinates[4]) == -1


def jet_matrix(q: int, width: int, order: int) -> fmpz_mat:
    return fmpz_mat([
        [
            0 if h < i else factorial(h) // factorial(h - i) * node ** (h - i)
            for node in range(width) for i in range(q)
        ]
        for h in range(order)
    ])


def index_v2(q: int, width: int, order: int) -> int:
    smith = jet_matrix(q, width, order).snf()
    return sum(v2_integer(int(smith[i, i])) for i in range(order))


def check_literal_h3_examples() -> None:
    for q in range(4, 8):
        for width in range(q, q + 3):
            order = width + q + 3
            assert index_v2(q, width, order) == index_v2(q, width + 1, order)


def main() -> None:
    require_markers()
    y_of_t = check_reversion()
    check_coordinate_matrix(y_of_t)
    check_literal_h3_examples()
    print("PASS: h<=2 fan contracts 2-locally; h=3 fan fails although literal jets stay odd")


if __name__ == "__main__":
    main()
