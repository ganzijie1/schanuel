#!/usr/bin/env python3
"""Check the rank-H relative-Rees Schur/Hasse interface."""

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_sixterm_labelled_relative_rees_returned_cylinder import (
    D as RESIDUE_DEGREE,
    derivative_operator,
)


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "T4-SIXTERM-RANKR-RELATIVE-REES-SCHUR-HASSE-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def cylinder_rows(returned: sp.Matrix, selector: sp.Matrix):
    q_rank, relative_rank = returned.shape
    boundary = sp.Matrix.vstack(-returned, sp.eye(relative_rank))
    constraints = boundary.T
    quotient = sp.Matrix.hstack(sp.eye(q_rank), returned)
    hasse = selector * quotient
    return boundary, constraints, quotient, hasse


def check_model(returned: sp.Matrix, selector: sp.Matrix) -> None:
    q_rank, relative_rank = returned.shape
    rank = selector.rows
    boundary, constraints, quotient, hasse = cylinder_rows(returned, selector)

    assert selector * selector.T == sp.eye(rank)
    assert constraints.rank() == relative_rank
    assert hasse.rank() == rank
    assert hasse * boundary == sp.zeros(rank, relative_rank)
    assert hasse * constraints.T == sp.zeros(rank, relative_rank)
    assert quotient * boundary == sp.zeros(q_rank, relative_rank)

    naive = sp.Matrix.hstack(selector, sp.zeros(rank, relative_rank))
    if selector * returned != sp.zeros(rank, relative_rank):
        assert naive * boundary != sp.zeros(rank, relative_rank)

    projection = (
        sp.eye(q_rank + relative_rank)
        - constraints.T
        * (constraints * constraints.T).inv()
        * constraints
    )
    schur = sp.simplify(hasse * projection * hasse.T)
    quotient_gram = selector * (
        sp.eye(q_rank) + returned * returned.T
    ) * selector.T
    expected = sp.eye(rank) + (selector * returned) * (selector * returned).T
    assert schur == hasse * hasse.T == quotient_gram == expected
    assert all(value > 0 for value in schur.cholesky().diagonal())
    assert schur.det() >= 1

    assert smith_factors(boundary) == (1,) * relative_rank
    assert smith_factors(constraints) == (1,) * relative_rank
    assert smith_factors(hasse) == (1,) * rank

    # The explicit chart consists of all private collars and the Q_H
    # coordinate columns selected by L.
    selected_q = []
    for row in range(rank):
        positions = [column for column in range(q_rank) if selector[row, column] == 1]
        assert len(positions) == 1
        selected_q.append(positions[0])
    chart = selected_q + list(range(q_rank, q_rank + relative_rank))
    stacked = constraints.col_join(hasse)
    chart_matrix = stacked[:, chart]
    assert chart_matrix.rows == chart_matrix.cols
    assert abs(int(chart_matrix.det())) == int(schur.det())
    assert chart_matrix.det() != 0

    # Cauchy--Binet Schur determinant identity on these literal rows.
    assert sp.factor((stacked * stacked.T).det()) == sp.factor(
        (constraints * constraints.T).det() * schur.det()
    )

    # A disjoint actual bulk block leaves the top quotient Gram unchanged.
    bulk = sp.Matrix([[1, 2, 0], [0, 1, 1]])
    total_constraints = sp.diag(bulk, constraints)
    total_hasse = sp.Matrix.hstack(sp.zeros(rank, bulk.cols), hasse)
    total_projection = (
        sp.eye(total_constraints.cols)
        - total_constraints.T
        * (total_constraints * total_constraints.T).inv()
        * total_constraints
    )
    assert sp.simplify(total_hasse * total_projection * total_hasse.T) == schur


def check_linear_normal_model() -> None:
    for height in range(1, 9):
        returned = sp.zeros(height, height - 1)
        for a in range(1, height):
            returned[a - 1, a - 1] = a
        selector = sp.eye(height)
        check_model(returned, selector)
        _boundary, _constraints, _quotient, hasse = cylinder_rows(returned, selector)
        gram = hasse * hasse.T
        expected = sp.prod(1 + a * a for a in range(1, height))
        assert gram.det() == expected
        assert gram.det() >= sp.factorial(height - 1) ** 2


