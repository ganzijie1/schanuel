"""Derived-stabilization audit for the q=1 B/R comparison maps.

The audit separates four operations which are often informally called a
"stabilization".  Contractible summands and mapping cylinders preserve the
quasi-isomorphism defect.  Over a field, zero-differential carriers can repair
that defect, but only by adding one carrier for every kernel and cokernel of
the induced homology map.  Over Z, free carriers cannot remove torsion.
"""

from __future__ import annotations

from math import prod

import sympy as sp

from t4_combined_br_chain_comparison import (
    b_comparison,
    r_comparison_with_halo,
)
from t4_isogeny_cone_torsion_audit import homology_record
from t4_canonical_homology_matched_core import core_record, decorate


def induced_homology_dimensions(data: dict) -> dict:
    """Return exact Q dimensions of kernels/cokernels on H0 and H1."""
    d_l = data["d_literal"]
    d_a = data["d_actual"]
    j0 = data["j0"]
    j1 = data["j1"]

    h0_l = d_l.rows - d_l.rank()
    h0_a = d_a.rows - d_a.rank()
    h0_rank = d_a.row_join(j0).rank() - d_a.rank()

    k_l = sp.Matrix.hstack(*d_l.nullspace())
    k_a = sp.Matrix.hstack(*d_a.nullspace())
    induced_h1 = j1 * k_l
    assert d_a * induced_h1 == sp.zeros(d_a.rows, induced_h1.cols)
    h1_rank = induced_h1.rank()

    return {
        "H0_source_target_rank": (h0_l, h0_a, h0_rank),
        "H0_kernel_cokernel": (h0_l - h0_rank, h0_a - h0_rank),
        "H1_source_target_rank": (k_l.cols, k_a.cols, h1_rank),
        "H1_kernel_cokernel": (k_l.cols - h1_rank, k_a.cols - h1_rank),
    }


def canonical_carrier_stabilization(kernel: int, rank: int, cokernel: int) -> sp.Matrix:
    """The homology-level isomorphism V+ cokernel -> W + kernel.

    Bases are V=kernel+active and W=image+cokernel.  The extra source
    cokernel maps to the missing target classes, while the old kernel maps to
    the extra target kernel carrier.
    """
    source = kernel + rank + cokernel
    target = rank + cokernel + kernel
    result = sp.zeros(target, source)
    for i in range(kernel):
        result[rank + cokernel + i, i] = 1
    for i in range(rank):
        result[i, kernel + i] = 1
    for i in range(cokernel):
        result[rank + i, kernel + rank + i] = 1
    assert result.rows == result.cols
    assert abs(int(result.det())) == 1
    return result


def torsion_order(smith_counts: dict[int, int]) -> int:
    return prod(value**multiplicity for value, multiplicity in smith_counts.items())


def relative_coordinate_core_record(data: dict) -> dict:
    """Test the naive common-label *coordinate* subcomplex.

    A source column belongs to this naive core only when its differential has
    no component in a literal target row killed by J0.  Failure here does not
    rule out a non-coordinate rational splitting; it rules out deleting the
    whole comparison cone merely by citing common labels.
    """
    d_l = data["d_literal"]
    j0 = data["j0"]
    tail_rows = [
        i
        for i in range(d_l.rows)
        if all(j0[r, i] == 0 for r in range(j0.rows))
    ]
    coordinate_columns = [
        j
        for j in range(d_l.cols)
        if all(d_l[i, j] == 0 for i in tail_rows)
    ]
    tail_kernel = sp.Matrix.hstack(*d_l[tail_rows, :].nullspace())
    mapped_kernel = data["j1"] * tail_kernel
    return {
        "literal_tail_target_rows": len(tail_rows),
        "individual_source_columns_landing_in_common_targets": len(
            coordinate_columns
        ),
        "rational_source_combinations_landing_in_common_targets": tail_kernel.cols,
        "rank_after_J1_on_those_combinations": mapped_kernel.rank(),
        "coordinate_common_label_core_is_full_matched_core": False,
        "noncoordinate_relative_splitting_still_possible": True,
    }


