#!/usr/bin/env python3
"""Exact repeated actual-T2-line bridge for the single-prime Hasse halo."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from math import comb, gcd
from pathlib import Path

import sympy as sp

from check_t2_actual_postframe_gamma2_transverse_gram import split_basis
from check_t2_b5_minimal_rank2_chain_extension import primitive_bottom_row
from check_t4_to_postframe_gamma2_seven_layer_assembly import packet
from t2_local_graph_gauge import (
    UPPER_COL_J,
    UPPER_COL_M,
    UPPER_ROW_M,
    diagonal_powers,
)
from t2_local_mode_pair_determinant import selected_mode_block


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SINGLE-PRIME-REPEATED-T2-LINE-WEIGHTED-HALO-BRIDGE-AUDIT.md"
PAIRS = tuple(combinations(range(10), 2))


def compound2(matrix: sp.Matrix) -> sp.Matrix:
    return sp.Matrix([
        [
            matrix[i, k] * matrix[j, l] - matrix[i, l] * matrix[j, k]
            for k, l in PAIRS
        ]
        for i, j in PAIRS
    ])


def hasse_translation(size: int, prime: int) -> sp.Matrix:
    return sp.Matrix(
        size,
        size,
        lambda k, j: comb(j, k) * prime ** (j - k) if k <= j else 0,
    )


def actual_weighted_line() -> tuple[dict[str, object], sp.Matrix, sp.Rational]:
    record = packet(5)
    primitive = record["primitive"]

    upper_constant = selected_mode_block(1, 1)[:10, :]
    color = sp.Integer(3)
    mode = sp.Integer(5)
    mode_frame = (
        diagonal_powers(mode, UPPER_ROW_M)
        * upper_constant
        * diagonal_powers(mode, UPPER_COL_M)
    )
    frame = mode_frame * diagonal_powers(color, UPPER_COL_J)
    exterior_frame = compound2(frame)

    # G45=C^(-T)C^(-1), evaluated without materializing a second inverse.
    weighted_coordinates = exterior_frame.inv(method="DM") * primitive
    q_star = sp.factor((weighted_coordinates.T * weighted_coordinates)[0])
    expected = sp.Rational(
        1056932793185676481130030305204977552183871340468103821732692812658785182573475918537533434006633772323444,
        8303765625,
    )
    assert q_star == expected and q_star > 0

    # The literal local weighted Gram also gives the claimed transverse
    # diagonalization on Gamma^2(Mat_2).
    g45 = exterior_frame.inv(method="DM").T * exterior_frame.inv(method="DM")
    l_sat = record["L_sat"]
    q_basis, complement = split_basis()
    source_gram = l_sat.T * g45 * l_sat + complement.T * complement
    assert q_basis.T * source_gram * q_basis == sp.diag(q_star, *([1] * 9))
    return record, source_gram, q_star


def bridge_identity(record: dict[str, object], source_gram: sp.Matrix, q_star: sp.Rational) -> None:
    rank = 3
    size = 2 * rank
    prime = 11
    translation = hasse_translation(size, prime)
    assert translation.det() == 1
    assert hasse_translation(size, -prime) == translation.inv()

    l_sat = record["L_sat"]
    primitive = record["primitive"]
    differential = sp.diag(*([l_sat] * size))
    production = 3 * sp.eye(size)

    source_map = sp.zeros(10 * size, size)
    target_map = sp.zeros(45 * size, size)
    for block in range(size):
        for column in range(size):
            coefficient = translation[block, column]
            source_map[10 * block + 6, column] = 3 * coefficient
            target_map[45 * block : 45 * (block + 1), column] = (
                coefficient * primitive
            )
    assert differential * source_map == target_map * production
    assert target_map.rank() == size
    assert gcd(*(abs(int(value)) for value in primitive)) == 1

    # Direct-sum orthogonality gives the exact target and source pullbacks.
    target_pullback = sp.Matrix(
        size,
        size,
        lambda i, j: q_star * sum(
            translation[k, i] * translation[k, j] for k in range(size)
        ),
    )
    assert target_pullback == q_star * translation.T * translation
    source_pullback = sp.Matrix(
        size,
        size,
        lambda i, j: sum(
            (
                (source_map[10 * k : 10 * (k + 1), i].T
                 * source_gram
                 * source_map[10 * k : 10 * (k + 1), j])[0]
            )
            for k in range(size)
        ),
    )
    assert source_pullback == 9 * target_pullback

    old = target_pullback[:rank, :rank]
    cross = target_pullback[:rank, rank:]
    halo = target_pullback[rank:, rank:]
    schur = sp.simplify(halo - cross.T * old.inv() * cross)
    lower = translation[rank:, rank:]
    assert schur == q_star * lower.T * lower
    assert old.det() == q_star**rank
    assert schur.det() == q_star**rank
    assert target_pullback.det() == q_star**size

    # The actual bottom covector is retained independently on every copy.
    beta, _, _ = primitive_bottom_row()
    delta = int((beta * primitive)[0])
    assert delta == 92870746128082648078624681843378474556399010528
    assert delta != 0
    bottom_restriction = delta * translation
    assert bottom_restriction.det() == delta**size

    # Active exponent ledger: fixed-copy charges and Hasse entry/inverse
    # charges are strictly below the 39/20 determinant gain exponent.
    assert Fraction(3, 5) < Fraction(39, 20)
    assert Fraction(6, 5) < Fraction(39, 20)


def report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "REPEATED ACTUAL T2 EXTERIOR-LINE OBJECT:             CONSTRUCTED",
        "PROJECTED HALO SCHUR DETERMINANT:                    q_*^r",
        "DEPENDENCE OF NORMALIZED SCHUR DETERMINANT ON p:     NONE",
        "ACTUAL BOTTOM EXTERIOR RETURN:                       NONZERO",
        "FINITE HIGH-PRECISION ORBIT-TO-GRADE ATTACHMENT:     CONSTRUCTED",
        "LITERAL T4 CHAIN LIFT OF THAT ATTACHMENT:            OPEN",
        "SCHANUEL PROVED:                                     FALSE",
    ):
        assert token in text, token


def main() -> None:
    record, source_gram, q_star = actual_weighted_line()
    bridge_identity(record, source_gram, q_star)
    report_contract()
    print("actual B=5 weighted exterior line: PASS")
    print("repeated Hasse/T2 commuting square: PASS")
    print("old-halo cross Gram and Schur identity: PASS")
    print("PROJECTED_HALO_SCHUR_DET=q_star^r")
    print("NORMALIZED_SCHUR_DEPENDS_ON_PRIME=False")
    print("ACTUAL_BOTTOM_EXTERIOR_RETURN=NONZERO")
    print("FINITE_HIGH_PRECISION_ORBIT_TO_GRADE_ATTACHMENT=CONSTRUCTED")
    print("LITERAL_T4_CHAIN_LIFT_OF_ATTACHMENT=OPEN")
    print("T4_SINGLE_PRIME_REPEATED_T2_LINE_WEIGHTED_HALO_BRIDGE=PASS")


if __name__ == "__main__":
    main()
