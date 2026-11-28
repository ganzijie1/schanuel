"""Exact checks for the selected-prime derivative-conormal height ledger."""

from fractions import Fraction
from functools import reduce
from math import factorial, gcd, log
from pathlib import Path

import sympy as sp

from check_t4_stable_return_smith_spectrum import (
    evaluate_fraction_polynomial,
    log_powers,
    truncated_log_covector,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SELECTED-PRIME-DERIVATIVE-CONORMAL-PRODUCT-FORMULA-AUDIT.md"


def primitive(values: list[int]) -> list[int]:
    content = reduce(gcd, (abs(value) for value in values))
    return [value // content for value in values]


def factorial_cleared_row(A: int, T: int, p: int) -> list[int]:
    scale = factorial(T - 1)
    values = []
    for power in log_powers(A, T):
        value = scale * evaluate_fraction_polynomial(power, p)
        assert value.denominator == 1
        values.append(int(value))
    return values


def check_exact_stirling_coefficients() -> None:
    for T in range(3, 11):
        powers = log_powers(T - 1, T)
        for i in range(1, T):
            for r in range(i, T):
                unsigned = sp.functions.combinatorial.numbers.stirling(r, i, kind=1)
                signed = (-1) ** (r - i) * int(unsigned)
                predicted = Fraction(factorial(i) * signed, factorial(r))
                assert powers[i][r] == predicted
                assert (factorial(T - 1) * predicted).denominator == 1


def centered(value: int, modulus: int) -> int:
    residue = value % modulus
    if residue > modulus // 2:
        residue -= modulus
    return residue


def check_factorial_clearing_and_primitivization() -> None:
    for A, T, p in ((3, 8, 11), (4, 10, 13), (5, 12, 17)):
        factorial_row = factorial_cleared_row(A, T, p)
        old_row, _old_modulus, _loss = truncated_log_covector(A, T, p + 1)
        assert primitive(factorial_row) == old_row


def check_primitive_height_and_balancing() -> None:
    for A, T, p, h in ((3, 8, 17, 2), (4, 10, 23, 3), (5, 12, 29, 4)):
        row = primitive(factorial_cleared_row(A, T, p))
        ell = evaluate_fraction_polynomial(log_powers(1, T)[1], p)
        assert Fraction(row[1], row[0]) == ell
        assert abs(ell) >= Fraction(p ** (T - 1), 2 * (T - 1))
        assert max(map(abs, row)) >= abs(ell)

        modulus = p ** (T - h)
        inverse = pow(row[0], -1, modulus)
        balanced = [centered(inverse * value, modulus) for value in row]
        assert balanced[0] == 1
        assert max(map(abs, balanced)) <= modulus // 2
        assert all(
            (balanced[i] * row[0] - row[i]) % modulus == 0
            for i in range(A + 1)
        )
        for i in range(A - 1):
            assert (
                balanced[i] * balanced[i + 2] - balanced[i + 1] ** 2
            ) % modulus == 0


def check_active_ledger() -> None:
    # Normalize the leading T*log(N) constants for p=N^(3+o(1)).
    level_constant = Fraction(3, 1)
    log_t_constant = Fraction(27, 20)
    raw_constant = level_constant + log_t_constant
    assert raw_constant == Fraction(87, 20)
    assert level_constant < raw_constant

    # The real Roy gain has size T, smaller by log N than T*log p.
    # Exact geometric ownership would multiply the half-scale Pade lower
    # bound by A, whose power exponent is t0+u>u.
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    assert t0 < u
    assert t1 < u
    assert t0 + u == Fraction(51, 20)
    assert t0 + u > u

    # Naive confluent factorial charge K*A^2 log A has power kappa+2*t0.
    kappa = t1
    assert kappa + 2 * t0 == 3
    assert kappa + 2 * t0 > u


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "FACTORIAL_CLEARING_REPLACES_LCM_POWER:              PROVED",
        "RAW_CONORMAL_PRODUCT_FORMULA_SURPLUS:               FALSE",
        "PRIMITIVE_CONORMAL_HAS_SUBFINITE_LOG_HEIGHT:        FALSE",
        "ARBITRARY_BALANCING_PRESERVES_ROY_SMALLNESS:         FALSE",
        "EXACT_RATIONAL_MOMENT_BRIDGE:                        BLOCKED_BY_PADE",
        "PrimeDerivativeConormalAnalyticBridge(N)",
        "log |I_N| < (T-h_N)log p_N",
        "PRODUCT_FORMULA_CLOSURE:                             OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_exact_stirling_coefficients()
    check_factorial_clearing_and_primitivization()
    check_primitive_height_and_balancing()
    check_active_ledger()
    check_report_contract()
    print("SELECTED_PRIME_DERIVATIVE_CONORMAL_PRODUCT_FORMULA=PASS")
    print("EXACT_COMMON_FACTORIAL_CLEARING_T_MINUS_ONE_FACTORIAL=PASS")
    print("FACTORIAL_CLEARING_COST=T_LOG_T_NOT_A_T")
    print("PRIMITIVE_CONORMAL_LEADING_HEIGHT=T_LOG_P")
    print("BALANCING_PRESERVES_FINITE_CHARACTER_NOT_ROY_SMALLNESS")
    print("EXACT_MOMENT_BRIDGE=BLOCKED_BY_PADE")
    print("PRIME_DERIVATIVE_CONORMAL_ANALYTIC_BRIDGE=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
