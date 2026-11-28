"""Exact checks for the integral transverse conormal divisibility audit."""

from __future__ import annotations

from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-INTEGRAL-TRANSVERSE-CONORMAL-DIVISIBILITY-AUDIT.md"


def iterate_delta(poly: sp.Expr, variables: tuple[sp.Symbol, ...],
                  coefficients: tuple[sp.Expr, ...], order: int) -> sp.Expr:
    value = sp.expand(poly)
    for _ in range(order):
        value = sp.expand(sum(c * sp.diff(value, v)
                              for v, c in zip(variables, coefficients)))
    return value


def check_principal_integral_readout() -> None:
    x = sp.symbols("x")
    # p=(x), delta=(1+x)d/dx, so kappa([x])=1.
    for h in range(10):
        ordinary = iterate_delta(x**h, (x,), (1 + x,), h)
        at_endpoint = sp.expand(ordinary).subs(x, 0)
        assert at_endpoint == factorial(h)
        assert at_endpoint // factorial(h) == 1


def check_regular_codimension_two_symmetric_power() -> None:
    x, y = sp.symbols("x y")
    # p=(x,y), kappa([x])=1 and kappa([y])=2.
    coefficients = (1 + x, 2 * (1 + y))
    for h in range(8):
        for a in range(h + 1):
            b = h - a
            monomial = x**a * y**b
            ordinary = iterate_delta(monomial, (x, y), coefficients, h)
            endpoint = sp.expand(ordinary).subs({x: 0, y: 0})
            rho = 2**b
            assert endpoint == factorial(h) * rho


def stirling_second(i: int, j: int) -> int:
    if i == j == 0:
        return 1
    if i == 0 or j == 0:
        return 0
    return j * stirling_second(i - 1, j) + stirling_second(i - 1, j - 1)


def check_finite_principal_flag_factorization() -> None:
    x = sp.symbols("x")
    for height in range(1, 10):
        ordinary = sp.zeros(height)
        divided_columns = sp.zeros(height)
        for i in range(height):
            for j in range(height):
                value = iterate_delta(x**j, (x,), (1 + x,), i).subs(x, 0)
                ordinary[i, j] = value
                assert value % factorial(j) == 0
                divided_columns[i, j] = value // factorial(j)
                assert divided_columns[i, j] == stirling_second(i, j)

        diagonal = sp.diag(*(factorial(j) for j in range(height)))
        assert ordinary == divided_columns * diagonal
        assert divided_columns.det() == 1


def check_ambient_divided_operator_counterexample() -> None:
    x = sp.symbols("x")
    second = iterate_delta(x, (x,), (1 + x,), 2)
    assert sp.expand(second) == 1 + x
    divided = sp.Poly(sp.expand(second / 2), x, domain=sp.QQ)
    assert divided.coeff_monomial(1) == sp.Rational(1, 2)
    assert divided.coeff_monomial(x) == sp.Rational(1, 2)
    assert any(c.q != 1 for c in divided.all_coeffs())


def check_positive_characteristic_nonuniqueness() -> None:
    # In characteristic 2, 2!*rho_2=0 does not determine rho_2.
    assert factorial(2) % 2 == 0
    rho_two = 1
    assert (factorial(2) * rho_two) % 2 == 0
    assert rho_two % 2 == 1


def check_transverse_scalar_localization_cost() -> None:
    x = sp.symbols("x")
    # p=(x-2), delta=x*d/dx, hence u=2.
    f = x - 2
    for h in range(9):
        ordinary = iterate_delta(f**h, (x,), (x,), h)
        endpoint = sp.expand(ordinary).subs(x, 2)
        assert endpoint == factorial(h) * 2**h

    for height in range(1, 12):
        determinant = sp.prod(2**h for h in range(height))
        assert determinant == 2 ** (height * (height - 1) // 2)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "INTEGRAL_LCI_GRADED_CONORMAL_READOUT:                 PROVED",
        "CONORMAL_FACTORIAL_EXACT_DIVISIBILITY:                PROVED",
        "NEW_FACTORIAL_DENOMINATOR_ON_CONORMAL_GRADE:          FALSE",
        "AMBIENT_DIVIDED_DERIVATION_IS_INTEGRAL:               FALSE_IN_GENERAL",
        "AUTOMATIC_FINITE_WINDOW_SAME_OWNER_CANCELLATION:      FALSE",
        "PRINCIPAL_LINE_LOCALIZATION_HAS_FIXED_INTEGRAL_COST:  FALSE_IN_GENERAL",
        "RESTRICTED_ROY_GRADED_LATTICE_FACTORIZATION:          OPEN",
        "INTEGRAL_TRANSVERSE_HASSE_OWNER_BRIDGE:               PARTIAL_GRADED_ONLY",
        "SCHANUEL_PROVED:                                      FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_principal_integral_readout()
    check_regular_codimension_two_symmetric_power()
    check_finite_principal_flag_factorization()
    check_ambient_divided_operator_counterexample()
    check_positive_characteristic_nonuniqueness()
    check_transverse_scalar_localization_cost()
    check_report_contract()
    print(
        {
            "INTEGRAL_LCI_GRADED_CONORMAL_READOUT": "PROVED",
            "CONORMAL_FACTORIAL_DENOMINATOR": False,
            "AMBIENT_DIVIDED_DERIVATION_INTEGRAL": False,
            "FINITE_WINDOW_SAME_OWNER_BRIDGE": "OPEN",
            "SCHANUEL_PROVED": False,
        }
    )


if __name__ == "__main__":
    main()
