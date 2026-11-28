"""Exact moving-principal Hasse thickening return checks."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MOVING-PRINCIPAL-HASSE-THICKENING-RETURN-AUDIT.md"
U, F, t = sp.symbols("U F t")


def truncate(expression: sp.Expr, order: int) -> sp.Expr:
    return sp.Poly(sp.expand(expression), t).trunc(10**9).as_expr().series(
        t, 0, order + 1
    ).removeO().expand()


def forward(expression: sp.Expr, order: int) -> sp.Expr:
    return truncate(
        expression.subs({U: U + t, F: F - 2 * U * t - t**2}, simultaneous=True),
        order,
    )


def backward(expression: sp.Expr, order: int) -> sp.Expr:
    return truncate(
        expression.subs({U: U - t, F: F + 2 * U * t - t**2}, simultaneous=True),
        order,
    )


def automorphism_checks() -> None:
    tests = (
        U,
        F,
        U**3 + 2 * U * F + F**2,
        3 * U**2 * F**3 - 5 * F + 7,
    )
    for order in range(1, 9):
        for expression in tests:
            assert backward(forward(expression, order), order) == expression
            assert forward(backward(expression, order), order) == expression

    moved_f = forward(F, 8)
    assert moved_f == F - 2 * U * t - t**2
    assert moved_f.coeff(t, 1).subs(U, 3) == -6
    assert moved_f.coeff(t, 2) == -1


def ideal_transport_checks() -> None:
    moved_f = F - 2 * U * t - t**2
    for h in range(1, 7):
        for order in range(1, 9):
            assert forward(F**h, order) == truncate(moved_f**h, order)
            assert backward(truncate(moved_f**h, order), order) == F**h

        # The first coefficient witnesses failure of descent to the static
        # quotient: it has F-adic order h-1, not h.
        first = sp.expand(moved_f**h).coeff(t, 1)
        assert sp.expand(first + 2 * h * U * F ** (h - 1)) == 0
        assert sp.Poly(first, F).as_dict().get((h - 1,), 0) != 0


def exponent_check() -> None:
    rho = Fraction(33, 50)
    u = Fraction(27, 20)
    assert rho < u


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "STATIC_THICKENING_PRODUCTION_HS_ENDOMORPHISM: FALSE",
        "MOVING_THICKENING_TRANSLATION_ISOMORPHISM: PROVED",
        "INTEGRAL_PREFIX_COMPATIBILITY: PROVED",
        "PARABOLA_FIRST_CONORMAL_VELOCITY: -6",
        "MOVING_RETURN_PRESERVES_RELATION_SMITH_DATA: PROVED",
        "FORMAL_GRAPH_IS_FIRST_LINEARIZATION_NOT_SAME_ENDPOINT: TRUE",
        "LITERAL_T4_FOUR_FACE_MOVING_IDENTIFICATION: OPEN",
        "MOVING_ROY_SMALL_MULTI_AUXILIARY_ATTACHMENT: OPEN",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    automorphism_checks()
    ideal_transport_checks()
    exponent_check()
    report_contract()
    print({
        "moving_translation_isomorphism": True,
        "first_conormal_velocity_at_parabola_point": -6,
        "static_descent": False,
        "prefixes_checked": 8,
        "thickening_orders_checked": 6,
        "literal_T4_moving_identification": "OPEN",
        "T4_MOVING_PRINCIPAL_HASSE_THICKENING_RETURN": "PASS",
    })


if __name__ == "__main__":
    main()