def check_monic_residue_mixing() -> None:
    for height in range(2, 7):
        _actual, _layer, full_returned = derivative_operator(height)
        returned = full_returned[:, RESIDUE_DEGREE:]
        selector = sp.zeros(height, RESIDUE_DEGREE * height)
        for layer in range(height):
            selector[layer, RESIDUE_DEGREE * layer] = 1
        check_model(returned, selector)


def check_raw_flag_factorial_boundary() -> None:
    for height in range(1, 10):
        ordinary = sp.diag(*[sp.factorial(a) for a in range(height)])
        hasse = sp.eye(height)
        assert ordinary.det() == sp.prod(sp.factorial(a) for a in range(height))
        assert hasse.det() == 1
        if height >= 3:
            assert ordinary.det() != 1
            assert smith_factors(ordinary) != (1,) * height
        assert smith_factors(hasse) == (1,) * height


def check_audit_anchors() -> None:
    text = AUDIT.read_text(encoding="utf-8")
    anchors = (
        "ACTUAL_RETURNED_CONSTRAINT_ROWS_B:                 CONSTRUCTED",
        "ACTUAL_VECTOR_HASSE_COCYCLE_ROWS_C:                CONSTRUCTED",
        "FULL_TOP_EXTERIOR_RANK:                            H=h+1",
        "NAIVE_HASSE_ROWS_KILL_RETURNED_BOUNDARY:           FALSE",
        "COLLAR_CORRECTED_HASSE_ROWS_KILL_BOUNDARY:         TRUE",
        "SCHUR_EQUALS_RELATIVE_REES_QUOTIENT_GRAM:          PROVED_EXACT",
        "RELATIVE_REES_QUOTIENT_GRAM_LOWER_BOUND:           G_REES>=I_H",
        "EXPLICIT_ACTUAL_CHART_INTEGER:                     E_J=det_G_REES>=1",
        "RETURNED_PRIVATE_COLLARS_ARE_IN_B:                 TRUE",
        "RANK_ONE_A_N_DESCENT_USED:                         FALSE",
        "RAW_TO_REES_ALGEBRAIC_HASSE_SQUARE:                COMMUTES_EXTERNAL_ARROW",
        "RAW_THETA_IDENTITY_MINOR_WITH_ORDINARY_D:           FALSE_FACTORIAL_DIAGONAL",
        "RAW_THETA_IDENTITY_MINOR_WITH_INTEGRAL_HASSE_D:     TRUE",
        "CURRENT_RAW_AUGMENTATION_CHECKER_PROVES_OPERATOR_IDENTITY: FALSE",
        "SAME_COLUMNS_ANALYTIC_ORDINARY_EVALUATION_IDENTITY: PROVED",
        "SAME_COLUMNS_ANALYTIC_DIVIDED_EVALUATION_INTEGRAL: FALSE_H_GE_3",
        "RAW_COLLAR_WRONSKIAN_DETERMINANT:                  det_G_REES_times_det_W",
        "COEFFICIENT_BASE_TO_TSYM_TATE_SAME_SECTION:        OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
        "C A_ext=L Theta_H",
        "E_J=abs(det([B;C]_J))=det G_Rees>=1",
    )
    for anchor in anchors:
        assert anchor in text, anchor


def main() -> None:
    check_linear_normal_model()
    check_monic_residue_mixing()
    check_raw_flag_factorial_boundary()
    check_audit_anchors()
    print("actual B=[-R^T,I] and C=[L,LR]: constructed")
    print("C*P_ker(B)*C^T = I+(LR)(LR)^T >= I: exact")
    print("explicit rank-H chart integer = det quotient Gram")
    print("rank-one a_N descent: not used")
    print("same-columns ordinary Roy lift: exact; divided integral lift: false")
    print("raw collar determinant: det(G_Rees)*det(Wronskian)")
    print("coefficient-base to TSym Tate same section: open")
    print("T4_SIXTERM_RANKR_RELATIVE_REES_SCHUR_HASSE: PASS")


if __name__ == "__main__":
    main()
