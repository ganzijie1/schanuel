#!/usr/bin/env python3
"""Exact checks for the mixed D,D3 same-object analytic supplier audit."""

from fractions import Fraction
from math import comb, factorial, prod
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-T4-MIXED-D-D3-SAME-OBJECT-ANALYTIC-SUPPLIER-AUDIT.md"
X, Y, z, w = sp.symbols("X Y z w")


def n_op(poly: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(poly, X))


def e_op(poly: sp.Expr) -> sp.Expr:
    return sp.expand(Y * sp.diff(poly, Y))


def d_op(poly: sp.Expr) -> sp.Expr:
    return sp.expand(n_op(poly) + e_op(poly))


def d3_op(poly: sp.Expr) -> sp.Expr:
    return sp.expand(n_op(poly) + 3 * e_op(poly))


def iterate(op, poly: sp.Expr, order: int) -> sp.Expr:
    out = poly
    for _ in range(order):
        out = op(out)
    return sp.expand(out)


def flow_checks() -> None:
    poly = 2 - 3 * X + X**3 + 5 * Y + 7 * X**2 * Y**2
    flow = sp.expand(poly.subs({X: X + z + w, Y: Y * sp.exp(z + 3 * w)}))
    for a in range(4):
        for b in range(4):
            analytic = sp.diff(flow, z, a, w, b).subs({z: 0, w: 0})
            algebraic = iterate(d3_op, iterate(d_op, poly, a), b)
            assert sp.simplify(analytic - algebraic) == 0


def tangential_counterexample_checks() -> None:
    for degree in range(1, 9):
        q = factorial(degree) * Y - sum(
            factorial(degree) // factorial(n) * X**n
            for n in range(degree + 1)
        )
        for order in range(degree + 1):
            assert iterate(d_op, q, order).subs({X: 0, Y: 1}) == 0
        assert e_op(q).subs({X: 0, Y: 1}) == factorial(degree)


def de_packet_rank_checks() -> None:
    # Rows D^k E^b on X^i Y^j at (0,1).
    for a_degree in range(1, 6):
        for b_degree in range(1, 5):
            columns = [
                (i, j)
                for i in range(a_degree + 1)
                for j in range(b_degree + 1)
            ]
            for k_max in range(a_degree + 1):
                for h_max in range(b_degree + 1):
                    rows = []
                    for k in range(k_max + 1):
                        for h in range(h_max + 1):
                            rows.append([
                                (
                                    0
                                    if i > k
                                    else factorial(k) // factorial(k - i)
                                    * (1 if k - i + h == 0 else j ** (k - i + h))
                                )
                                for i, j in columns
                            ])
                    matrix = sp.polys.matrices.DomainMatrix.from_list_sympy(
                        len(rows), len(columns), rows
                    )
                    assert matrix.rank() == (k_max + 1) * (h_max + 1)


def mixed_transform_checks() -> None:
    poly = 1 + 2 * X**3 - 5 * X * Y + 7 * Y**4
    for k in range(5):
        for b in range(5):
            lhs = 2**b * iterate(e_op, iterate(d_op, poly, k), b)
            rhs = 0
            for c in range(b + 1):
                term = iterate(d3_op, iterate(d_op, poly, k + b - c), c)
                rhs += (-1) ** (b - c) * comb(b, c) * term
            assert sp.expand(lhs - rhs) == 0


def polarization_checks() -> None:
    for q in range(1, 9):
        vandermonde = sp.Matrix([
            [slope**power for power in range(q + 1)]
            for slope in range(q + 1)
        ])
        expected = prod(factorial(m) for m in range(1, q + 1))
        assert vandermonde.det() == expected
        assert vandermonde.rank() == q + 1


def exponent_checks() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    h_available = 1 + t0 + t1 - 2 * u
    kappa = max(Fraction(1), t0, t1 + s1)
    gamma_lower = u - t0
    gamma_upper = u - t1

    assert h_available == Fraction(1, 10)
    assert t1 > h_available
    assert kappa == Fraction(63, 50) < u
    assert gamma_lower == Fraction(3, 20)
    assert gamma_upper == Fraction(3, 4)
    assert gamma_lower < gamma_upper
    assert u + t1 == Fraction(39, 20) > u
    assert 2 * t0 == Fraction(12, 5) > u
    assert t0 + t1 == Fraction(9, 5) > u
    assert s0 < u


def report_marker_checks() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "MIXED_ROWS_HAVE_EXACT_BIDISC_REALIZATION: TRUE",
        "ROY_SLICE_SMALLNESS_IMPLIES_BIDISC_SMALLNESS: FALSE",
        "POLARIZATION_REDUCES_INDEPENDENT_CONSTRAINTS: FALSE",
        "ORDINARY_RESELECTION_AVAILABLE_TRANSVERSE_EXPONENT: 1/10",
        "ELEMENTARY_VIABLE_TUBE_WINDOW: [3/20,3/4)",
        "SAME_OBJECT_MIXED_ANALYTIC_SUPPLIER: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in markers:
        assert marker in text


if __name__ == "__main__":
    flow_checks()
    tangential_counterexample_checks()
    de_packet_rank_checks()
    mixed_transform_checks()
    polarization_checks()
    exponent_checks()
    report_marker_checks()
    print("MIXED_D_D3_FLOW_IDENTITY=PASS")
    print("TANGENTIAL_TO_TRANSVERSE_COUNTEREXAMPLE=PASS")
    print("DE_PACKET_RANK_AND_MIXED_TRANSFORM=PASS")
    print("POLARIZATION_AND_EXPONENT_BARRIERS=PASS")
    print("SAME_OBJECT_MIXED_ANALYTIC_SUPPLIER=OPEN")
    print("SCHANUEL_PROVED=FALSE")
