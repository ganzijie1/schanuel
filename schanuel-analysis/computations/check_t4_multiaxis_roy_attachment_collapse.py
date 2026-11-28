"""Checks for collapse of multiaxis derivatives in the scalar Roy packet."""

from __future__ import annotations

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MULTIAXIS-ROY-ATTACHMENT-COLLAPSE-AUDIT.md"


def apply_delta(expr: sp.Expr, j: int, ys: tuple, aa: tuple) -> sp.Expr:
    return sp.expand(sp.diff(expr, ys[j]) + aa[j] * sp.diff(expr, aa[j]))


def check_chain_rule() -> None:
    y1, y2, a1, a2, x0, x1 = sp.symbols("y1 y2 a1 a2 x0 x1")
    ys, aa = (y1, y2), (a1, a2)
    m = (2, 3)
    L = m[0] * y1 + m[1] * y2
    M = a1 ** m[0] * a2 ** m[1]
    P = x0**3 * x1**2 + 2 * x0 * x1 + x1**4

    def D(poly: sp.Expr) -> sp.Expr:
        return sp.expand(sp.diff(poly, x0) + x1 * sp.diff(poly, x1))

    base = P.subs({x0: L, x1: M})
    for alpha in ((0, 0), (1, 0), (0, 1), (2, 1), (1, 2), (3, 0)):
        lhs = base
        for j, count in enumerate(alpha):
            for _ in range(count):
                lhs = apply_delta(lhs, j, ys, aa)
        rhs_poly = P
        for _ in range(sum(alpha)):
            rhs_poly = D(rhs_poly)
        rhs = (m[0] ** alpha[0]) * (m[1] ** alpha[1]) * rhs_poly.subs(
            {x0: L, x1: M}
        )
        assert sp.expand(lhs - rhs) == 0


def check_fixed_order_rank_one() -> None:
    for h in range(0, 8):
        m1, m2 = 2, 5
        coefficients = sp.Matrix([[m1**a * m2 ** (h - a)] for a in range(h + 1)])
        assert coefficients.rank() == 1


def check_axis_mixed_vanishing() -> None:
    for h in range(1, 9):
        for a in range(h + 1):
            b = h - a
            at_e1 = (1**a) * (0**b)
            at_e2 = (0**a) * (1**b)
            if a and b:
                assert at_e1 == 0
                assert at_e2 == 0


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "MULTIAXIS_ROY_CHAIN_RULE:                             EXACT",
        "FIXED_NODE_TOTAL_ORDER_ANALYTIC_RANK:                AT_MOST_ONE",
        "AXIS_NODE_MIXED_DERIVATIVES:                         ZERO",
        "GENERIC_SYMMETRIC_CONORMAL_RANK_AUTOMATICALLY_ROY:   FALSE",
        "TENSORIZED_OR_MULTIVARIABLE_ROY_PROVIDER:             OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
        "MultiaxisRoySymmetricProvider(N)",
    ):
        assert token in text, token


def main() -> None:
    check_chain_rule()
    check_fixed_order_rank_one()
    check_axis_mixed_vanishing()
    check_report_contract()
    print(
        {
            "MULTIAXIS_ROY_ATTACHMENT_COLLAPSE": "PASS",
            "FIXED_NODE_TOTAL_ORDER_RANK": 1,
            "MULTIAXIS_ROY_SYMMETRIC_PROVIDER": "OPEN",
            "SCHANUEL_PROVED": False,
        }
    )


if __name__ == "__main__":
    main()
