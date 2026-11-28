#!/usr/bin/env python3
"""Exact low-memory checks for the literal conditional-Schur audit."""

from itertools import combinations
from pathlib import Path

import sympy as sp

from check_t4_cross_h_boundary_cancellation import split_evaluation_matrices


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ROY-LITERAL-CONDITIONAL-SCHUR-STRUCTURE-AUDIT.md"


def sign_census(matrix: sp.Matrix) -> tuple[int, int, int]:
    values = [
        matrix[:, columns].det()
        for columns in combinations(range(matrix.cols), matrix.rows)
    ]
    positive = sum(1 for value in values if value > 0)
    negative = sum(1 for value in values if value < 0)
    return positive, negative, len(values) - positive - negative


def maximal_minors_reorientable(matrix: sp.Matrix) -> bool:
    """Can column signs make all nonzero maximal minors have one sign?"""

    variable_count = matrix.cols + 1  # column signs and one global sign
    augmented: list[list[int]] = []
    for columns in combinations(range(matrix.cols), matrix.rows):
        determinant = matrix[:, columns].det()
        if determinant == 0:
            continue
        equation = [0] * (variable_count + 1)
        for column in columns:
            equation[column] = 1
        equation[matrix.cols] = 1
        equation[-1] = 1 if determinant < 0 else 0
        augmented.append(equation)

    pivot_row = 0
    for column in range(variable_count):
        pivot = next(
            (row for row in range(pivot_row, len(augmented)) if augmented[row][column]),
            None,
        )
        if pivot is None:
            continue
        augmented[pivot_row], augmented[pivot] = augmented[pivot], augmented[pivot_row]
        for row in range(len(augmented)):
            if row != pivot_row and augmented[row][column]:
                augmented[row] = [
                    left ^ right
                    for left, right in zip(augmented[row], augmented[pivot_row])
                ]
        pivot_row += 1

    return not any(
        not any(equation[:-1]) and equation[-1] for equation in augmented
    )


def is_toeplitz(matrix: sp.Matrix) -> bool:
    return all(
        matrix[row, column] == matrix[row - 1, column - 1]
        for row in range(1, matrix.rows)
        for column in range(1, matrix.cols)
    )


def is_hankel(matrix: sp.Matrix) -> bool:
    return all(
        matrix[row, column] == matrix[row - 1, column + 1]
        for row in range(1, matrix.rows)
        for column in range(matrix.cols - 1)
    )


def literal_rank_three_packet() -> tuple[sp.Matrix, sp.Matrix]:
    rank = 3
    nodes = [11, 13, 17]
    clean, boundary = split_evaluation_matrices(3, 3, 7, nodes)
    selected = [rank * len(nodes) + index for index in range(rank)]
    return boundary[selected, :], clean[selected, :]


def check_literal_structure() -> None:
    boundary, clean = literal_rank_three_packet()
    stacked = boundary.col_join(clean)
    assert clean.shape == boundary.shape == (3, 9)
    assert stacked.rank() == 6

    assert sign_census(clean) == (80, 4, 0)
    assert sign_census(boundary) == (24, 31, 29)
    assert sign_census(stacked) == (40, 43, 1)
    assert not maximal_minors_reorientable(clean)
    assert not maximal_minors_reorientable(boundary)
    assert not maximal_minors_reorientable(stacked)

    assert all(clean[:, column] != sp.zeros(3, 1) for column in range(clean.cols))
    assert all(
        boundary[:, column] != sp.zeros(3, 1) for column in range(boundary.cols)
    )

    sigma_boundary = boundary * boundary.T
    sigma_clean = clean * clean.T
    cross = boundary * clean.T
    conditional = sp.simplify(
        sigma_clean - cross.T * sigma_boundary.inv() * cross
    )
    correlation_defect = sp.eye(3) - sigma_clean.inv() * cross.T * sigma_boundary.inv() * cross
    assert sp.factor(conditional.det()) == sp.factor(
        sigma_clean.det() * correlation_defect.det()
    )
    assert conditional.det() > 0
    assert not is_toeplitz(conditional)
    assert not is_hankel(conditional)

    shift = sp.zeros(3)
    shift[1, 0] = shift[2, 1] = 1
    assert (conditional - shift * conditional * shift.T).rank() == 3
    assert (conditional.inv() - shift * conditional.inv() * shift.T).rank() == 3


