#!/usr/bin/env python3
"""Audit adjacent quotients of the corrected growing Gamma carrier."""

from __future__ import annotations

from itertools import product
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_gamma_homotopy_corrected_production_transfer import corrected_transfer
from check_t4_label_local_gamma_primitive_cone import data


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-GAMMA-ADJACENT-QUOTIENT-ARITHMETIC-AUDIT.md"

EXPECTED = sp.Matrix(
    [
        [1, 0, 1, 0, 0, 0],
        [1, 1, 2, 2, 2, 0],
        [0, 0, 1, 0, 0, 0],
        [0, 0, 2, 2, 2, 1],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 1, 0],
    ]
)


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    if min(matrix.shape) == 0:
        return ()
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def selector(rows: list[int], size: int) -> sp.Matrix:
    result = sp.zeros(len(rows), size)
    for index, row in enumerate(rows):
        result[index, row] = 1
    return result


def quotient_data(q: int):
    old, new, _j0, j1, _h, _simple, s0 = corrected_transfer(q)

    # Degree one: old production sources use their literal rows; the old
    # collar uses the unit pivot (q+1,0,1) in the new layer.
    piv1 = [new[2].index(label) for label in old[2]]
    piv1.append(new[2].index((q + 1, 0, 1)))
    comp1 = [row for row in range(new[0].cols) if row not in piv1]
    ep1, ec1 = selector(piv1, new[0].cols), selector(comp1, new[0].cols)
    assert ep1 * j1 == sp.eye(j1.cols)
    quotient1 = ec1 - (ec1 * j1) * ep1
    section1 = ec1.T

    # Degree zero: continue every non-top old row literally and pivot each
    # old top column on the corresponding new top row.
    piv0: list[int] = []
    old_target_count, new_target_count = len(old[1]), len(new[1])
    old_picks, new_picks = data(q)[5], data(q + 1)[5]
    for row in range(old[0].rows):
        if row < old_target_count:
            label = old[1][row]
            if label in ((q + 1, 0, 0), (q + 1, 1, 0)):
                piv0.append(new[1].index((q + 2, label[1], 0)))
            else:
                piv0.append(new[1].index(label))
        else:
            label = old_picks[row - old_target_count]
            piv0.append(new_target_count + new_picks.index(label))
    comp0 = [row for row in range(new[0].rows) if row not in piv0]
    ep0, ec0 = selector(piv0, new[0].rows), selector(comp0, new[0].rows)
    assert ep0 * s0 == sp.eye(s0.cols)
    quotient0 = ec0 - (ec0 * s0) * ep0

    quotient_d = quotient0 * new[0] * section1
    section0 = new[0] * section1 * quotient_d.inv()

    labels1 = [
        new[2][row] if row < len(new[2]) else ("collar", q + 1)
        for row in comp1
    ]
    labels0 = [
        new[1][row]
        if row < len(new[1])
        else ("gamma", new_picks[row - len(new[1])])
        for row in comp0
    ]
    return (
        old,
        new,
        s0,
        j1,
        quotient0,
        quotient1,
        section0,
        section1,
        quotient_d,
        labels0,
        labels1,
    )


def check_constant_quotient_and_integral_splitting() -> None:
    expected_labels1_tail = (0, 2), (1, 0), (1, 1), (1, 2)
    for q in range(13):
        old, new, s0, s1, q0, q1, section0, section1, quotient_d, labels0, labels1 = quotient_data(q)
        assert quotient_d == EXPECTED
        assert quotient_d.det() == 1
        assert smith_factors(quotient_d) == (1,) * 6
        assert max(abs(int(value)) for value in quotient_d.inv()) == 2
        assert q0 * s0 == sp.zeros(6, s0.cols)
        assert q1 * s1 == sp.zeros(6, s1.cols)
        assert q0 * new[0] == quotient_d * q1
        assert q0 * section0 == sp.eye(6)
        assert q1 * section1 == sp.eye(6)
        assert new[0] * section1 == section0 * quotient_d

        basis0 = s0.row_join(section0)
        basis1 = s1.row_join(section1)
        assert abs(int(basis0.det())) == 1
        assert abs(int(basis1.det())) == 1
        split_d = basis0.inv() * new[0] * basis1
        assert split_d == sp.diag(old[0], quotient_d)

        assert labels1[0] == (q + 1, 0, 0)
        assert tuple(label[1:] for label in labels1[1:5]) == expected_labels1_tail
        assert labels1[-1] == ("collar", q + 1)
        assert labels0[:2] == [(q + 1, 0, 0), (q + 1, 1, 0)]
        assert labels0[2:4] == [(q + 2, 0, 1), (q + 2, 1, 1)]


