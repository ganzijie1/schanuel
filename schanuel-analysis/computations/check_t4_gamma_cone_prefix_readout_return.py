#!/usr/bin/env python3
"""Audit prefix evaluation and minimal readouts on the Gamma-cone endpoint."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_label_local_gamma_primitive_cone import adjacent_maps, data


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-GAMMA-CONE-PREFIX-READOUT-RETURN-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    ]


def endpoint_readouts(q: int):
    _phi, _gamma, boundary, targets, _sources, epicks = data(q)
    top = [targets.index((q + 1, colour, 0)) for colour in (0, 1)]
    pi0 = sp.zeros(1, boundary.rows)
    pi1 = sp.zeros(1, boundary.rows)
    pi0[0, top[0]] = 1
    pi1[0, top[1]] = 1

    raw = sp.zeros(1, boundary.rows)
    for index, (degree, colour, jet) in enumerate(targets):
        if (colour, jet) == (0, 0):
            raw[0, index] = 3**degree

    non_top = [row for row in range(boundary.rows) if row not in top]
    square = boundary.extract(non_top, range(boundary.cols))
    inverse = square.inv()
    left_inverse = sp.zeros(boundary.cols, boundary.rows)
    for column, row in enumerate(non_top):
        left_inverse[:, row] = inverse[:, column]
    quotient_projection = sp.eye(boundary.rows) - boundary * left_inverse
    return (
        boundary,
        targets,
        epicks,
        pi0,
        pi1,
        raw,
        left_inverse,
        quotient_projection,
        int(square.det()),
    )


def check_fixed_endpoint_descent() -> None:
    inverse_maxima = []
    for q in range(9):
        (
            boundary,
            targets,
            epicks,
            pi0,
            pi1,
            raw,
            left_inverse,
            quotient_projection,
            determinant,
        ) = endpoint_readouts(q)
        assert abs(determinant) == 1
        assert left_inverse * boundary == sp.eye(boundary.cols)
        assert quotient_projection * boundary == sp.zeros(boundary.rows, boundary.cols)
        assert quotient_projection**2 == quotient_projection
        assert pi0 * boundary == sp.zeros(1, boundary.cols)
        assert pi1 * boundary == sp.zeros(1, boundary.cols)
        assert raw * boundary != sp.zeros(1, boundary.cols)
        assert raw * quotient_projection == 3 ** (q + 1) * pi0

        # The projection is literally the coordinate projection onto the two
        # top rows; all new E rows and all other production rows are boundaries.
        expected = pi0.T * pi0 + pi1.T * pi1
        assert quotient_projection == expected

        maximum = max(abs(int(value)) for value in left_inverse)
        inverse_maxima.append(maximum)
        if q >= 1:
            assert maximum == 5 * 2**q
        else:
            assert maximum == 4

        scalar = 3 ** (q + 1)
        one_new_row = sp.diag(scalar, 1)
        assert one_new_row.rank() == 2
        assert smith_factors(one_new_row) == [1, scalar]

        # Retaining the actual row and adding both coordinate rows is the
        # minimum primitive augmentation.  The bottom 2x2 minor is a unit.
        two_new_rows = sp.Matrix([[scalar, 0], [1, 0], [0, 1]])
        assert two_new_rows.rank() == 2
        assert smith_factors(two_new_rows) == [1, 1]

        # Tensoring with a based Q_H of rank n repeats the channel formulas.
        for coefficient_rank in (1, 2, 4):
            actual_qh = sp.Matrix.hstack(
                scalar * sp.eye(coefficient_rank),
                sp.zeros(coefficient_rank),
            )
            joint_qh = sp.diag(
                scalar * sp.eye(coefficient_rank),
                sp.eye(coefficient_rank),
            )
            assert actual_qh.rank() == coefficient_rank
            assert joint_qh.rank() == 2 * coefficient_rank

    assert inverse_maxima == [4, 10, 20, 40, 80, 160, 320, 640, 1280]


def check_adjacent_failure() -> None:
    for q in range(7):
        old = endpoint_readouts(q)
        new = endpoint_readouts(q + 1)
        old_pi0, old_pi1 = old[3], old[4]
        new_pi0, new_pi1 = new[3], new[4]
        j0, _j1 = adjacent_maps(q)

        # Old top classes become boundaries at the next window.  The moving
        # top-coordinate return therefore cannot be an adjacent prefix map.
        assert new_pi0 * j0 == sp.zeros(1, old[0].rows)
        assert new_pi1 * j0 == sp.zeros(1, old[0].rows)
        assert old_pi0 != sp.zeros(*old_pi0.shape)
        assert old_pi1 != sp.zeros(*old_pi1.shape)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "GAMMA_CONE_FREE_QH_CHANNELS: 2",
        "DESCENDED_ACTUAL_EVALUATION_QH_RANK: 1",
        "ACTUAL_SCALAR_RETURN_RANK: 1",
        "ONE_NEW_READOUT_WEDGE2: NONZERO",
        "ONE_NEW_READOUT_PRIMITIVE: FALSE",
        "MINIMUM_NEW_ROWS_FOR_PRIMITIVE_WHILE_RETAINING_ACTUAL: 2",
        "COORDINATE_READOUT_CHAIN_MAP: TRUE_FIXED_Q",
        "COORDINATE_READOUT_ADJACENT_NATURAL: FALSE",
        "ROY_SMALL_SAME_OBJECT_FOR_NEW_READOUTS: OPEN",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_fixed_endpoint_descent()
    check_adjacent_failure()
    check_report_contract()
    print("Gamma-cone quotient projection: two literal top Q_H channels")
    print("descended actual evaluation: 3^(q+1) pi_0, Q_H-rank one")
    print("one new pi_1: wedge^2 nonzero but Smith (1,3^(q+1))")
    print("two coordinate rows: minimum primitive augmentation retaining actual row")
    print("adjacent moving-top return: not natural")
    print("T4_GAMMA_CONE_PREFIX_READOUT_RETURN: PASS")


if __name__ == "__main__":
    main()
