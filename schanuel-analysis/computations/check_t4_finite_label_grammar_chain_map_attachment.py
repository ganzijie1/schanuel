"""Tiny exact checks for the finite label-grammar attachment criterion."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FINITE-LABEL-GRAMMAR-CHAIN-MAP-ATTACHMENT-CRITERION.md"


def smith_factors(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def row_attachment_exists(
    boundary: sp.Matrix,
    inclusion: sp.Matrix,
    raw_rows: sp.Matrix,
    desired: sp.Matrix,
) -> bool:
    system = (raw_rows * boundary).row_join(raw_rows * inclusion)
    target = sp.zeros(desired.rows, boundary.cols).row_join(desired)
    return system.rank() == system.col_join(target).rank()


def check_masked_chain_map_membership() -> None:
    # The required image v=(2,3) has a lift through the full actual boundary.
    actual_boundary = sp.diag(2, 3)
    relation_boundary = sp.Matrix([2, 3])
    target_degree_zero = sp.eye(2)
    required = target_degree_zero * relation_boundary
    lift = sp.Matrix([1, 1])
    assert actual_boundary * lift == required

    # A grammar allowing only the first actual source label emits (2,0), so
    # the same chain map is impossible under that mask.
    masked_boundary = actual_boundary[:, :1]
    assert masked_boundary.row_join(required).rank() > masked_boundary.rank()


def check_current_raw_cocycle_criterion() -> None:
    # First Hasse block of V-U^2 at (3,9).
    boundary = sp.Matrix([[0, 0], [-6, 0]])
    inclusion = sp.eye(2)

    value_row = sp.Matrix([[1, 0]])
    assert row_attachment_exists(boundary, inclusion, value_row, value_row)

    positive_row = sp.Matrix([[0, 1]])
    assert not row_attachment_exists(
        boundary, inclusion, positive_row, positive_row
    )

    # Adding unrelated raw rows cannot help unless their combination both
    # kills the boundary and has the prescribed restriction.
    raw_rows = sp.Matrix([[1, 0], [1, 1]])
    assert not row_attachment_exists(
        boundary, inclusion, raw_rows, positive_row
    )


def check_droc_raw_span_and_owner() -> None:
    # A split owner example with a nonzero relation defect of content two.
    boundary = sp.Matrix([[2], [0]])
    owner = sp.Matrix([0, 1])
    desired = sp.Matrix([[1, 1]])
    raw_rows = desired.copy()
    coefficient = sp.Matrix([[1]])
    assert coefficient * raw_rows == desired
    assert desired * owner == sp.ones(1, 1)

    defect = desired * boundary
    content = 2
    primitive_defect = defect.applyfunc(lambda value: int(value) // content)
    bezout = sp.Matrix([[-1]])
    assert primitive_defect * bezout == -sp.ones(1, 1)

    new_column = content * owner + boundary * bezout
    extended = boundary.row_join(new_column).col_join(
        (-primitive_defect).row_join(sp.zeros(1, 1))
    )
    epsilon = desired.row_join(sp.Matrix([[content]]))
    assert epsilon * extended == sp.zeros(1, extended.cols)

    owner_extended = owner.col_join(sp.zeros(1, 1))
    assert epsilon * owner_extended == sp.ones(1, 1)
    literal_inclusion = sp.zeros(3, 2)
    literal_inclusion[:2, :] = sp.eye(2)
    assert epsilon * literal_inclusion == coefficient * raw_rows

    # lambda=(0,1) splits the owner and kills the old boundary.
    owner_split = sp.Matrix([[0, 1]])
    assert owner_split * boundary == sp.zeros(1, boundary.cols)
    assert owner_split * owner == sp.ones(1, 1)
    assert smith_factors(boundary) == (2,)
    assert smith_factors(extended) == (1, 2)

    # DROC cannot create a missing analytic restriction: this desired row is
    # not in the row span of the displayed raw family.
    insufficient_raw = sp.Matrix([[1, 0]])
    assert insufficient_raw.rank() < insufficient_raw.col_join(desired).rank()


def check_block_droc() -> None:
    # Two split owners followed by a two-dimensional relation target.
    boundary = sp.zeros(4, 2)
    boundary[2:, :] = sp.diag(2, 4)
    owners = sp.zeros(4, 2)
    owners[:2, :] = sp.eye(2)
    eta = sp.eye(2)
    rows = sp.eye(2).row_join(eta)
    assert rows * owners == sp.eye(2)

    defect_content = sp.diag(2, 4)
    primitive_defect = sp.eye(2)
    bezout = -sp.eye(2)
    assert rows * boundary == defect_content * primitive_defect
    assert primitive_defect * bezout == -sp.eye(2)

    new_columns = owners * defect_content + boundary * bezout
    extended = boundary.row_join(new_columns).col_join(
        (-primitive_defect).row_join(sp.zeros(2, 2))
    )
    epsilon = rows.row_join(defect_content)
    assert epsilon * extended == sp.zeros(2, 4)
    assert epsilon * owners.col_join(sp.zeros(2, 2)) == sp.eye(2)

    owner_split = sp.zeros(2, 4)
    owner_split[:, :2] = sp.eye(2)
    assert owner_split * boundary == sp.zeros(2, 2)
    assert owner_split * owners == sp.eye(2)
    assert smith_factors(boundary) == (2, 4)
    assert smith_factors(extended) == (1, 1, 2, 4)


def require_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "FINITE_LINEAR_GRAMMAR_CHAIN_MAP_CRITERION:            NECESSARY_AND_SUFFICIENT",
        "CURRENT_GRAMMAR_RAW_COCYCLE_ROW_LATTICE_CRITERION:    NECESSARY_AND_SUFFICIENT",
        "DROC_RAW_SPAN_ATTACHMENT_SUBTHEOREM:                  PROVED",
        "BLOCK_DROC_PRIMITIVE_DEFECT_LATTICE_THEOREM:          PROVED",
        "RAW_ROWS_INDIVIDUALLY_COCYCLES_REQUIRED_WITH_DROC:    FALSE",
        "INTEGRAL_OWNER_SPLIT_PRESERVES_SMITH_OWNER:           PROVED",
        "CURRENT_ACTUAL_GRAMMAR_ALREADY_HAS_DROC_LABELS:       FALSE",
        "UNIFORM_SUBCRITICAL_RAW_EXPANSION_FOR_EVERY_RELATION: OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    require_markers()
    check_masked_chain_map_membership()
    check_current_raw_cocycle_criterion()
    check_droc_raw_span_and_owner()
    check_block_droc()
    print("PASS: finite label grammar and chain-map attachment criterion")


if __name__ == "__main__":
    main()
