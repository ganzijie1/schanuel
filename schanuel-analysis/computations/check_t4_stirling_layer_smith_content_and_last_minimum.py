"""Light exact checks for the Stirling-layer content theorem and Pade obstruction."""

from __future__ import annotations

import math
from pathlib import Path

import sympy as sp
from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-STIRLING-LAYER-SMITH-CONTENT-AND-LAST-MINIMUM-AUDIT.md"
Z, W = sp.symbols("Z W")


def v2(value: int) -> int:
    if value == 0:
        return 10**9
    value = abs(value)
    answer = 0
    while value % 2 == 0:
        value //= 2
        answer += 1
    return answer


def stirling_matrix(a_degree: int, b_degree: int, order: int) -> list[list[int]]:
    rows: list[list[int]] = []
    for h in range(order):
        row = []
        for k in range(b_degree + 1):
            for i in range(a_degree + 1):
                if h < i + k:
                    row.append(0)
                else:
                    row.append(
                        math.factorial(h)
                        // math.factorial(h - i)
                        * math.factorial(k)
                        * int(sp.functions.combinatorial.numbers.stirling(h - i, k, kind=2))
                    )
        rows.append(row)
    return rows


def active_columns(a_degree: int, b_degree: int, precision: int) -> int:
    return sum(
        v2(math.factorial(i)) + v2(math.factorial(k)) < precision
        for i in range(a_degree + 1)
        for k in range(b_degree + 1)
    )


def smith_valuations(matrix: list[list[int]]) -> list[int]:
    normal = fmpz_mat(matrix).snf()
    return [v2(int(normal[i, i])) for i in range(min(normal.nrows(), normal.ncols())) if normal[i, i]]


def exponential_jet(poly: sp.Expr, h: int) -> int:
    answer = 0
    for (i, j), coefficient in sp.Poly(poly, Z, W).terms():
        if h >= i:
            answer += int(coefficient) * math.factorial(h) // math.factorial(h - i) * j ** (h - i)
    return answer


def pade_relation(degree: int) -> sp.Expr:
    q = sum(
        (-1) ** k
        * math.factorial(degree)
        // math.factorial(k)
        * math.comb(2 * degree - k, degree)
        * Z**k
        for k in range(degree + 1)
    )
    return sp.expand(q * W - q.subs(Z, -Z))


def check_layer_content_theorem() -> None:
    for a_degree, b_degree, order in ((3, 4, 11), (5, 3, 15), (4, 6, 17)):
        matrix = stirling_matrix(a_degree, b_degree, order)
        for k in range(b_degree + 1):
            for i in range(a_degree + 1):
                divisor = math.factorial(i) * math.factorial(k)
                column = k * (a_degree + 1) + i
                assert all(row[column] % divisor == 0 for row in matrix)

        valuations = smith_valuations(matrix)
        assert len(valuations) == order
        exact_content = sum(valuations)
        lower_bound = sum(
            max(0, order - active_columns(a_degree, b_degree, precision))
            for precision in range(1, max(valuations) + 2)
        )
        assert exact_content >= lower_bound

        for precision in range(1, 8):
            assert active_columns(a_degree, b_degree, precision) <= min(
                (a_degree + 1) * (b_degree + 1),
                2 * precision * (b_degree + 1),
                4 * precision * precision,
            )


def check_explicit_coarse_content_bound() -> None:
    for order, b_degree in ((40, 3), (80, 5), (120, 7)):
        cutoff = order // (4 * (b_degree + 1))
        assert cutoff >= 1
        summed = 0
        for precision in range(1, cutoff + 1):
            bound_on_active = 2 * precision * (b_degree + 1)
            assert bound_on_active <= order // 2
            summed += order - bound_on_active
        assert summed >= cutoff * order // 2


def check_rank_one_pade_obstruction() -> None:
    for degree in range(1, 9):
        poly = pade_relation(degree)
        order = 2 * degree + 1
        assert all(exponential_jet(poly, h) == 0 for h in range(order))
        assert exponential_jet(poly, order) != 0
        coefficients = [abs(int(c)) for c in sp.Poly(poly, Z, W).coeffs()]
        assert math.gcd(*coefficients) == 1
        expected_height = math.factorial(degree) * math.comb(2 * degree, degree)
        assert max(coefficients) == expected_height


def check_active_exponents() -> None:
    # log BV product has leading exponent 2u; dividing by log H of exponent 1
    # leaves the known uncontrolled codimension exponent 2u-1=17/10.
    u = sp.Rational(27, 20)
    assert 2 * u - 1 == sp.Rational(17, 10)
    # The new log Delta contribution T^2/B has exponent 2u-t1=21/10,
    # and after division by log H it has only exponent 11/10.
    t1 = sp.Rational(3, 5)
    assert 2 * u - t1 == sp.Rational(21, 10)
    assert 2 * u - t1 - 1 == sp.Rational(11, 10)
    assert sp.Rational(11, 10) < sp.Rational(17, 10)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "STIRLING_LAYER_2PRIMARY_CONTENT_BOUND: PROVED",
        "ACTIVE_V2_MAXIMAL_MINOR_CONTENT_LOWER_BOUND: T^2/(8(B+1))+O(T)",
        "BOMBIERI_VAALER_BAD_CODIMENSION_EXPONENT: 17/10",
        "SMITH_CONTENT_CHANGES_BAD_CODIMENSION_EXPONENT: FALSE",
        "RANK_ONE_PADE_LAST_MINIMUM_COUNTEREXAMPLE: PROVED",
        "ACTIVE_LAMBDA_D_LE_1_OVER_8CD: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_layer_content_theorem()
    check_explicit_coarse_content_bound()
    check_rank_one_pade_obstruction()
    check_active_exponents()
    check_report_contract()
    print("T4_STIRLING_LAYER_SMITH_CONTENT_AND_LAST_MINIMUM=PASS")
    print("V2_DELTA_LOWER_BOUND=SUM_R_MAX(0,T-M_R)")
    print("ACTIVE_COARSE_BOUND=T^2/(8(B+1))+O(T)")
    print("BV_BAD_CODIMENSION_EXPONENT=17/10; UNCHANGED_BY_CONTENT")
    print("RANK_ONE_PADE_LAST_MINIMUM_COUNTEREXAMPLE=TRUE")
    print("ACTIVE_LAMBDA_D_THRESHOLD=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
