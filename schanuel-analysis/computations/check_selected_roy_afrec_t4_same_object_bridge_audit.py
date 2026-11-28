"""Exact small-packet checks for the selected-Roy/AFREC to T4 type audit."""

from __future__ import annotations

import math
from pathlib import Path

import sympy as sp

from check_afrec_hidden_lowering_leading_matrix import packet_rows
from check_t4_actual_endpoint_finite_ski_audit import build_endpoint


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "SELECTED-ROY-AFREC-T4-SAME-OBJECT-BRIDGE-AUDIT.md"


def evaluate(polynomial, point):
    return sum(
        coefficient
        * math.prod(point[index] ** exponent for index, exponent in enumerate(monomial))
        for monomial, coefficient in polynomial.items()
    )


def check_afrec_chart_packet():
    monomials, rows, labels, polynomials = packet_rows()
    active = [
        target
        for target in range(len(monomials))
        if any(row[target] for row in rows)
    ]
    chart_map = sp.Matrix(
        [[rows[source][target] for source in range(len(rows))] for target in active]
    )
    assert chart_map.shape == (22, 53)
    assert chart_map.rank() == 18
    assert all(len(label) == 4 for label in labels)

    deletion_ranks = []
    for coordinate in range(chart_map.rows):
        boundary = chart_map.copy()
        boundary.row_del(coordinate)
        deletion_ranks.append(boundary.rank())
    assert deletion_ranks == [18] * 22

    # Selecting coefficients evaluates chart polynomials.  It produces one
    # scalar per chart, hence a 1 x 53 functional, not an endpoint matrix.
    point = (1, 2, 3, 4)
    selected = sp.Matrix([[evaluate(polynomial, point) for polynomial in polynomials]])
    assert selected.shape == (1, 53)
    assert selected.rank() == 1
    assert all(value != 0 for value in selected)
    return chart_map.rank(), len(labels[0])


def check_smallest_t4_endpoint():
    rows, _labels, _phi, _a1, _d_k1, endpoint = build_endpoint(0)
    constant_index = rows.index((0, 0, 0))
    assert endpoint.shape == (72, 420)
    assert endpoint.rank() == 70
    boundary = sp.Matrix(endpoint)
    boundary.row_del(constant_index)
    assert boundary.rank() == 69
    return endpoint.rank()


def check_report_contract(chart_rank, chart_degree, t4_rank):
    assert chart_rank == 18
    assert chart_degree == 4
    assert t4_rank == 70
    assert t4_rank - chart_degree == 66
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "contract T_N with the selected p_N to obtain M_N(p_N)",
        "fixed packet has labelled adjacent constant row             FALSE",
        "direct fixed-packet AFREC -> T4 same-object bridge       IMPOSSIBLE",
        "arbitrary-prime integral rho_N and T_N                      OPEN",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        "Schanuel                                             NOT CLAIMED",
    ):
        assert token in text


def main():
    chart_rank, chart_degree = check_afrec_chart_packet()
    t4_rank = check_smallest_t4_endpoint()
    check_report_contract(chart_rank, chart_degree, t4_rank)
    print("selected-Roy/AFREC to T4 same-object bridge audit: PASS")


if __name__ == "__main__":
    main()
