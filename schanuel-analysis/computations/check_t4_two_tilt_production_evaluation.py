"""Exact checks for the two-tilt production-evaluation reduction."""

from __future__ import annotations

from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-TWO-TILT-PRODUCTION-EVALUATION-REDUCTION-AUDIT.md"
X, Y, U = sp.symbols("X Y U")


def euler(poly: sp.Expr) -> sp.Expr:
    return sp.expand(Y * sp.diff(poly, Y))


def d_u(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, X) + U * euler(poly))


def d_c(poly: sp.Expr, c: int) -> sp.Expr:
    return sp.expand(sp.diff(poly, X) + c * euler(poly))


def iterate(op, poly: sp.Expr, count: int) -> sp.Expr:
    out = poly
    for _ in range(count):
        out = op(out)
    return sp.expand(out)


def hasse_u(poly: sp.Expr, q: int) -> sp.Expr:
    return sp.expand(sp.diff(poly, U, q) / factorial(q))


def check_zero_order_fold() -> None:
    bs = {
        (0, 0): 1 + 2 * U + U**2,
        (1, 0): 2 - U + 3 * U**2,
        (0, 2): U - 2 * U**2,
        (2, 1): 3 + U**3,
    }
    for j in range(4):
        for r in range(5):
            lhs = 0
            q3 = 0
            for (m, k), b in bs.items():
                monomial = X**k * Y**m
                packet = iterate(d_u, monomial, r)
                lhs += b.subs(U, 3) * packet.subs({U: 3, X: j, Y: 2**j})
                q3 += b.subs(U, 3) * monomial
            rhs = iterate(lambda p: d_c(p, 3), q3, r).subs({X: j, Y: 2**j})
            assert sp.expand(lhs - rhs) == 0


def check_hasse_operator_and_product() -> None:
    monomials = (1, X, Y, X**2 * Y**3)
    for monomial in monomials:
        for r in range(6):
            packet = iterate(d_u, monomial, r)
            for q in range(7):
                lhs = hasse_u(packet, q).subs(U, 3)
                if q <= r:
                    rhs = sp.binomial(r, q) * iterate(
                        euler,
                        iterate(lambda p: d_c(p, 3), monomial, r - q),
                        q,
                    )
                else:
                    rhs = 0
                assert sp.expand(lhs - rhs) == 0

    b = 2 - U + 3 * U**2 - 2 * U**4
    monomial = X**3 * Y**2
    for r in range(6):
        packet = iterate(d_u, monomial, r)
        for q in range(7):
            lhs = hasse_u(b * packet, q).subs(U, 3)
            rhs = 0
            for i in range(q + 1):
                e_order = q - i
                if e_order > r:
                    continue
                term = iterate(lambda p: d_c(p, 3), monomial, r - e_order)
                term = iterate(euler, term, e_order)
                rhs += hasse_u(b, i).subs(U, 3) * sp.binomial(r, e_order) * term
            assert sp.expand(lhs - rhs) == 0


def check_growing_euler_order() -> None:
    # Formal commuting variables d,e certify the operator binomial identity.
    d, e = sp.symbols("d e")
    for r in range(1, 9):
        expanded = sp.Poly(sp.expand((d + 2 * e) ** r), d, e)
        assert expanded.coeff_monomial(e**r) == 2**r
        assert max(monom[1] for monom, _ in expanded.terms()) == r


def check_active_exponents() -> None:
    # R=N^(6/5+o(1)) is o(T/log T), T=N^(27/20+o(1)).
    assert sp.Rational(6, 5) < sp.Rational(27, 20)
    assert sp.Rational(27, 20) - sp.Rational(6, 5) == sp.Rational(3, 20)


def check_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "ZERO_ORDER_U3_EVALUATION_EQUALS_D3_PACKET:             PROVED",
        "POSITIVE_HASSE_PRODUCT_FORMULA:                         PROVED",
        "TWO_TILTS_ALGEBRAICALLY_SUFFICE_FOR_RANK_ONE_U3_ROW:   PROVED",
        "TWO_TILTS_REPLACE_FULL_POSITIVE_HASSE_FLAG:             FALSE",
        "FIXED_K_WRONSKIAN_THEOREM_IMPLIES_GROWING_D3_PACKET:     FALSE",
        "SIMULTANEOUS_ROY_SMALLNESS_FOR_D1_AND_D3:                OPEN",
        "RELATIVE_DROC_COLLAR_CONGRUENCE_FROM_TWO_TILTS:          OPEN",
        "SCHANUEL_PROVED:                                         FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_zero_order_fold()
    check_hasse_operator_and_product()
    check_growing_euler_order()
    check_active_exponents()
    check_markers()
    print("T4_TWO_TILT_PRODUCTION_EVALUATION=PASS")
    print("ZERO_ORDER_U3_EVALUATION_EQUALS_D3_PACKET=True")
    print("POSITIVE_HASSE_PRODUCT_FORMULA=True")
    print("FIXED_K_THEOREM_SUFFICES_FOR_GROWING_D3=False")
    print("SIMULTANEOUS_ROY_SMALLNESS_D1_D3=False")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