def hasse_translation(level: int, parameter: int) -> sp.Matrix:
    result = sp.zeros(level + 1)
    for row in range(level + 1):
        for column in range(row + 1):
            result[row, column] = sp.binomial(row, column) * parameter ** (row - column)
    return result


def check_hasse_jet_and_integral_connections() -> None:
    for level in range(7):
        jet_d = sp.diag(*([EXPECTED] * (level + 1)))
        assert abs(int(jet_d.det())) == 1
        assert smith_factors(jet_d) == (1,) * jet_d.rows

        # Independent integral Hasse changes on source and target remain
        # unimodular; lower connection blocks cannot create Smith torsion.
        target_change = sp.kronecker_product(hasse_translation(level, 2), sp.eye(6))
        source_change = sp.kronecker_product(hasse_translation(level, 3), sp.eye(6))
        connected = target_change * jet_d * source_change.inv()
        assert all(value.q == 1 for value in connected)
        assert abs(int(connected.det())) == 1
        assert smith_factors(connected) == (1,) * connected.rows


def check_coordinate_filtered_pieces() -> None:
    # Exhaust every two-step coordinate filtration for which EXPECTED is a
    # filtered differential.  Transient free homology can occur on Gr, but
    # no graded map has a nonunit Smith factor.
    checked = 0
    for source_mask, target_mask in product(range(64), repeat=2):
        source = [i for i in range(6) if source_mask & (1 << i)]
        source_c = [i for i in range(6) if i not in source]
        target = [i for i in range(6) if target_mask & (1 << i)]
        target_c = [i for i in range(6) if i not in target]
        if EXPECTED.extract(target_c, source) != sp.zeros(len(target_c), len(source)):
            continue
        checked += 1
        lower = smith_factors(EXPECTED.extract(target, source))
        upper = smith_factors(EXPECTED.extract(target_c, source_c))
        assert all(factor == 1 for factor in lower + upper)
    assert checked == 384


def check_frobenius_bockstein_and_saturation_ledger() -> None:
    inverse = EXPECTED.inv()
    assert all(value.q == 1 for value in inverse)
    for prime in (2, 3, 5, 7, 11, 13):
        assert int(EXPECTED.det()) % prime != 0
        # An artificial p diagonal has exactly its own saturation/return cost.
        artificial = prime * sp.eye(6)
        assert smith_factors(artificial) == (prime,) * 6
        assert artificial.inv() == sp.Rational(1, prime) * sp.eye(6)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "ADJACENT_QUOTIENT_CHAIN_RANKS: (6,6)",
        "ADJACENT_QUOTIENT_DIFFERENTIAL_DETERMINANT: 1",
        "ADJACENT_QUOTIENT_SMITH: (1,1,1,1,1,1)",
        "ADJACENT_QUOTIENT_HOMOLOGY: ZERO",
        "ADJACENT_LAYER_CHAIN_SPLITTING: INTEGRAL",
        "STANDARD_LAYER_FILTERED_TORSION: NONE",
        "HASSE_JET_PROLONGATION_SMITH: ALL_UNITS",
        "COORDINATE_TWO_STEP_FILTERED_NONUNIT_SMITH: NONE",
        "LOCAL_BOCKSTEIN_AT_EVERY_PRIME: ZERO",
        "GRADE_FROBENIUS_ON_ADJACENT_LAYER: NOT_AN_ENDOMORPHISM",
        "WITT_OR_NYGAARD_POST_SATURATION_GAIN: ZERO_OR_NOT_TYPED",
        "MINIMUM_POSITIVE_ARITHMETIC_LAYER_CANDIDATE: NOT_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_constant_quotient_and_integral_splitting()
    check_hasse_jet_and_integral_connections()
    check_coordinate_filtered_pieces()
    check_frobenius_bockstein_and_saturation_ledger()
    check_report_contract()
    print("adjacent quotient: fixed 6x6 unimodular contractible complex")
    print("corrected growing filtration splits integrally by chain maps")
    print("Hasse/jet prolongations and integral connections: unit Smith data")
    print("384 coordinate two-step filtrations: no nonunit graded Smith factor")
    print("local Bockstein: zero at every prime")
    print("positive arithmetic layer after saturation: not constructed")
    print("T4_GAMMA_ADJACENT_QUOTIENT_ARITHMETIC: PASS")


if __name__ == "__main__":
    main()
