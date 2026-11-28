#!/usr/bin/env python3
"""Low-memory audit of the conditional all-B Hermite/Bezout selector."""

from __future__ import annotations

from functools import reduce
from math import gcd
from pathlib import Path

import sympy as sp
from flint import fmpz_mat

from check_t2_28_coordinate_pair_allb_selector_nogo import direction
from check_t2_actual_postframe_gamma2_transverse_gram import (
    actual_integral_frame,
    wedge,
)
from check_t2_b6_b8_central_defect_stabilization_samples import (
    actual_weighted_gram,
    sample_base,
)
from t2_boundary_signed_cone import boundary_data
from t2_defect_quotient_minor import missing_coordinate_constraints, recovery_map


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-HERMITE-BEZOUT-UNIFORM-SELECTOR-CONDITIONAL.md"


def primitive_integer_row(vector: sp.MatrixBase) -> list[int]:
    denominator = int(reduce(sp.ilcm, (sp.denom(value) for value in vector), 1))
    row = [int(denominator * value) for value in vector]
    content = reduce(gcd, (abs(value) for value in row), 0)
    row = [value // content for value in row]
    if next(value for value in row if value) < 0:
        row = [-value for value in row]
    return row


def saturated_subspace_basis(frame: sp.MatrixBase) -> sp.Matrix:
    """Basis of span_Q(frame) intersect Z^n via a unimodular HNF transform."""
    equations = sp.Matrix([
        primitive_integer_row(vector) for vector in frame.T.nullspace()
    ])
    integer_equations = fmpz_mat([
        [int(equations[i, j]) for j in range(equations.cols)]
        for i in range(equations.rows)
    ])
    hnf, transform = integer_equations.transpose().hnf(transform=True)
    zero_rows = [
        i for i in range(hnf.nrows())
        if all(hnf[i, j] == 0 for j in range(hnf.ncols()))
    ]
    basis = sp.Matrix([
        [int(transform[i, j]) for i in zero_rows]
        for j in range(transform.ncols())
    ])
    assert equations * basis == sp.zeros(equations.rows, basis.cols)
    assert basis.cols == frame.rank()
    return basis


def coordinates_in_basis(basis: sp.Matrix, vectors: sp.Matrix) -> sp.Matrix:
    pivot_rows = list(basis.T.rref()[1])
    coordinates = basis[pivot_rows, :].inv() * vectors[pivot_rows, :]
    assert basis * coordinates == vectors
    return coordinates


def extend_primitive_pair(pair_coordinates: sp.Matrix) -> sp.Matrix:
    """Extend an 8x2 primitive column pair to a unimodular 8x8 basis."""
    integer_pair = fmpz_mat([
        [int(pair_coordinates[i, j]) for j in range(2)] for i in range(8)
    ])
    hnf, transform = integer_pair.hnf(transform=True)
    hnf_matrix = sp.Matrix([
        [int(hnf[i, j]) for j in range(hnf.ncols())]
        for i in range(hnf.nrows())
    ])
    assert hnf_matrix == sp.eye(8)[:, :2]
    transform_matrix = sp.Matrix([
        [int(transform[i, j]) for j in range(transform.ncols())]
        for i in range(transform.nrows())
    ])
    completion = transform_matrix.inv()
    assert all(sp.denom(value) == 1 for value in completion)
    assert completion[:, :2] == pair_coordinates
    assert abs(int(completion.det())) == 1
    return completion


def adaptive_sample(B: int) -> dict[str, object]:
    constraints, outgoing = missing_coordinate_constraints(B)
    kernel = sp.Matrix.hstack(*constraints.nullspace())
    vector_recovery = sp.eye(10)
    if B % 2 == 0:
        color = boundary_data(B)["defect_color"]
        vector_recovery = recovery_map(B, color) * sp.eye(10)[:8, :]
    vector_map = vector_recovery * outgoing * kernel

    target_lattice = saturated_subspace_basis(vector_map)
    assert target_lattice.shape == (10, 8)
    actual_frame, _ = actual_integral_frame(B)
    orbit_plane = saturated_subspace_basis(actual_frame[:, :2])
    assert orbit_plane.shape == (10, 2)

    orbit_coordinates = coordinates_in_basis(target_lattice, orbit_plane)
    assert all(sp.denom(value) == 1 for value in orbit_coordinates)
    completion = extend_primitive_pair(orbit_coordinates)
    adapted_target = target_lattice * completion
    assert adapted_target[:, :2] == orbit_plane

    # q=s_1 wedge s_3; in the adapted exterior basis p and q are e_12,e_13.
    p_adapted = wedge(adapted_target[:, 0], adapted_target[:, 1])
    q_adapted = wedge(adapted_target[:, 0], adapted_target[:, 2])
    assert p_adapted != q_adapted

    source_coordinates = coordinates_in_basis(
        vector_map, adapted_target[:, [0, 2]]
    )
    base = sample_base(B)
    selected = direction(base, source_coordinates[:, 0], source_coordinates[:, 1])
    assert selected["smith"] == (1, 1)
    gram = actual_weighted_gram(base, selected["target"])
    assert gram[0, 0] > 0 and gram.det() > 0

    coefficient_denominator = int(reduce(
        sp.ilcm, (sp.denom(value) for value in source_coordinates), 1
    ))
    coefficient_numerator_bits = max(
        abs(int(sp.numer(value))).bit_length() for value in source_coordinates
    )
    return {
        "smith": selected["smith"],
        "source_denominator": selected["source_denominator"],
        "coefficient_denominator": coefficient_denominator,
        "coefficient_numerator_bits": coefficient_numerator_bits,
    }


def check_abstract_lattice_lemma() -> None:
    ambient_change = sp.eye(10)
    for row, column, value in ((0, 8, 3), (4, 9, -2), (7, 1, 5), (9, 2, 7)):
        ambient_change[row, column] += value
    assert abs(int(ambient_change.det())) == 1
    s1, s2, s3 = (ambient_change[:, i] for i in range(3))
    target = sp.Matrix.hstack(wedge(s1, s2), wedge(s1, s3))
    from check_t2_b6_b8_central_defect_stabilization_samples import smith_factors
    assert smith_factors(target) == (1, 1)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    rank_report = (ROOT / "T2-DEFECT-ALL-B-RANK28-ATTACHMENT.md").read_text(
        encoding="utf-8"
    )
    open_report = (
        ROOT / "T2-ACTUAL-CENTRAL-TRANSVERSALITY-FIRST-OPEN-POINT.md"
    ).read_text(encoding="utf-8")
    for token in (
        "SATURATED_LINEAR_DETERMINANTAL_IDEAL: Z",
        "CONDITIONAL_DECOMPOSABLE_SELECTOR_SMITH: (1,1)",
        "CONDITIONAL_SELECTOR_SUPPORT_IN_ADAPTED_BASIS: 2",
        "CONDITIONAL_SELECTOR_HEIGHT: B^O(1)",
        "CONDITIONAL_SOURCE_DENOMINATOR: B^O(1)",
        "EARLIEST_MISSING_LEMMA: ALL_B_CENTRAL_TRANSVERSALITY",
        "UNCONDITIONAL_ALLB_SELECTOR: NOT_PROVED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token
    assert "rank D_B = 28" in rank_report
    assert "primitive Hermite basis" in rank_report
    assert "polynomial height" in rank_report
    assert "ACTUAL ALL-B STATEMENT: OPEN" in open_report
    assert "rank(K_B U_B)=2" in open_report


def main() -> None:
    check_abstract_lattice_lemma()
    sample20 = adaptive_sample(20)
    assert sample20 == {
        "smith": (1, 1),
        "source_denominator": 4076305373346642155390,
        "coefficient_denominator": 194581939415492681250,
        "coefficient_numerator_bits": 3427,
    }
    check_report_contract()
    print("abstract saturated exterior-basis completion: Smith (1,1)")
    print("B=20 adaptive Hermite selector: Smith (1,1)")
    print("B=20 source denominator: 4076305373346642155390")
    print("B=20 actual weighted Gram: positive definite")
    print("all-B conclusion remains conditional on actual central transversality")
    print("T2_HERMITE_BEZOUT_UNIFORM_SELECTOR_CONDITIONAL: PASS")


if __name__ == "__main__":
    main()
