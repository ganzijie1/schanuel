#!/usr/bin/env python3
"""Exact nonlinear-carry and valuation audit for CarryQuotient64."""

from __future__ import annotations

from pathlib import Path

import sympy as sp

from check_t2_graphcarry64_carry_loss import (
    actual_boundary_graph,
    graph_image,
    legal_block,
    selected_residue,
)
from check_t2_twolift64_weighted_z2_frontier import rational_mod


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-CARRYQUOTIENT64-NONLINEAR-VALUATION-AUDIT.md"
ZERO = (0, 0, 0, 0, 0, 0)
GOOD = (ZERO, (0, 0, 0, 0, 16, 0))
BAD_SOURCE = ((0, 0, 0, 0, 0, 16), GOOD[1])


def qminus(value: sp.Expr) -> sp.Expr:
    return sp.expand(3 * value**2 - 9 * value + 8)


def check_exceptional_counter() -> None:
    n = sp.symbols("n", integer=True, nonnegative=True)
    expected_contents = (8, 16, 8, 32, 8, 16, 8, 64)
    expected_odd_parts = (
        1536 * n**2 + 696 * n + 79,
        768 * n**2 + 540 * n + 95,
        1536 * n**2 + 1464 * n + 349,
        384 * n**2 + 462 * n + 139,
        1536 * n**2 + 2232 * n + 811,
        768 * n**2 + 1308 * n + 557,
        1536 * n**2 + 3000 * n + 1465,
        192 * n**2 + 423 * n + 233,
    )
    for residue, (content, odd_part) in enumerate(
        zip(expected_contents, expected_odd_parts)
    ):
        incoming = 64 * n + 16 + 8 * residue
        assert sp.expand(qminus(incoming) - content * odd_part) == 0

    # The first seven odd parts are identically one modulo two.
    for odd_part in expected_odd_parts[:7]:
        polynomial = sp.Poly(odd_part, n)
        assert int(polynomial.eval(0)) % 2 == 1
        assert all(
            int(coefficient) % 2 == 0
            for coefficient in polynomial.all_coeffs()[:-1]
        )

    g = expected_odd_parts[7]
    assert sp.diff(g, n) % 2 == 1

    # Exact Hensel lifts of the simple root n=1 modulo two.
    root = 1
    for exponent in range(1, 21):
        assert int(g.subs(n, root)) % (2**exponent) == 0
        if int(g.subs(n, root)) % (2 ** (exponent + 1)):
            root += 2**exponent
        assert int(g.subs(n, root)) % (2 ** (exponent + 1)) == 0
    assert root >= 2

    # The other 24 even inputs have residue 2, 4, or 6 modulo eight.
    # These identities prove their exact valuations 1, 2, and 1.
    k = sp.symbols("k", integer=True)
    other_factors = (
        (2, 2, 96 * k**2 + 12 * k + 1),
        (4, 4, 48 * k**2 + 30 * k + 5),
        (6, 2, 96 * k**2 + 108 * k + 31),
    )
    for residue, content, odd_part in other_factors:
        assert sp.expand(qminus(8 * k + residue) - content * odd_part) == 0
        polynomial = sp.Poly(odd_part, k)
        assert int(polynomial.eval(0)) % 2 == 1
        assert all(
            int(coefficient) % 2 == 0
            for coefficient in polynomial.all_coeffs()[:-1]
        )


def carry_matrix(row: int, column: int) -> sp.Matrix:
    result = sp.zeros(6, 4)
    result[row, column] = 1
    return result


def check_nonlinear_response() -> None:
    product = legal_block()
    actual = actual_boundary_graph()
    h0 = actual.applyfunc(lambda value: rational_mod(value, 128))

    baseline = selected_residue(graph_image(product, h0))
    assert baseline == GOOD
    k1 = carry_matrix(0, 0)
    k2 = carry_matrix(0, 3)
    response1 = selected_residue(graph_image(product, h0 + 32 * k1))
    response2 = selected_residue(graph_image(product, h0 + 32 * k2))
    response12 = selected_residue(
        graph_image(product, h0 + 32 * (k1 + k2))
    )
    assert response1 == baseline
    assert response2 == baseline
    assert response12 == BAD_SOURCE


def check_actual_correction() -> None:
    product = legal_block()
    actual = actual_boundary_graph()
    h5 = actual.applyfunc(lambda value: rational_mod(value, 32))
    h6 = actual.applyfunc(lambda value: rational_mod(value, 64))
    assert selected_residue(graph_image(product, h5)) == BAD_SOURCE
    assert selected_residue(graph_image(product, h6)) == GOOD
    singleton = h5 + 32 * carry_matrix(4, 2)
    assert selected_residue(graph_image(product, singleton)) == GOOD


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="ascii")
    for token in (
        "FINAL32_EXCEPTIONAL_QMINUS_COUNTER: PROVED",
        "FINAL32_EXCEPTIONAL_COUNTER_UNBOUNDED: PROVED",
        "FIRST_CARRY_SELECTED_RESPONSE_AFFINE: REFUTED",
        "LINEAR_FIRST_CARRY_QUOTIENT_WITH_LINEAR_READOUT: REFUTED",
        "NONLINEAR_CARRY64: NOT_PROVED",
        "GRAPHCARRY64: NOT_PROVED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_exceptional_counter()
    check_nonlinear_response()
    check_actual_correction()
    check_report_contract()
    print({
        "exceptional_counter": "6+v2(192*n^2+423*n+233)",
        "counter_unbounded": True,
        "first_carry_selected_response_affine": False,
        "linear_first_carry_quotient_sufficient": False,
        "actual_B205_singleton_correction": "32*E_(4,2)",
        "NonlinearCarry64_proved": False,
        "GraphCarry64_proved": False,
        "T2_CARRYQUOTIENT64_NONLINEAR_VALUATION_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