def check_graph_triangular_cancellation() -> None:
    height = sp.symbols("H", integer=True, positive=True)
    rank = 2
    identity = sp.eye(rank)
    zero = sp.zeros(rank)
    boundary = identity.row_join(height * identity)
    clean_cancel = zero.row_join(identity)
    clean_large = identity.row_join(zero)

    cancel_stack = boundary.col_join(clean_cancel)
    large_stack = boundary.col_join(clean_large)
    assert sp.factor(cancel_stack.det()) == 1
    assert sp.factor(large_stack.det()) == height**rank

    # General graph block: the off-diagonal shear does not enter det.
    A0 = sp.Matrix([[1, 1], [0, 1]])
    A1 = sp.Matrix([[height, 2 * height], [3 * height, -height]])
    B1 = sp.Matrix([[2, 1], [1, 1]])
    graph = A0.row_join(A1).col_join(zero.row_join(B1))
    assert sp.factor(graph.det()) == A0.det() * B1.det()


def check_status_anchors() -> None:
    b5 = (ROOT / "T4-B5-SHEARED-EXTENSION-DIRECTION-ABSORPTION-AUDIT.md").read_text(
        encoding="utf-8"
    )
    shear = (ROOT / "T2-CONTROLLED-INTEGER-SHEAR-SELECTOR-AUDIT.md").read_text(
        encoding="utf-8"
    )
    global_gram = (ROOT / "T4-ACTUAL-GLOBAL-T2-WEIGHTED-GRAM-CONDITION-AUDIT.md").read_text(
        encoding="utf-8"
    )
    assert "FIXED_PACKET_LABEL_PRESERVING_CHAIN_DIAGRAM: CONSTRUCTED" in b5
    assert "SHEARED_ACTUAL_WEIGHTED_GRAM: POSITIVE_DEFINITE" in b5
    assert "B14_CONTROLLED_SHEAR_PRIMITIVE_COUNT: 0" in shear
    assert "ACTUAL GLOBAL G_T2,N,p                              NOT TYPED" in global_gram

    report = REPORT.read_text(encoding="utf-8")
    for marker in (
        "CANONICAL_CORRELATION_SCHUR_FACTOR:                  PROVED",
        "GRAPH_TRIANGULAR_MIXED_DETERMINANT_CANCELLATION:     PROVED",
        "DIAGONALLY_REORIENTED_TOTAL_POSITIVITY_AT_R_EQ_3:    FALSE_ACTUAL",
        "CONDITIONAL_GRAM_TOEPLITZ_OR_HANKEL_AT_R_EQ_3:       FALSE_ACTUAL",
        "B5_REWRITTEN_LABELLED_WEIGHTED_BRIDGE:               CONSTRUCTED_FIXED_PACKET",
        "BOUNDED_ONE_SHEAR_ALL_B_EXTENSION:                   REFUTED_AT_B_EQ_14",
        "GROWING_LABELLED_WEIGHTED_T2_GRAM_BRIDGE:            OPEN",
        "SAME_OBJECT_CONDITIONAL_SCHUR_SUBCRITICAL_BOUND:     OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert marker in report, marker


def main() -> None:
    check_literal_structure()
    check_graph_triangular_cancellation()
    check_status_anchors()
    print("T4_ROY_LITERAL_CONDITIONAL_SCHUR_STRUCTURE=PASS")
    print("RANK3_MAXIMAL_MINOR_REORIENTATION=IMPOSSIBLE")
    print("RANK3_CONDITIONAL_GRAM_TOEPLITZ_HANKEL=FALSE")
    print("CANONICAL_CORRELATION_FACTOR=EXACT")
    print("GRAPH_TRIANGULAR_SHEAR_CANCELLATION=EXACT")
    print("B5_LABELLED_WEIGHTED_BRIDGE=CONSTRUCTED_FIXED_PACKET")
    print("BOUNDED_ONE_SHEAR_ALL_B_EXTENSION=REFUTED_AT_B14")
    print("GROWING_LABELLED_WEIGHTED_T2_GRAM_BRIDGE=OPEN")


if __name__ == "__main__":
    main()
