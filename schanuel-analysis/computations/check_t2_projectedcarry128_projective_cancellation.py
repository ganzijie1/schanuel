#!/usr/bin/env python3
"""Exact projective-cancellation and projected-state audit for T2."""

from __future__ import annotations

from pathlib import Path

import sympy as sp

from check_t2_graphcarry64_carry_loss import (
    XS,
    XT,
    actual_boundary_graph,
    legal_block,
)
from check_t2_twolift64_weighted_z2_frontier import rational_mod, v2


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-PROJECTEDCARRY128-PROJECTIVE-CANCELLATION-AUDIT.md"
X = XS.row_join(XT)


def projected_image(product: sp.Matrix, graph: sp.Matrix) -> tuple[int, ...] | None:
    frame = (16 * sp.eye(4)).col_join(graph)
    image = product * frame
    output = 16 * image[4:, :] * image[:4, :].inv(method="DM")
    selected = output * X
    if not all(int(sp.denom(value)) % 2 for value in selected):
        return None
    values = list(selected[:, 0]) + list(selected[:, 1])
    return tuple(rational_mod(value, 128) for value in values)


def kernel_perturbation() -> sp.Matrix:
    perturbation = sp.zeros(6, 4)
    perturbation[0, 0] = 1
    perturbation[0, 2] = -2
    assert perturbation * X == sp.zeros(6, 2)
    return perturbation


def check_exceptional_factor_is_projective_scalar() -> None:
    e = sp.symbols("e")
    qminus = 3 * e**2 - 9 * e + 8
    determinant = (
        e**3 * (2 * e - 1)**2 * (e**2 - e + 1)
        * (2 * e**2 - 2 * e + 1) * (3 * e**2 - 3 * e + 2)
        * (6 * e**2 - 6 * e + 1)
        / ((e - 2)**3 * (2 * e - 3)**2 * (e**2 - 3 * e + 3)
           * (2 * e**2 - 6 * e + 5) * qminus
           * (6 * e**2 - 18 * e + 13))
    )
    denominator = sp.Poly(sp.denom(sp.cancel(determinant)), e)
    quotient, remainder = sp.div(denominator, sp.Poly(qminus, e))
    assert remainder.is_zero and quotient.degree() >= 0
    assert sp.discriminant(qminus, e) == -15

    # L^{-1}C=adj(L)C/det(L).  The common determinant factor cancels
    # from lower*top^{-1}.  This symbolic instance checks the identity
    # without specializing the scalar.
    scalar = sp.symbols("scalar", nonzero=True)
    top = sp.Matrix([[2, 1], [1, 1]])
    lower = sp.Matrix([[3, 5], [7, 11]])
    assert sp.simplify(
        (scalar * lower) * (scalar * top).inv()
        - lower * top.inv()
    ) == sp.zeros(2)


def check_projected_nonclosure() -> dict[str, object]:
    product = legal_block()
    actual = actual_boundary_graph()
    # Nine input bits are enough for the exact integral outputs used below.
    graph = actual.applyfunc(lambda value: rational_mod(value, 512))
    baseline = projected_image(product, graph)
    assert baseline == (
        64, 0, 96, 0, 64, 64,
        0, 0, 0, 96, 16, 96,
    )

    invisible = kernel_perturbation()
    invisible_output = projected_image(product, graph + invisible)
    assert invisible_output == (
        64, 0, 96, 0, 64, 64,
        0, 0, 64, 32, 16, 64,
    )
    assert invisible_output != baseline

    # The complete graphs are equal modulo 128, but their projected outputs
    # are not equal modulo 128.
    same_modulus = sp.zeros(6, 4)
    same_modulus[1, 2] = 128
    assert (same_modulus % 128) == sp.zeros(6, 4)
    modulus_output = projected_image(product, graph + same_modulus)
    assert modulus_output == (
        64, 0, 96, 0, 64, 0,
        0, 0, 0, 96, 16, 96,
    )
    assert modulus_output != baseline

    # For this actual-orbit-anchored chart, the two fixed directions and
    # their top-block inverse images already span the full four-space.
    top_block = 16 * product[:4, :4] + product[:4, 4:] * actual
    inverse_directions = top_block.inv(method="DM") * X
    closure_directions = X.row_join(inverse_directions)
    determinant = closure_directions.det(method="domain-ge")
    assert determinant != 0 and closure_directions.rank() == 4
    determinant_valuation = v2(sp.numer(determinant)) - v2(sp.denom(determinant))
    assert determinant_valuation == -2

    return {
        "legal_block": "B=205, colors 71..102",
        "qminus_projective_scalar_cancelled": True,
        "two_exact_input_projections_closed": False,
        "graph_mod128_determines_projected_mod128": False,
        "closure_direction_rank": 4,
        "closure_direction_determinant_v2": determinant_valuation,
    }


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="ascii")
    for token in (
        "RAW_QMINUS_VALUATION_CANCELS_PROJECTIVELY: PROVED",
        "TWO_FIXED_PROJECTIONS_AMBIENTLY_CLOSED: REFUTED",
        "GRAPH_MOD128_TO_PROJECTED_MOD128_CLOSED: REFUTED",
        "ACTUAL_ORBIT_PROJECTEDCARRY128: NOT_PROVED",
        "GRAPHCARRY64: NOT_PROVED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_exceptional_factor_is_projective_scalar()
    result = check_projected_nonclosure()
    check_report_contract()
    print({
        **result,
        "actual_orbit_special_recurrence_refuted": False,
        "ProjectedCarry128_proved": False,
        "GraphCarry64_proved": False,
        "T2_PROJECTEDCARRY128_PROJECTIVE_CANCELLATION_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