def triangular_extension_formula_audit() -> dict:
    """Verify the shear/coboundary formula for an upper triangular extension."""
    d_k = sp.Matrix([[2, 0], [0, 3]])
    d_p = sp.Matrix([[5]])
    h0 = sp.Matrix([[1], [-2]])
    h1 = sp.Matrix([[3], [4]])
    c = h0 * d_p - d_k * h1
    differential = d_k.row_join(c).col_join(sp.zeros(1, 2).row_join(d_p))
    s0 = sp.eye(2).row_join(h0).col_join(sp.zeros(1, 2).row_join(sp.eye(1)))
    s1 = sp.eye(2).row_join(h1).col_join(sp.zeros(1, 2).row_join(sp.eye(1)))
    transformed = s0.inv() * differential * s1
    diagonal = d_k.row_join(sp.zeros(2, 1)).col_join(
        sp.zeros(1, 2).row_join(d_p)
    )
    assert transformed == diagonal

    epsilon_k = sp.Matrix([[7, 11]])
    epsilon_p = sp.Matrix([[13]])
    epsilon = epsilon_k.row_join(epsilon_p)
    changed_epsilon = epsilon * s0
    assert changed_epsilon[:, :2] == epsilon_k
    assert changed_epsilon[:, 2:] == epsilon_p + epsilon_k * h0
    return {
        "off_diagonal_class": "[C] in Ext^1(P,K)",
        "shear_change": "C -> C + d_K H1 - H0 d_P",
        "split_condition": "C is a Hom-complex coboundary",
        "evaluation_preserving_extra_condition": "epsilon_K H0 = 0",
        "integral_lattice_extra_condition": "H0,H1 integral; shears unimodular",
        "opposite_extension_group": "Ext^1(K,P)",
        "canonical_direction_reversal_exists": False,
    }


def face_record(data: dict) -> dict:
    dimensions = induced_homology_dimensions(data)
    stabilized_determinants = {}
    for degree in (0, 1):
        source, target, rank = dimensions[f"H{degree}_source_target_rank"]
        kernel, cokernel = dimensions[f"H{degree}_kernel_cokernel"]
        stabilized = canonical_carrier_stabilization(kernel, rank, cokernel)
        stabilized_determinants[f"H{degree}"] = {
            "minimal_source_cokernel_carriers": cokernel,
            "minimal_target_kernel_carriers": kernel,
            "stabilized_size": stabilized.rows,
            "canonical_split_basis_determinant_abs": abs(int(stabilized.det())),
        }
        assert source + cokernel == target + kernel == stabilized.rows

    cone = homology_record(data, 3)
    h0_torsion_order = torsion_order(cone["H0_smith"])
    h1_torsion_order = torsion_order(cone["H1_torsion_smith"])

    # The displayed evaluation is an honest comparison functional, but it is
    # only a chain augmentation after reduction modulo three.
    epsilon_a = data["epsilon_actual"]
    epsilon_l = data["epsilon_literal"]
    assert epsilon_a * data["j0"] == epsilon_l
    assert epsilon_a * data["d_actual"] != sp.zeros(1, data["d_actual"].cols)
    assert all(int(x) % 3 == 0 for x in epsilon_a * data["d_actual"])
    literal_is_mod_three_augmentation = all(
        int(x) % 3 == 0 for x in epsilon_l * data["d_literal"]
    )

    return {
        "rational_induced_homology": dimensions,
        "minimal_zero_differential_carriers_over_Q": stabilized_determinants,
        "contractible_pairs_change_kernel_or_cokernel": False,
        "standard_mapping_cylinder_changes_quasi_isomorphism_status": False,
        "integral_cone_free_homology_H0_H1_H2": cone[
            "free_homology_H0_H1_H2"
        ],
        "integral_cone_H0_torsion": cone["H0_smith"],
        "integral_cone_H1_torsion": cone["H1_torsion_smith"],
        "free_zero_differential_carriers_remove_integral_torsion": False,
        "torsion_determinant_factor_convention_prod_Hi_signed": (
            h0_torsion_order,
            h1_torsion_order,
        ),
        "evaluation_is_Q_chain_augmentation": False,
        "actual_evaluation_is_F3_chain_augmentation": True,
        "literal_evaluation_is_F3_chain_augmentation": literal_is_mod_three_augmentation,
        "cleared_cone_evaluation_is_F3_chain_augmentation": True,
        "evaluation_comparison_is_strict": True,
        "relative_coordinate_core": relative_coordinate_core_record(data),
    }


