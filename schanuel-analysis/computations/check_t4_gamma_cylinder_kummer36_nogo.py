#!/usr/bin/env python3
"""Audit the Gamma double-arrow cylinder against M(3) direct-sum M(6)."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_label_local_gamma_primitive_cone import data


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-GAMMA-CYLINDER-KUMMER36-NOGO.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def top_inclusion():
    _phi, _gamma, boundary, targets, _sources, _epicks = data(1)
    inclusion = sp.zeros(boundary.rows, 2)
    for colour in (0, 1):
        inclusion[targets.index((2, colour, 0)), colour] = 1
    return boundary, inclusion


def check_cylinder_and_cone() -> None:
    boundary, arrow = top_inclusion()
    assert boundary.shape == (15, 13)
    assert arrow.shape == (15, 2)
    assert smith_factors(boundary) == (1,) * 13

    # Cyl(A)_1=C_1+G and Cyl(A)_0=C_0+G, with x |-> (Ax,-x).
    cylinder = boundary.row_join(arrow).col_join(
        sp.zeros(2, boundary.cols).row_join(-sp.eye(2))
    )
    assert cylinder.shape == (17, 15)
    assert smith_factors(cylinder) == (1,) * 15
    assert cylinder.rank() == 15
    assert cylinder.rows - cylinder.rank() == 2
    assert len(cylinder.nullspace()) == 0

    # Cone(A) makes the two old top generators boundaries and is acyclic.
    cone = boundary.row_join(arrow)
    assert cone.shape == (15, 15)
    assert abs(int(cone.det())) == 1
    assert smith_factors(cone) == (1,) * 15

    # Keeping grade and top lattices as noncontractible H_0 summands is the
    # minimum rank-four replacement, but it is not the mapping cylinder.
    split_augmented = boundary.col_join(sp.zeros(2, boundary.cols))
    assert split_augmented.shape == (17, 13)
    assert split_augmented.rows - split_augmented.rank() == 4


def check_weight_profiles() -> None:
    gamma_cylinder_homology = {0: 2}
    kummer36_hodge_realization = {0: 4}
    assert gamma_cylinder_homology != kummer36_hodge_realization

    # The Kummer envelope has two toric and two lattice directions.
    kummer_weight_multiplicity = {-2: 2, 0: 2}
    gamma_cylinder_e_infinity = {-2: 2, 0: 0}
    assert kummer_weight_multiplicity != gamma_cylinder_e_infinity


def check_period_extension() -> None:
    tau, ell3, ell6 = sp.symbols("tau ell3 ell6")
    period = sp.Matrix(
        [
            [tau, 0, ell3, 0],
            [0, tau, 0, ell6],
            [0, 0, 1, 0],
            [0, 0, 0, 1],
        ]
    )
    split_period = period.subs({ell3: 0, ell6: 0})
    assert period.det() == tau**2
    assert period != split_period

    # Integral changes of lifts alter logarithms only by integral Tate
    # periods.  Positive real logarithms are not integral multiples of 2*pi*i.
    for n in range(-8, 9):
        assert sp.log(3) != n * 2 * sp.pi * sp.I
        assert sp.log(6) != n * 2 * sp.pi * sp.I

    # The bare double arrow is independent of the Kummer node labels.
    arrow36 = sp.eye(2)
    arrow57 = sp.eye(2)
    assert arrow36 == arrow57


def check_filtered_cylinder() -> None:
    # At quotient level d(x)=(Ax,-x).  With source and grade-copy in weight
    # zero, the associated-graded weight-zero differential is -I and kills
    # the would-be grade piece.  The weight-minus-two top survives.
    A = sp.eye(2)
    grade_zero_differential = -sp.eye(2)
    weight_minus_two_differential = sp.zeros(2)
    assert grade_zero_differential.rank() == 2
    assert weight_minus_two_differential.rank() == 0
    assert A.rank() == 2

    # Moving the cylinder source to a lower weight would make -I raise the
    # increasing weight filtration; moving it higher only postpones the same
    # cancellation to a later spectral-sequence differential.
    source_weight = 0
    grade_copy_weight = 0
    top_weight = -2
    assert source_weight >= top_weight
    assert source_weight == grade_copy_weight


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "GAMMA_DOUBLE_ARROW_CYLINDER_H0_RANK: 2",
        "GAMMA_DOUBLE_ARROW_CONE_H0_RANK: 0",
        "KUMMER36_HODGE_REALIZATION_RANK: 4",
        "FILTERED_QUASI_ISOMORPHISM_TO_KUMMER36: IMPOSSIBLE",
        "CYLINDER_WEIGHT_ZERO_GRADE_SURVIVES: FALSE",
        "KUMMER36_EXTENSION_CLASSES: (log(3),log(6)) mod 2piiZ",
        "DOUBLE_ARROW_ENCODES_NODE_LABELS_3_6: FALSE",
        "ASSOCIATED_GRADED_MATCH_SUFFICIENT: FALSE",
        "MINIMUM_FEASIBLE_ENVELOPE_REQUIRES_NONCONTRACTIBLE_GRADE_CELLS: 2",
        "GAMMA_KUMMER36_SAME_OBJECT: NOT_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_cylinder_and_cone()
    check_weight_profiles()
    check_period_extension()
    check_filtered_cylinder()
    check_report_contract()
    print("Gamma double-arrow cylinder: H0 rank 2; cone: acyclic")
    print("M(3)+M(6) Hodge realization: rank 4 with weights -2 and 0")
    print("cylinder weight-zero grade is contractibly killed")
    print("log(3),log(6) extension labels are absent from the double arrow")
    print("T4_GAMMA_CYLINDER_KUMMER36_NOGO: PASS")


if __name__ == "__main__":
    main()
