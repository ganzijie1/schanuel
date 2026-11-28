"""Exact checks for the Hasse lcm derivation bridge audit."""

from __future__ import annotations

from math import factorial, gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-HASSE-LCM-DERIVATION-BRIDGE-AUDIT.md"


def lcm_to(n: int) -> int:
    value = 1
    for k in range(1, n + 1):
        value = value * k // gcd(value, k)
    return value


def valuation(number: int, prime: int) -> int:
    value = abs(number)
    result = 0
    while value and value % prime == 0:
        result += 1
        value //= prime
    return result


def check_truncated_log_identity() -> None:
    x = sp.symbols("x")
    for degree in range(0, 13):
        polynomial = sum((index + 1) * x**index for index in range(degree + 1))
        difference = polynomial.subs(x, x + 1) - polynomial
        power = sp.expand(difference)
        recovered = 0
        for k in range(1, degree + 1):
            recovered += sp.Rational((-1) ** (k - 1), k) * power
            power = sp.expand(power.subs(x, x + 1) - power)
        assert sp.expand(recovered - sp.diff(polynomial, x)) == 0


def check_lcm_depth() -> None:
    for bound in range(2, 80):
        common = lcm_to(bound)
        for prime in (2, 3, 5, 7, 11, 13):
            expected = 0
            power = prime
            while power <= bound:
                expected += 1
                power *= prime
            assert valuation(common, prime) == expected
        assert all(common % k == 0 for k in range(1, bound + 1))


def removed_sequence(n: int, r: int, prime: int) -> int:
    if n < r * prime:
        return 0
    total = 0
    current = n
    while current >= r * prime:
        current //= prime
        total += current - r
    return total


def check_johnson_recursion_and_formula() -> None:
    for prime in (2, 3, 5, 7):
        for r in range(1, 8):
            for n in range(r * prime, 180):
                value = removed_sequence(n, r, prime)
                recursive = removed_sequence(n // prime, r, prime) + n // prime - r
                assert value == recursive

                k = 0
                power = prime
                while power * r <= n:
                    k += 1
                    power *= prime
                legendre = valuation(factorial(n), prime)
                tail = valuation(factorial(n // (prime**k)), prime)
                assert value == legendre - tail - k * r


def check_finite_window_escape() -> None:
    x = sp.symbols("x")
    for endpoint, denominator in ((3, 5), (4, 7), (5, 11)):
        polynomial = sp.prod(x - node for node in range(endpoint)) / denominator
        assert all(polynomial.subs(x, node) == 0 for node in range(endpoint))
        assert polynomial.subs(x, endpoint).q != 1


def check_removed_ordering_owner_mismatch() -> None:
    """Nodewise first jets do not imply integral cross-node differences."""

    x = sp.symbols("x")
    polynomial = sp.Poly((-x**3 + 3 * x**2) / 4, x)
    derivative = sp.diff(polynomial.as_expr(), x)
    assert polynomial.eval(0) == 0
    assert polynomial.eval(2) == 1
    assert derivative.subs(x, 0) == 0
    assert derivative.subs(x, 2) == 0
    assert (polynomial.eval(2) - polynomial.eval(0)) / 2 == sp.Rational(1, 2)


def check_all_derivatives_clearing_is_too_large() -> None:
    for bound in (12, 20, 35):
        first = lcm_to(bound)
        all_orders = 1
        for prime in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
            if prime <= bound:
                all_orders *= prime ** (bound // prime)
                assert valuation(all_orders, prime) == bound // prime
                assert valuation(first, prime) <= valuation(all_orders, prime)
        assert all_orders % first == 0


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "TRUNCATED_LOG_DERIVATION_IDENTITY:                  PROVED",
        "ONE_DERIVATIVE_COMMON_CLEARING:                     LCM_1_TO_T",
        "ONE_DERIVATIVE_P_DEPTH:                             FLOOR_LOG_P_T",
        "JOHNSON_REMOVED_ORDERING_RECURSION_ON_Z:            PROVED_IN_SOURCE",
        "JOHNSON_FINITE_SET_SHUFFLE:                          PROVED_IN_SOURCE",
        "REMOVED_ORDERING_ALGEBRA_EQUALS_NODEWISE_HASSE:      FALSE_IN_GENERAL",
        "FINITE_WINDOW_STABLE_UNDER_FORWARD_DIFFERENCE:      FALSE",
        "LCM_OPERATOR_DESCENDS_TO_SATURATED_ENDPOINT_QUOTIENT: OPEN",
        "HASSE_SATURATED_LAYER_EXCHANGE_LOG_BOUND:           OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_truncated_log_identity()
    check_lcm_depth()
    check_johnson_recursion_and_formula()
    check_finite_window_escape()
    check_removed_ordering_owner_mismatch()
    check_all_derivatives_clearing_is_too_large()
    check_report_contract()
    print("T4_HASSE_LCM_DERIVATION_BRIDGE=PASS")
    print("TRUNCATED_LOG_DERIVATION_IDENTITY=PROVED")
    print("ONE_DERIVATIVE_P_DEPTH=FLOOR_LOG_P_T")
    print("FINITE_WINDOW_SATURATED_LOG_BRIDGE=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
