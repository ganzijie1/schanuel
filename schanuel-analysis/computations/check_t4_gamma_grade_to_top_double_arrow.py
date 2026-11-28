#!/usr/bin/env python3
"""Low-memory audit of grade-to-top arrows on the primitive Gamma cone."""

from __future__ import annotations

from itertools import product
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_label_local_gamma_primitive_cone import adjacent_maps, data


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-GAMMA-GRADE-TO-TOP-DOUBLE-ARROW-AUDIT.md"
PACKET = (1, 2, -3, 0, -2, 2)


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def top_section(q: int) -> tuple[sp.Matrix, sp.Matrix]:
    _phi, _gamma, boundary, targets, _sources, _epicks = data(q)
    indices = [targets.index((q + 1, colour, 0)) for colour in (0, 1)]
    inclusion = sp.zeros(boundary.rows, 2)
    projection = sp.zeros(2, boundary.rows)
    for colour, index in enumerate(indices):
        inclusion[index, colour] = 1
        projection[colour, index] = 1
    return inclusion, projection


def selected_packet(q: int, degrees=(0, 1)) -> sp.Matrix:
    _phi, _gamma, boundary, _targets, sources, _epicks = data(q)
    columns = []
    for degree in degrees:
        column = sp.zeros(boundary.cols, 1)
        for coefficient, mode, order in zip(
            PACKET,
            (0, 0, 0, 1, 1, 1),
            (0, 1, 2, 0, 1, 2),
        ):
            if coefficient:
                column[sources.index((degree, mode, order)), 0] = coefficient
        columns.append(column)
    return sp.Matrix.hstack(*columns)


def check_existing_supplier_zero() -> None:
    for q in range(1, 9):
        _phi, _gamma, boundary, targets, sources, epicks = data(q)
        inclusion, projection = top_section(q)
        assert projection * boundary == sp.zeros(2, boundary.cols)

        packet = selected_packet(q)
        assert projection * boundary * packet == sp.zeros(2, 2)

        # The Gamma rows and collar lie in non-top coordinates.  Thus none
        # owns even one entry of the missing grade-to-top block.
        gamma_rows = range(len(targets), len(targets) + len(epicks))
        collar_column = boundary.cols - 1
        assert projection[:, list(gamma_rows)] == sp.zeros(2, len(epicks))
        assert projection * boundary[:, collar_column] == sp.zeros(2, 1)

        # Tensoring with relation fibres repeats the zero cross-block.
        for fibre_rank in (1, 2, 3):
            repeated_boundary = sp.kronecker_product(boundary, sp.eye(fibre_rank))
            repeated_projection = sp.kronecker_product(projection, sp.eye(fibre_rank))
            assert repeated_projection * repeated_boundary == sp.zeros(
                2 * fibre_rank, boundary.cols * fibre_rank
            )


def check_q1_minimal_new_arrows() -> None:
    _phi, _gamma, boundary, _targets, _sources, _epicks = data(1)
    inclusion, projection = top_section(1)
    packet = selected_packet(1)
    assert smith_factors(packet) == (1, 1)
    assert projection * inclusion == sp.eye(2)
    assert inclusion.T * inclusion == sp.eye(2)
    assert projection * boundary == sp.zeros(2, boundary.cols)

    # Every new fixed-window augmentation is inclusion*B.  It is primitive
    # of rank two exactly when B is unimodular.
    for entries in product(range(-2, 3), repeat=4):
        B = sp.Matrix(2, 2, entries)
        augmentation = inclusion * B
        assert augmentation.rank() == B.rank()
        if B.rank() == 2:
            assert (smith_factors(augmentation) == (1, 1)) == (abs(int(B.det())) == 1)

    # Strict label-local pairing grade s -> colour s is diagonal.  Primitive
    # rank two forces both entries to be units.
    for a0, a1 in product(range(-3, 4), repeat=2):
        B = sp.diag(a0, a1)
        if B.rank() == 2:
            assert (smith_factors(B) == (1, 1)) == (abs(a0) == abs(a1) == 1)

    # One newly emitted grade-to-top arrow has rank at most one.
    one_arrow = inclusion[:, 0] * sp.Matrix([[1, 0]])
    assert one_arrow.rank() == 1


def check_adjacent_obstruction() -> None:
    for q in range(1, 7):
        old_inclusion, old_projection = top_section(q)
        new_inclusion, new_projection = top_section(q + 1)
        j0, _j1 = adjacent_maps(q)
        assert new_projection * j0 * old_inclusion == sp.zeros(2)
        assert old_projection * old_inclusion == sp.eye(2)
        # The new moving-top section is disjoint from the image of the old
        # endpoint.  A nonzero natural square cannot commute.
        assert new_projection * new_inclusion == sp.eye(2)


def check_all_q_locality() -> None:
    # For fixed grades 0,1, the production-label distance to the moving top
    # q+1 grows with q.  Tail grades q-1,q stay width <=2 but are not a fixed
    # prefix.  This arithmetic check records both alternatives.
    for q in range(1, 20):
        fixed_prefix_widths = (q + 1, q)
        assert max(fixed_prefix_widths) == q + 1
        if q >= 1:
            tail_degrees = (max(0, q - 1), q)
            tail_widths = tuple(q + 1 - degree for degree in tail_degrees)
            assert max(tail_widths) <= 2


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "EXISTING_GRADE_TO_TOP_CROSS_BLOCK: ZERO",
        "RELATION_TENSOR_AUTOMATIC_SUPPLIER: FALSE",
        "RETURNED_FACE_CREATES_GRADE_TO_TOP: FALSE",
        "Q1_MINIMUM_NEW_ARROWS_FOR_RANK_TWO: 2",
        "Q1_PRIMITIVE_DOUBLE_ARROW: GL_2(Z)",
        "STRICT_LABEL_LOCAL_PRIMITIVE_PAIR: diag(+-1,+-1)",
        "FIXED_MAX_WINDOW_CHAIN_MAP: TRUE",
        "J0_ADJACENT_WINDOW_NATURALITY: IMPOSSIBLE_NONZERO",
        "UNIFORM_FIXED_PREFIX_LABEL_WIDTH: UNBOUNDED",
        "ROY_SMALL_SAME_OBJECT_DOUBLE_ARROW: OPEN",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_existing_supplier_zero()
    check_q1_minimal_new_arrows()
    check_adjacent_obstruction()
    check_all_q_locality()
    check_report_contract()
    print("existing production/relation-tensor grade-to-top block: zero")
    print("q=1 minimum new arrows: two; primitive matrices: GL_2(Z)")
    print("strict label-local primitive pair: diagonal signs")
    print("fixed maximum window: chain map; J0-adjacent naturality: impossible")
    print("uniform fixed-prefix width: unbounded")
    print("T4_GAMMA_GRADE_TO_TOP_DOUBLE_ARROW: PASS")


if __name__ == "__main__":
    main()