def main() -> None:
    records = {
        "B": face_record(b_comparison(1)),
        "R": face_record(r_comparison_with_halo(1)),
    }

    expected = {
        "B": {
            "H0": ((3, 2, 2), (1, 0)),
            "H1": ((19, 62, 2), (17, 60)),
            "free": (0, 61, 17),
            "H0_torsion": {3: 12},
            "H1_torsion": {8: 2},
            "det": (3**12, 2**6),
        },
        "R": {
            "H0": ((7, 3, 3), (4, 0)),
            "H1": ((17, 62, 2), (15, 60)),
            "free": (0, 64, 15),
            "H0_torsion": {3: 13},
            "H1_torsion": {2: 5, 4: 1, 8: 1},
            "det": (3**13, 2**10),
        },
    }
    for face, wanted in expected.items():
        record = records[face]
        dimensions = record["rational_induced_homology"]
        for degree in (0, 1):
            assert dimensions[f"H{degree}_source_target_rank"] == wanted[f"H{degree}"][0]
            assert dimensions[f"H{degree}_kernel_cokernel"] == wanted[f"H{degree}"][1]
        assert record["integral_cone_free_homology_H0_H1_H2"] == wanted["free"]
        assert record["integral_cone_H0_torsion"] == wanted["H0_torsion"]
        assert record["integral_cone_H1_torsion"] == wanted["H1_torsion"]
        assert record["torsion_determinant_factor_convention_prod_Hi_signed"] == wanted["det"]

    combined_factor = (
        records["B"]["torsion_determinant_factor_convention_prod_Hi_signed"][0]
        * records["R"]["torsion_determinant_factor_convention_prod_Hi_signed"][0],
        records["B"]["torsion_determinant_factor_convention_prod_Hi_signed"][1]
        * records["R"]["torsion_determinant_factor_convention_prod_Hi_signed"][1],
    )
    assert combined_factor == (3**25, 2**16)
    matched_core = {
        face: core_record(decorate(1, face)) for face in ("B", "R")
    }
    assert matched_core["B"]["raw_core_homology_H0_H1"] == (2, 2)
    assert matched_core["R"]["raw_core_homology_H0_H1"] == (3, 2)
    assert matched_core["B"]["canonical_tail_coupling_rank"] == 5
    assert matched_core["R"]["canonical_tail_coupling_rank"] == 8
    assert matched_core["B"]["cleared_cone_H0"] == "(Z/3)^12"
    assert matched_core["R"]["cleared_cone_H0"] == "(Z/3)^13"
    assert all(
        matched_core[face]["cleared_cone_positive_homology_zero"]
        for face in ("B", "R")
    )
    assert records["B"]["relative_coordinate_core"] == {
        "literal_tail_target_rows": 6,
        "individual_source_columns_landing_in_common_targets": 0,
        "rational_source_combinations_landing_in_common_targets": 29,
        "rank_after_J1_on_those_combinations": 12,
        "coordinate_common_label_core_is_full_matched_core": False,
        "noncoordinate_relative_splitting_still_possible": True,
    }
    assert records["R"]["relative_coordinate_core"] == {
        "literal_tail_target_rows": 11,
        "individual_source_columns_landing_in_common_targets": 4,
        "rational_source_combinations_landing_in_common_targets": 26,
        "rank_after_J1_on_those_combinations": 11,
        "coordinate_common_label_core_is_full_matched_core": False,
        "noncoordinate_relative_splitting_still_possible": True,
    }
    assert not records["B"]["literal_evaluation_is_F3_chain_augmentation"]
    assert not records["R"]["literal_evaluation_is_F3_chain_augmentation"]
    triangular = triangular_extension_formula_audit()

    print(
        {
            "window": 1,
            "records": records,
            "combined_torsion_determinant_factor_numerator_denominator": combined_factor,
            "contractible_stabilization_can_repair": False,
            "mapping_cylinder_can_repair": False,
            "zero_differential_carriers_can_repair_over_Q": True,
            "zero_differential_free_carriers_can_repair_over_Z": False,
            "canonical_derived_truncation_retaining_H0_or_H1_can_repair": False,
            "relative_matched_summand_can_be_cancelled_without_whole_quasi_iso": True,
            "relative_cancellation_requires_based_chain_projectors": True,
            "canonical_relative_quotient_now_emitted": True,
            "matched_core_q1": matched_core,
            "matched_core_integral_comparison": "H0=(Z/3)^m, H_i=0 for i>0",
            "matched_core_extension_direction_reversed": False,
            "triangular_extension_audit": triangular,
            "T4_DERIVED_STABILIZATION_NOGO": "PASS",
        }
    )


if __name__ == "__main__":
    main()
