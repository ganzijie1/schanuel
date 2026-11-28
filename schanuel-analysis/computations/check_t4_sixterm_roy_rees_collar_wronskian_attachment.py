#!/usr/bin/env python3
"""Check the same-column Roy/Rees collar Wronskian attachment."""

from fractions import Fraction
from math import factorial
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "T4-SIXTERM-ROY-REES-COLLAR-WRONSKIAN-ATTACHMENT-AUDIT.md"


def falling(n: int, k: int) -> int:
    answer = 1
    for value in range(k):
        answer *= n - value
    return answer


def wronskian(rank: int) -> sp.Matrix:
    z = sp.symbols("z")
    jets = sp.symbols(f"q0:{rank}")
    return sp.Matrix(
        rank,
        rank,
        lambda i, j: sum(
            sp.binomial(i, k)
            * falling(j, k)
            * z ** (j - k)
            * jets[i - k]
            for k in range(min(i, j) + 1)
        ),
    )


def check_ordinary_flow() -> None:
    z, w, v, t = sp.symbols("z w v t")
    polynomial = 2 + z**3 * w + 5 * z * w**2

    def derivation(expression: sp.Expr) -> sp.Expr:
        return sp.diff(expression, z) + w * sp.diff(expression, w)

    iterate = polynomial
    flow = polynomial.subs({z: v + t, w: 3 * sp.exp(t)}, simultaneous=True)
    for order in range(6):
        ordinary = iterate.subs({z: v, w: 3})
        analytic = sp.diff(flow, t, order).subs(t, 0)
        assert sp.expand(ordinary - analytic) == 0
        iterate = derivation(iterate)

    # Minimal factorial obstruction.
    p = w
    p2 = derivation(derivation(p)).subs(w, 3)
    assert p2 == 3
    assert p2 / factorial(2) == sp.Rational(3, 2)
    assert not (p2 / factorial(2)).is_Integer


def check_wronskian_and_collar() -> None:
    for rank in range(1, 7):
        wmat = wronskian(rank)
        q0 = sp.symbols("q0")
        factorial_product = sp.prod(factorial(j) for j in range(rank))
        assert sp.factor(wmat.det()) == factorial_product * q0**rank

        # A genuine rectangular returned block; the selected coordinates
        # are the first rank Q-coordinates.
        qrank = rank + 2
        relative_rank = max(1, rank - 1)
        returned = sp.Matrix(
            qrank,
            relative_rank,
            lambda i, j: ((i + 2) * (j + 1) + i * j) % 5 - 2,
        )
        selector = sp.zeros(rank, qrank)
        selector[:, :rank] = sp.eye(rank)
        section = selector.T
        gram = sp.eye(rank) + (selector * returned) * (selector * returned).T

        # Columns are ordered: every collar, then the same raw Wronskian
        # columns embedded by the selected-coordinate section.
        top = sp.Matrix.hstack(
            sp.eye(relative_rank),
            -returned.T * section * wmat,
        )
        bottom = sp.Matrix.hstack(selector * returned, wmat)
        chart = sp.Matrix.vstack(top, bottom)
        lr = selector * returned
        elimination = sp.Matrix.vstack(
            sp.Matrix.hstack(
                sp.eye(relative_rank), sp.zeros(relative_rank, rank)
            ),
            sp.Matrix.hstack(-lr, sp.eye(rank)),
        )
        eliminated = sp.Matrix.vstack(
            top,
            sp.Matrix.hstack(sp.zeros(rank, relative_rank), gram * wmat),
        )
        assert elimination.det() == 1
        assert elimination * chart == eliminated
        if rank <= 3:
            assert sp.factor(chart.det()) == sp.factor(gram.det() * wmat.det())
        assert gram.det() >= 1


def check_nonzero_seed_finite_boxes() -> None:
    z, w, v = sp.symbols("z w v")

    def derivation(expression: sp.Expr) -> sp.Expr:
        return sp.diff(expression, z) + w * sp.diff(expression, w)

    for degree_z in range(3):
        for degree_w in range(1, 5):
            # A deterministic nonzero polynomial including the case whose
            # zeroth specialization at w=3 vanishes.
            polynomial = (w - 3) ** degree_w * (1 + z**degree_z)
            iterate = polynomial
            values = []
            for _order in range(degree_w + 1):
                values.append(sp.expand(iterate.subs({z: v, w: 3})))
                iterate = derivation(iterate)
            assert any(value != 0 for value in values)


def check_budget_and_anchors() -> None:
    rho = Fraction(3, 5)
    u = Fraction(27, 20)
    assert 2 * rho == Fraction(6, 5)
    assert 2 * rho < u
    assert u - 2 * rho == Fraction(3, 20)

    text = AUDIT.read_text(encoding="utf-8")
    anchors = (
        "ROY_ANALYTIC_ORDINARY_LIFT_SAME_COLUMNS:       PROVED",
        "ANALYTIC_DIVIDED_LIFT_INTEGRAL:                FALSE_FOR_H>=3",
        "RAW_WRONSKIAN_COLUMNS_IN_LITERAL_COLLAR:       CONSTRUCTED",
        "COLLAR_CHART_DETERMINANT:                      det_G_REES_times_det_W",
        "COLLAR_DESTROYS_WRONSKIAN_NONVANISHING:        FALSE",
        "COLLAR_CHANGES_ROY_COLUMNS:                    FALSE",
        "FACTORIAL_AND_GRAM_COST_EXPONENT:              6/5",
        "COEFFICIENT_BASE_CERTIFICATE:                  NONZERO_OVER_LOCALIZED_Z[V]",
        "SAME_SECTION_TSYM_TATE_ADELIC_COMPARISON:      OPEN",
        "SCHANUEL_PROVED:                               FALSE",
        "det(G_Rees) det(W)",
        "G_Rees W",
    )
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_ordinary_flow()
    check_wronskian_and_collar()
    check_nonzero_seed_finite_boxes()
    check_budget_and_anchors()
    print("ROY_ANALYTIC_ORDINARY_LIFT: SAME_COLUMNS_EXACT")
    print("DIVIDED_ANALYTIC_ROWS: NONINTEGRAL_FROM_ORDER_TWO")
    print("RAW_COLLAR_CHART: det(G_Rees)*det(Wronskian)")
    print("COEFFICIENT_BASE: localized Z[V]")
    print("TSYM_TATE_ADELIC_SAME_SECTION: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_ROY_REES_COLLAR_WRONSKIAN_ATTACHMENT: PASS")


if __name__ == "__main__":
    main()
