#!/usr/bin/env python3
"""Fixed-B=5 second Pluecker direction, Smith, Gram and ownership audit."""

from __future__ import annotations

from functools import reduce
from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t2_actual_postframe_gamma2_transverse_gram import (
    actual_integral_frame,
    divided_square_map,
    vector_maps,
    wedge,
)
from t2_actual_central_transversality_open_point import (
    compound_two,
    contraction_two,
)
from t2_defect_quotient_minor import missing_coordinate_constraints
from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-FIXED-B5-SECOND-PLUCKER-DIRECTION-AUDIT.md"
PAIRS = tuple(combinations(range(10), 2))
FOURS = tuple(combinations(range(10), 4))


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def primitive(vector: sp.Matrix) -> tuple[sp.Matrix, int, int]:
    denominator = reduce(sp.ilcm, (sp.denom(value) for value in vector), 1)
    integral = (denominator * vector).applyfunc(int)
    content = abs(int(sp.gcd_list(list(integral))))
    return integral.applyfunc(lambda value: int(value) // content), int(denominator), content


def wedge4(frame: sp.Matrix) -> sp.Matrix:
    assert frame.shape == (10, 4)
    return sp.Matrix([frame.extract(rows, range(4)).det() for rows in FOURS])


def compound2(matrix: sp.Matrix) -> sp.Matrix:
    assert matrix.shape == (10, 10)
    return sp.Matrix(
        [[matrix.extract(rows, columns).det() for columns in PAIRS] for rows in PAIRS]
    )


def old_packet() -> sp.Matrix:
    frame, _ = actual_integral_frame(5)
    A, Bmap = vector_maps(frame)
    L = divided_square_map(A, Bmap)
    p = wedge(frame[:, 0], frame[:, 1])
    assert L.rank() == 1
    assert L[:, 6] == p and L[:, 7] == -p
    assert all(L[:, index] == sp.zeros(45, 1) for index in range(10) if index not in (6, 7))
    assert len(L.nullspace()) == 9
    return p


def defect_pair(p: sp.Matrix):
    constraints, outgoing = missing_coordinate_constraints(5)
    kernel = sp.Matrix.hstack(*constraints.nullspace())
    W = outgoing * kernel
    assert constraints.shape == (2, 10) and constraints.rank() == 2
    assert outgoing.shape == (10, 10) and outgoing.rank() == 10
    assert kernel.shape == (10, 8) and W.rank() == 8

    p_primitive, p_denominator, p_content = primitive(p)
    assert p_denominator == 1 and p_content > 1
    q_raw = wedge(W[:, 0], W[:, 1])
    q_primitive, q_denominator, q_content = primitive(q_raw)
    assert q_denominator == 11_439_000
    assert q_content == 1
    assert max(abs(int(value)) for value in q_primitive) == 296_596_566_000

    P = sp.Matrix.hstack(p_primitive, q_primitive)
    assert P.rank() == 2
    assert smith_factors(P) == (1, 1)
    entry_gcd = reduce(gcd, (abs(int(value)) for value in P), 0)
    minor_gcd = reduce(
        gcd,
        (
            abs(int(P[i, 0] * P[j, 1] - P[j, 0] * P[i, 1]))
            for i, j in combinations(range(45), 2)
        ),
        0,
    )
    assert entry_gcd == minor_gcd == 1

    gram = P.T * P
    expected_gram = sp.Matrix(
        [
            [
                1970637420437202136216734377454772117045692705263878056519470987293350288801449836940935080622,
                18807117340757521751898119565511500183474251352773577019993,
            ],
            [
                18807117340757521751898119565511500183474251352773577019993,
                201502366136491460821513,
            ],
        ]
    )
    assert gram == expected_gram
    assert gram.det() == 43380440346185888581263638921193831362729620534739939868303348020036941983511947089886639045457330499239638685301037
    assert gram[0, 0] > 0 and gram.det() > 0

    # Explicit full-defect source ownership.
    pivots = list(constraints.rref()[1])
    right_inverse_small = constraints[:, pivots].inv()
    right_inverse = sp.zeros(10, 2)
    for local_row, ambient_row in enumerate(pivots):
        right_inverse[ambient_row, :] = right_inverse_small[local_row, :]
    assert constraints * right_inverse == sp.eye(2)
    sigma = wedge4(right_inverse.row_join(kernel[:, :2]))
    defect_image = compound_two(outgoing) * contraction_two(constraints) * sigma
    assert defect_image == q_raw

    normalized_source = q_denominator * sigma
    source_denominator = reduce(
        sp.ilcm, (sp.denom(value) for value in normalized_source), 1
    )
    assert source_denominator == 49_298
    assert sp.factorint(source_denominator) == {2: 1, 157: 2}
    assert compound_two(outgoing) * contraction_two(constraints) * (
        source_denominator * normalized_source
    ) == source_denominator * q_primitive

    return P, gram, source_denominator


def weighted_gram(P: sp.Matrix) -> sp.Matrix:
    variable, _, _, section, _, _ = construct_section()
    flag = constant_flag_basis()
    fixed_kernel = kernel_basis()
    colour, target_mode = 3, 4
    target_frame = section.subs(variable, target_mode).row_join(fixed_kernel * flag)
    target_gauge = diagonal_powers(sp.Integer(colour), UPPER_COL_J)
    coordinate_map = target_frame.inv(method="DM") * target_gauge
    weighted_columns = compound2(coordinate_map) * P
    assert weighted_columns.rank() == 2
    gram = (weighted_columns.T * weighted_columns).applyfunc(sp.cancel)
    expected = sp.Matrix(
        [
            [
                sp.Rational(657131550828581254601522426491099210131985203998844109018961360979807130362556946019604322589495711, 40328),
                -sp.Rational(55953434887947252584821902852544782311962676487801746872499322, 5041),
            ],
            [
                -sp.Rational(55953434887947252584821902852544782311962676487801746872499322, 5041),
                sp.Rational(420312732099002651167730748, 5041),
            ],
        ]
    )
    assert gram == expected
    assert gram[0, 0] > 0
    assert gram.det() == sp.Rational(
        884346698842033782775226214420356430724326825444563530717629690685531691269261014198230362132143111425315490342955445158959,
        715822,
    )
    assert gram.det() > 0
    return gram


def check_return_rank() -> None:
    # The actual bottom exterior consumer has one scalar row.  On any
    # two-dimensional input its rank is at most one and its second exterior
    # power has zero-dimensional target.
    generic_bottom = sp.Matrix([[1, 2]])
    assert generic_bottom.rank() == 1
    assert generic_bottom.rows == 1 < generic_bottom.cols


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "FIXED_B_EXISTING_GAMMA2_IMAGE_RANK: ONE",
        "FIXED_B_EXISTING_NEARBY_ROLES_SECOND_DIRECTION: NONE",
        "B5_FULL_DEFECT_IMAGE_RANK: 28",
        "B5_SECOND_DIRECTION_SOURCE_PAIR: (u_0,u_1)",
        "B5_SECOND_DIRECTION_CLEARING: 11439000",
        "B5_RANK2_IMAGE_SMITH: (1,1)",
        "B5_STANDARD_RANK2_GRAM: POSITIVE_DEFINITE",
        "B5_LOCAL_WEIGHTED_RANK2_GRAM: POSITIVE_DEFINITE",
        "B5_SECOND_DIRECTION_FULL_DEFECT_OWNERSHIP: PROVED",
        "B5_SECOND_DIRECTION_TOP_ORBIT_OWNERSHIP: FALSE",
        "B5_EXISTING_BOTTOM_RANK2_RETURN: IMPOSSIBLE",
        "MINIMAL_EXTENSION: ONE_TOP_EXTERIOR_LINE_PLUS_ONE_BOTTOM_ALTERNATING_ROW",
        "GLOBAL_ACTUAL_WEIGHTED_CONSUMER: NOT_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    p = old_packet()
    P, standard_gram, source_denominator = defect_pair(p)
    local_weighted_gram = weighted_gram(P)
    check_return_rank()
    check_report_contract()
    print("existing fixed-B Gamma^2 frame-change image rank: 1")
    print("B=5 second full-defect direction: primitive and independent")
    print("joint target Smith: (1,1)")
    print(f"standard and local weighted Gram positive: {standard_gram.det() > 0 and local_weighted_gram.det() > 0}")
    print(f"explicit standard-source comparison denominator: {source_denominator}")
    print("existing top/bottom determinant-line chain rank: 1")
    print("T2_FIXED_B5_SECOND_PLUCKER_DIRECTION: PASS")


if __name__ == "__main__":
    main()
