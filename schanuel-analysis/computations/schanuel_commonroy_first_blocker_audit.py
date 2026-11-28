"""Check the CommonRoy/Gate I first-blocker audit and its fixed source anchors."""

from __future__ import annotations

import json
from pathlib import Path


WORK = Path(__file__).resolve().parents[1]
DATA = WORK / "computations" / "schanuel_commonroy_first_blocker.json"
REPORT = WORK / "SCHANUEL-COMMONROY-FIRST-BLOCKER-AUDIT.md"


def require(path: Path, needles: list[str]) -> None:
    body = path.read_text(encoding="utf-8")
    for needle in needles:
        assert needle in body, f"missing anchor in {path.name}: {needle}"


def main() -> None:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    assert data["audit_id"] == "SCHANUEL_COMMONROY_FIRST_BLOCKER"

    expected_key = [
        "ell", "z", "relation_prime_p", "admissible_parameter_tuple_theta",
        "N", "Waldschmidt_polynomial_P_N", "F_N", "R_N_sat", "Phi_N",
        "literal_production_relation_four_face_labels",
        "primitive_constant_label",
        "fixed_integral_bases_and_saturation_embedding",
    ]
    assert data["object_key"] == expected_key

    prefix = data["quantifier_prefix"]
    assert len(prefix) == 8
    assert prefix.index("forall hypothetical relation prime p at z") < prefix.index("forall N >= N0")
    assert prefix.index("forall N >= N0") < prefix.index("exists a selected Waldschmidt polynomial P_N")
    assert prefix.index("exists a selected Waldschmidt polynomial P_N") < prefix.index("exists one actual based endpoint key K_N built from that selected P_N")

    first = data["first_unmet_premise"]
    assert first["id"] == "CRC-1-UNIVERSAL-ACTUAL-ENDPOINT"
    assert first["status"] == "OPEN"
    assert first["consumer"] == "CommonRoyCertificate.CRC-1"
    assert first["minimal_missing_theorem"] == "UniversalActualSaturatedEndpoint"
    assert data["finite_prototype"]["supplies_universal_crc1"] is False
    assert data["crc1_subfields"] == {
        "FINITE_FORWARD_COMPLEX": "CLOSED",
        "SATURATED_H0": "OPEN",
        "PRIMITIVE_CONSTANT": "OPEN",
        "ROY_HALO": "OPEN",
        "ADJACENT_BULK": "OPEN",
        "FINITE_OWNER": "OPEN",
    }
    assert data["roy_halo_refinement"] == {
        "analytic_node_preserving_absorption": "CLOSED",
        "displayed_spencer_mode_preservation": "CLOSED",
        "raw_column_node_and_box_support": "CLOSED",
        "raw_evaluation_B_raw_is_subcritical": "CLOSED",
        "augmented_endpoint_change_H_change_is_subcritical": "OPEN",
        "reason_crc1_subfield_remains_open": "The actual P_N,C_N,R_N blocks and a subcritical-height augmented null-homotopy have not been emitted.",
    }
    assert data["other_crc1_refinements"] == {
        "canonical_torsion_free_H0_for_fixed_endpoint": "CLOSED",
        "actual_coordinate_identification_for_saturated_H0": "OPEN",
        "augmentation_implies_primitive_constant": "CLOSED",
        "universal_actual_augmentation_premise": "OPEN",
        "local_saturation_Smith_owner": "CLOSED",
        "global_finite_owner_DAG": "OPEN",
        "nested_forward_closure_and_returned_face_block": "CLOSED",
        "returned_face_cancellation_for_adjacent_bulk": "OPEN",
    }
    assert data["second_moment_selector_transfer_refinement"] == {
        "rh_unitary_spread_selector_interface": "CLOSED",
        "roy_multiplier_orbit_fixed_metric_unitarization": False,
        "roy_multiplier_orbit_scalar_normalization": False,
        "verbatim_rh_selector_transfer": False,
        "replacement_supplier": "RationalWeightedRoyFrame",
        "rational_weighted_near_isometry": "OPEN",
        "weighted_hilbert_schmidt_moment": "OPEN",
        "weighted_frame_height_and_smith_owner": "OPEN",
        "g1_status_change": False,
        "crc1_status_change": False,
    }
    assert data["minimal_q2_weighted_frame_refinement"] == {
        "scope": "actual production packet q=2,M=2,E=3,R=B=1",
        "rational_metric_only_witness": "CLOSED_FINITE",
        "weights": ["1", "1/32"],
        "preconditioner_denominator": 256,
        "metric_only_frame_interval": ["4/5", "6/5"],
        "metric_only_weighted_hs_bound": "<324/25",
        "lowering_and_nested_windows_preserved": True,
        "actual_relation_kernel_preserved": False,
        "typed_compatible_condition_number": ">12/5 for every positive weight ratio",
        "typed_near_isometry_epsilon_below_7_17": False,
        "integer_owner_preserving_supplier": False,
        "uniform_weighted_frame_status": "OPEN",
        "g1_status_change": False,
        "crc1_status_change": False,
    }
    assert data["minimal_q2_quotient_stabilization_refinement"] == {
        "scope": "actual production packet q=2,M=2,E=3,R=B=1",
        "phi_smith_nonzero": "1^13,2",
        "zero_target_rows_zero_based": [12, 14],
        "naked_quotient_lowering_descends": False,
        "lowering_kernel_escape_rank": 4,
        "lowering_kernel_escape_smith": [1, 2, 2, 2],
        "maximal_lowering_invariant_subspace_of_kernel_dimension": 0,
        "individual_mode_projection_escape_ranks": [4, 4],
        "orthogonal_complement_owner_index": 37392,
        "orthogonal_complement_lowering_invariant": False,
        "saturated_lowering_closure_rank": 10,
        "raw_closure_inclusion_smith": [1, 1, 1, 1, 1, 2, 2, 2, 16, 16],
        "minimal_triangular_graph_stabilization_dimension": 6,
        "auxiliary_level_counts": {"level_0": 4, "level_1": 2},
        "stabilized_relation_smith": "1^10",
        "stabilized_endpoint_smith": "1^13,2",
        "stabilized_lowering_denominator": 1,
        "stabilized_quotient_gram_determinant": 4,
        "stabilized_same_object_weighted_mode_frame": "OPEN",
        "g1_status_change": False,
        "crc1_status_change": False,
    }
    assert data["minimal_q2_indexed_stabilized_mode_refinement"] == {
        "scope": "fixed six-owner q=2 triangular graph stabilization",
        "canonical_auxiliary_mode_partition": [[0, 1, 5], [2, 3, 4]],
        "auxiliary_levels_per_mode": [0, 0, 1],
        "common_mode_lowering": "CLOSED",
        "indexed_mode_ranks": [9, 9],
        "common_primitive_kernel_rank": 3,
        "common_kernel_filtered_ranks": [2, 3, 3],
        "common_kernel_copies_primitive_in_fixed_owner": True,
        "fixed_owner_positive_frame_lower_bound": False,
        "quotient_by_common_kernel_returns_original_packet": True,
        "minimal_rank_only_mixed_target_dimension": 2,
        "rank_only_corner_owner_loss_rank": 2,
        "rank_only_corner_gram_determinant": 145492236,
        "owner_relaxed_metric_interval": ["99/100", "101/100"],
        "owner_relaxed_hs_bound": "<30603/2500",
        "metric_witness_lowering_commutator_rank": 7,
        "metric_witness_window_violations": 15,
        "lowering_window_compatible_mixed_corner": "CLOSED_WITH_OWNER_CHANGE",
        "g1_status_change": False,
        "crc1_status_change": False,
    }
    assert data["minimal_q2_typed_mixed_corner_refinement"] == {
        "scope": "fixed q=2 indexed stabilized mode maps with changed owner",
        "new_target_dimension": 5,
        "target_levels": [0, 1, 2, 1, 2],
        "common_target_lowering_rank": 3,
        "common_target_lowering_nilpotence": 3,
        "mode_intertwining": "D_m T = L D_m",
        "window_homogeneous": True,
        "enlarged_mode_ranks": [11, 10],
        "combined_gram_rank": 12,
        "combined_gram_determinant": 2288515494,
        "combined_first_edge_shape": [42, 12],
        "combined_first_edge_smith": [1] * 12,
        "combined_first_edge_primitive_injective": True,
        "old_owner_retained": False,
        "owner_loss_rank": 4,
        "owner_loss_smith": [1, 1, 2, 2],
        "retained_old_owner_rank": 6,
        "compatible_rational_near_isometry": "OPEN",
        "local_square_and_adjoint": "OPEN",
        "uniform_saturated_owner_cost": "OPEN",
        "g1_status_change": False,
        "crc1_status_change": False,
    }
    assert data["h_change_refinement"] == {
        "fixed_localized_relation_hasse_height": "CLOSED",
        "relation_height_exponent": "32/25",
        "margin_to_u": "7/100",
        "actual_production_four_face_augmented_null_homotopy": "OPEN",
        "integral_descent_and_weighted_gram_transport": "OPEN",
    }
    assert data["paired_defect_refinement"] == {
        "scope": "actual fixed production subfamily M=2,E=3,R=B=1, all q>=0",
        "translated_relations_equal_integral_kernel": "CLOSED",
        "paired_colour_jet_native_row_lattice": "direct_sum_s(2Z e_s0 + Z e_s1)",
        "largest_smith_factor": 2,
        "torsion_order": "2^q",
        "fixed_bandwidth_height_certificate": "CLOSED",
        "embedding_into_arbitrary_prime_actual_R_N": "OPEN",
        "global_finite_owner": "OPEN",
        "adjacent_bulk": "OPEN",
        "h_change": "OPEN",
    }
    assert data["generic_lci_conormal_refinement"] == {
        "scope": "every fixed characteristic-zero relation prime after one localization away from the prime",
        "regular_sequence_koszul_resolution": "CLOSED",
        "non_tangent_conormal_cartan_face": "CLOSED",
        "all_order_hasse_syzygy_coherence": "CLOSED",
        "localized_relation_height_subcritical": "CLOSED",
        "integral_descent_and_finite_window_strictness": "OPEN",
        "literal_complete_production_four_face_attachment": "OPEN",
        "actual_C_N": "OPEN",
    }
    assert data["generic_lci_integral_descent_refinement"] == {
        "fixed_coefficient_prime_set_and_base_saturation": "CLOSED",
        "fixed_base_colon_stabilization": "CLOSED",
        "localized_koszul_resolves_unlocalized_integral_quotient": False,
        "prolonged_localized_homotopy_denominator": "can require s^O(h)",
        "evaluated_height_O_h_log_h_is_subcritical": "CLOSED",
        "strict_T_window_after_naive_clearing": "OPEN",
        "support_exponent_excess": "2/25",
        "crc1_status_change": False,
    }
    assert data["finite_normal_form_compiler_refinement"] == {
        "scope": "every fixed rational relation subspace in every finite labelled window",
        "integer_kernel_intersection_is_primitive": "CLOSED",
        "torsion_free_based_quotient_rho_N": "CLOSED",
        "relation_preserving_lowering_descends": "CLOSED",
        "constant_index_kappa_N_is_computable": "CLOSED",
        "saturated_quotient_implies_primitive_constant": False,
        "uniform_production_relation_kernels_and_labels": "OPEN",
        "log_kappa_subcritical_for_fixed_grobner_package": "CLOSED",
        "basis_halo_and_lowering_height_subcritical": "OPEN",
        "crc1_status_change": False,
    }
    assert data["primitive_linear_prime_endpoint_refinement"] == {
        "scope": "every primitive homogeneous linear relation prime in every finite degree",
        "unimodular_bezout_relation_coordinate": "CLOSED",
        "all_degree_saturated_normal_form": "CLOSED",
        "same_selected_P_derivative_collar": "CLOSED",
        "tangent_lowering_intertwiner_and_termination": "CLOSED",
        "four_face_labels_and_incidence": "CLOSED",
        "finite_return_and_localization_algorithms": "CLOSED",
        "returned_factor_log_a_subcritical": "CLOSED",
        "lowering_stable_localization_log_D_subcritical": "OPEN",
        "actual_ffr_truncation_commutator_homotopy": "OPEN",
        "subcritical_all_cutoff_return_cost": "OPEN",
        "arbitrary_relation_prime": "OPEN",
        "crc1_status_change": False,
    }
    assert data["linear_prime_ffr_homotopy_refinement"] == {
        "primitive_relation_contraction_norm_one": "CLOSED",
        "cellular_rectangle_contraction": "CLOSED",
        "relation_cellular_total_contraction": "CLOSED",
        "lower_left_cellular_truncation_commutator": "ZERO",
        "genuine_four_return_shift_complex": "CLOSED_SEPARATELY",
        "cellular_shift_complex_same_based_object": False,
        "tangent_lowering_cellular_chain_extension": False,
        "production_spencer_comparison": "OPEN",
        "boundary_only_return_localization_cost": "OPEN",
        "crc1_status_change": False,
    }
    assert data["linear_prime_typed_spencer_incidence_refinement"] == {
        "same_selected_P_and_saturated_rho": "CLOSED",
        "actual_three_role_leibniz_incidence": "R-S-C=0",
        "literal_return_coefficient": "-sk",
        "coherence_smith_factors": "ALL_ONE",
        "local_spencer_localization_D": 1,
        "all_q_diagonal_collar_support": "CLOSED",
        "return_height": "O(log(qE))",
        "return_only_evaluation_compatibility": False,
        "complete_folded_production_homotopy": "OPEN",
        "global_endpoint_localization_D_boundary_control": "OPEN",
        "crc1_status_change": False,
    }
    assert data["linear_prime_folded_face_smith_refinement"] == {
        "complete_face_owner_ledger": "CLOSED",
        "old_packet_rank": "14_of_18",
        "colour_augmented_rank": "18_of_18",
        "ordinary_jet_augmented_rank": "18_of_18",
        "minimal_retained_defect_rank_per_face": 4,
        "old_smith_nonunits": [2],
        "augmented_smith_nonunits": [2, 2, 2],
        "new_two_primary_directions_at_least": 2,
        "synchronized_actual_companion_contraction": False,
        "saturated_colour_denominator": 6,
        "saturated_ordinary_jet_denominator": 24,
        "constant_evaluation_compatibility": "CLOSED",
        "typed_corner_killing_folded_defects": "OPEN",
        "global_D_N_boundary_scale": "OPEN",
        "crc1_status_change": False,
    }
    assert data["regular_sequence_production_totalization_refinement"] == {
        "scope": "every fixed regular sequence after localization",
        "literal_production_hasse_total_differential": "CLOSED",
        "total_coordinate_common_bulk_embedding": "CLOSED",
        "fibrewise_spencer_return_block": "CLOSED",
        "evaluation_chain_specialization": "CLOSED",
        "integral_descent": "OPEN",
        "augmented_null_homotopy": "OPEN",
        "global_adjacent_bulk": "OPEN",
        "weighted_gram": "OPEN",
        "crc1_status_change": False,
    }
    assert data["global_saturated_resolution_descent_refinement"] == {
        "resolve_fixed_saturated_ideal_before_prolongation": "CLOSED",
        "s_to_h_support_collar": "AVOIDED",
        "abstract_based_hasse_contraction_over_Z_1_D": "CLOSED",
        "chosen_relation_lattice_isogeny": "D^O_p(T)",
        "same_clearing_factor_all_jet_orders": "CLOSED",
        "chosen_lattice_equals_actual_production_basis": False,
        "production_labelled_global_resolution_attachment": "OPEN",
        "actual_C_N_and_augmented_null_homotopy": "OPEN",
        "weighted_gram": "OPEN",
        "crc1_status_change": False,
    }
    assert data["global_resolution_production_attachment_refinement"] == {
        "arbitrary_based_resolution_production_totalization": "CLOSED",
        "adjacent_common_bulk_total_coordinates": "CLOSED",
        "fibrewise_spencer_return": "CLOSED",
        "relation_augmentation_preserves_labelled_constant": "CLOSED",
        "adjacent_C_q_equals_final_extension_C_N": False,
        "actual_same_object_C_N": "OPEN",
        "scalar_consumer_augmentation": "OPEN",
        "crc1_status_change": False,
    }
    assert data["augmented_nullhomotopy_refinement"] == {
        "tensor_koszul_hasse_implies_closed_cocycle": "CLOSED",
        "tensor_koszul_hasse_implies_nullhomotopy": False,
        "counterexample_scope": "global integral prime (x), theta=d/dx, z=0, h=1",
        "counterexample_nonsplit_over_Q": True,
        "required_homology_level_vanishing_for_actual_C_N": "OPEN",
        "complete_reduced_rational_acyclic_contraction": "OPEN",
        "evaluation_compatible_subcritical_labelled_contraction": "OPEN",
        "h_change_status_change": False,
    }
    assert data["actual_coupling_extraction_refinement"] == {
        "emitted_finite_block_shapes": "P=16x108,C=16x1056,R=128x1056",
        "emitted_finite_C": "ZERO_SPLIT_PROTOTYPE_ONLY",
        "spencer_return_is_endpoint_C": False,
        "literal_missing_source_labels_per_face": 38,
        "P_R_evaluation_determine_C": False,
        "compatible_Hom_class_possibilities": ["ZERO", "NONZERO_BOUNDARY", "INFINITE_ORDER"],
        "incidence_schema_emitted": "CLOSED",
        "actual_nonzero_C_N_emitted": "OPEN",
    }
    assert data["surviving_hasse_homology_refinement"] == {
        "two_term_rational_criterion": "L_P C_N K_R=0",
        "full_complex_criterion": "cycles map to boundaries degreewise",
        "regular_sequence_homology_dimensions": [1, 2, 1],
        "hilbert_burch_homology_dimensions": [1, 2, 1],
        "reduced_positive_homology_dimensions": [2, 1],
        "reduced_nonconstant_block_rationally_acyclic": False,
        "actual_C_N_homology_projection": "OPEN",
    }
    assert data["post_common_bulk_incidence_refinement"] == {
        "pre_cancellation_total_ranks_T0_to_T5": [144, 1164, 2008, 1458, 504, 72],
        "all_five_sparse_differentials_and_square_zero": "CLOSED",
        "evaluation_and_source_augmentation_same_basis": "CLOSED",
        "first_ungenerated_field": "surviving_T0_and_T1_based_labels",
        "missing_J1_source_labels_per_face": 38,
        "missing_J0_tail_rows_B_R": [8, 14],
        "required_chain_identity": "d_actual J1=J0 d_literal",
        "required_evaluation_identity": "lambda_actual J0=lambda_literal",
        "post_common_bulk_C_N_computed": False,
    }
    assert data["literal_BR_chain_comparison_refinement"] == {
        "B_rational_comparison": "CLOSED",
        "B_displayed_RREF_denominator": 6,
        "B_minimal_killing_exponent": 3,
        "B_adjacent_window_natural": True,
        "B_integral_primitive_comparison": False,
        "B_obstruction": "mod-3 primitive evaluation mismatch",
        "R_rational_comparison": "CLOSED",
        "R_optimal_denominator": 3,
        "R_regression_q_range": [1, 6],
        "R_naive_window_natural": False,
        "R_minimal_top_target_boundary_cells_per_window": 1,
        "combined_requested_clearance": 6,
        "combined_minimal_killing_exponent": 3,
        "controlled_isogeny_mapping_cones": "CLOSED",
        "integral_unit_pivots_after_clearance": 0,
        "integral_common_bulk_cancellation": "OPEN",
        "combined_repaired_post_cancellation_C_N": "OPEN",
    }
    assert data["isogeny_common_bulk_replacement_refinement"] == {
        "rational_chain_equivalence_plus_clearance_implies_finite_cone_homology": True,
        "clearance_alone_controls_cone_homology_exponent": False,
        "required_exponent_certificate": "integral cone homotopy ds+sd=N id",
        "fixed_exponent_controls_full_torsion_order": False,
        "rank_growth_counterexample": "H_0(Cone(N id_Z^r))=(Z/NZ)^r",
        "once_paid_requirement": "one cyclic consumer for all corrections plus exact kernel invisibility or determinant trivialization",
        "current_BR_N_nullhomotopy": "OPEN",
        "current_BR_single_cyclic_consumer": "OPEN",
        "minimal_forward_exponent_3_is_once_paid_determinant_charge": False,
    }
    assert data["isogeny_cone_torsion_refinement"] == {
        "exact_regression_q_range": [1, 2],
        "clearances_tested": [3, 6],
        "full_cones_have_finite_homology": False,
        "free_H1_and_H2_present": True,
        "combined_clearance_3_H0_pattern_on_tested_range": "(Z/3)^(8q+17)",
        "independent_H1_2_primary_exponent": 8,
        "total_torsion_exponent": 24,
        "evaluation_cyclic_quotient": "Z/3",
        "evaluation_is_lossless_on_total_cone_defect": False,
        "all_q_extrapolation_claimed": False,
        "finite_cone_once_paid_route_status": "REFUTED_FOR_EMITTED_Q1_Q2_CONES",
    }
    assert data["reduced_isogeny_cone_splitting_refinement"] == {
        "exact_regression_q_range": [1, 2],
        "coordinate_zero_tails_split": True,
        "all_H0_kernel_directions_recorded": True,
        "remaining_free_H1_H2_q1_B_R": [[60, 17], [60, 15]],
        "remaining_free_H1_H2_q2_B_R": [[90, 31], [90, 29]],
        "reduced_cone_rationally_acyclic": False,
        "whole_reduced_homology_has_finite_exponent": False,
        "torsion_subgroup_exponent": 24,
        "all_q_extrapolation_claimed": False,
    }
    assert data["canonical_homology_matched_core_refinement"] == {
        "exact_sequence": "0 -> K -> L -> P(phi) -> 0 over Z",
        "actual_consumer_core": "A_core=(3 phi)",
        "actual_degree_zero_boundary_lattice_preserved": True,
        "relative_integral_map": "F1=I,F0=3I",
        "relative_cone_positive_homology": 0,
        "relative_cone_H0_B": "(Z/3)^(4q+8)",
        "relative_cone_H0_R_halo": "(Z/3)^(4q+9)",
        "relative_cone_exponent": 3,
        "relative_cone_order_is_single_factor_3": False,
        "log_order_budget": "O(q)=o(N^(27/20))",
        "canonical_tail_coupling_nonzero": True,
        "tail_coupling_window_natural_q1_q2": True,
        "full_positive_actual_homology_preserved": False,
    }
    assert data["derived_ext_direction_refinement"] == {
        "extension_class": "[C_lower] in Ext^1(P,K)",
        "contractible_stabilization_reverses_direction": False,
        "mapping_cylinder_reverses_direction": False,
        "dual_returns_same_objects_and_evaluation": False,
        "split_condition": "C_lower is a coboundary in the integral evaluated Hom complex",
        "alternative_exit": "consumer-compatible pushout through P -> A_core",
        "ext_class_status": "OPEN",
    }
    assert data["canonical_extension_class_solver_refinement"] == {
        "equation": "C_lower=d_K H1-H0 d_P",
        "Q_solution_B_R_q1_q2": True,
        "Z_solution_B_q1_q2": True,
        "Z_solution_R_q1_q2": False,
        "R_q1_mod2_rank_jump": [99, 100],
        "R_q2_mod2_rank_jump": [169, 170],
        "evaluation_condition_automatic": True,
        "reason_evaluation_automatic": "epsilon_K=0",
        "coupling_window_natural": True,
        "window_natural_nullhomotopy_family": "OPEN",
        "all_q_extrapolation_claimed": False,
        "integral_ext_class_status": "FACE_DEPENDENT",
    }
    assert data["R_mod2_extension_obstruction_refinement"] == {
        "checked_q_range": [1, 4],
        "d_K_mod2": "zero",
        "obstruction_rank_formula_on_checked_range": "q",
        "explicit_cycle": "z_r=(r,0,0)+(r,0,2)+(r,1,0)+(r+1,1,1)",
        "explicit_tail_class": "(r+2,0,2)",
        "halo_contractible_stabilization_removes_obstruction": False,
        "evaluation_zero_K_stabilization_removes_obstruction": False,
        "q1_integral_class_order": 2,
        "twice_class_zero_general_q": "OPEN",
        "natural_nullhomotopy_family": "OPEN",
        "all_q_theorem_claimed": False,
    }
    assert data["self_duality_ext_reversal_refinement"] == {
        "checked_faces_and_q": "B/R, q=1,2",
        "necessary_condition": "C equivalent to D(C)[1] implies chi(C)=0",
        "chi_P_B_q1_q2": [0, -2],
        "chi_P_R_q1_q2": [1, -1],
        "chi_K_B_q1_q2": [-16, -30],
        "chi_K_R_q1_q2": [-11, -25],
        "simultaneous_shifted_self_duality_available": False,
        "contractible_stabilization_repairs_euler_class": False,
        "metric_riesz_map_supplies_integral_chain_duality": False,
        "all_q_extrapolation_claimed": False,
    }
    assert data["consumer_extension_ext_lift_refinement"] == {
        "transport_is_ordinary_pushout": False,
        "transport_problem": "find beta in Ext^1(A_core,K) with F^* beta=alpha",
        "current_integral_lift": "d_E=[[3phi,0],[C,R_K]]",
        "integral_extension_map": "F_tilde1=diag(I,I_K1),F_tilde0=diag(3I,I_K0)",
        "evaluation_identity": "epsilon_E F_tilde0=3 epsilon_L",
        "mod3_actual_consumer_preserved": True,
        "primitive_evaluation_minimal_denominator": 3,
        "relative_cone_positive_homology": 0,
        "relative_cone_H0": "(Z/3)^m",
        "window_naturality_regression_q_range": [1, 2],
        "local_ext_lift_status": "CLOSED",
        "universal_actual_endpoint_status": "OPEN",
    }
    assert data["canonical_matched_core_budget_refinement"] == {
        "combined_BR_group": "(Z/3)^(8q+17)",
        "annihilator_and_exponent": 3,
        "full_order": "3^(8q+17)",
        "actual_constant_consumer_image": "Z/3",
        "residual_kernel": "(Z/3)^(8q+16)",
        "full_log_cost": "at most (8N^(6/5)+17)log(3)",
        "roy_exponent": "27/20",
        "exact_exponent_margin": "3/20",
        "full_cost_is_subcritical": True,
        "same_consumer_image_may_be_double_charged": False,
        "residual_determinant_kernel_trivialized": False,
        "finite_owner_status": "OPEN",
    }
    assert data["matched_core_determinant_kernel_refinement"] == {
        "canonical_face_sequence": "0 -> T_B -> T_R -> F3_halo -> 0",
        "direct_sum_group": "(F3)^(8q+17)",
        "direct_evaluation_kernel": "(F3)^(8q+16)",
        "current_determinant_kernel_trivial": False,
        "common_label_pairing_unimodular": True,
        "opposite_global_determinant_parity": "OPEN",
        "signed_face_coefficients_supply_opposite_parity": False,
        "conditional_signed_ratio": "one halo factor 3",
        "halo_evaluation_mod3": 0,
        "halo_determinant_factor": 3,
        "smallest_checked_direct_counterexample": "q=1: kernel=(F3)^24",
        "next_minimal_supplier": "same-endpoint based distinguished triangle with Cone(F_R) and Cone(F_B)[1]",
        "finite_owner_status": "OPEN",
    }
    assert data["br_distinguished_triangle_refinement"] == {
        "formal_triangle": "Cone(F_B) -> Cone(F_R) -> Cone(3 on Z_halo) -> Cone(F_B)[1]",
        "fixed_window_based_triangle": True,
        "matched_core_opposite_determinant_parity": True,
        "relative_determinant_v3": 1,
        "relative_H0": "Z/3",
        "q_window_triangle_natural": True,
        "halo_quotient_transition": 0,
        "integral_evaluation_descends_to_halo_quotient": False,
        "evaluation_obstruction": "epsilon_R restricted to common B equals primitive epsilon_B",
        "actual_four_face_endpoint_embedding": "OPEN",
        "evaluated_relative_consumer_factorization": "OPEN",
        "direct_sum_kernel_cancelled_without_changing_object": False,
    }
    assert data["evaluated_relative_consumer_refinement"] == {
        "integral_split": "Cone(F)=Cone(3)_consumer direct-sum ker(g)",
        "chain_map": "g0=epsilon,g1=(epsilon phi,epsilon)",
        "constant_chain_section": True,
        "BR_map_on_consumer": "identity",
        "relative_kernel_quotient": "Cone(3) on halo-3^(q+2)constant",
        "relative_kernel_cost": 3,
        "retained_consumer_plus_halo_cost": 9,
        "checked_q_range": [1, 6],
        "window_natural": True,
        "literal_K0_rank_gap": 5,
        "literal_kernel_homology_change_H0_H1": [3, -2],
        "literal_gap_contractible_in_two_term_complex": False,
        "actual_four_face_embedding": "OPEN",
    }
    assert data["literal_BR_row_lattice_intersection_refinement"] == {
        "checked_q_range": [1, 3],
        "integral_intersection": "L_B intersect L_R = L_common",
        "rank_common_formula_on_checked_range": "4q+6",
        "rank_B_formula_on_checked_range": "6q+9",
        "rank_R_formula_on_checked_range": "6q+11",
        "rank_sum_formula_on_checked_range": "8q+14",
        "common_smith_factors": "1^(4q+5),2",
        "common_saturation_index": 2,
        "missing_saturation_coset_in_full_B_or_R": False,
        "based_labelled_direct_summand": False,
        "same_owner_as_actual_role_denominator_3": False,
        "all_q_theorem_claimed": False,
    }
    assert data["literal_five_direction_higher_face_refinement"] == {
        "all_q_top_collar_smith": "diag(1,2,0,0,0)",
        "all_q_top_collar_cokernel": "Z^3 direct-sum Z/2",
        "product_four_face_kills_defect": False,
        "product_four_face_retracts_to_original_complex": True,
        "window_telescope_kills_free_rank": 3,
        "persistent_obstruction": "nonzero mod-2 jet-two class",
        "required_supplier": "typed non-product odd corner incidence",
        "actual_typed_supplier_emitted": False,
    }
    assert data["persistent_jet_resolution_refinement"] == {
        "checked_q_range": [1, 6],
        "projected_top_collar_order": 2,
        "full_literal_distinguished_class_order": 8,
        "evaluation_zero": True,
        "canonical_saturation_absorbs_class": True,
        "canonical_saturation_window_functorial": True,
        "factor_8_owner": "complete repaired R image saturation quotient",
        "formal_unit_corner_exists": True,
        "formal_unit_corner_existing_geometry_provenance": False,
        "existing_geometry_provenance_no_go": "production/relation parity plus product retraction plus mod-2 window-orbit mass",
        "odd_koszul_K3_kills_finite_2_primary": True,
        "odd_koszul_K3_is_quasi_isomorphic_stabilization": False,
        "odd_koszul_K3_literal_kernel_embedding": "OPEN",
        "odd_koszul_K3_final_consumer_factorization": "OPEN",
        "all_q_labelled_order_8_witness": "CLOSED",
        "actual_coordinate_saturated_H0_identification": "OPEN",
        "crc1_status_change": False,
    }
    assert data["actual_coordinate_saturated_H0_identification_refinement"] == {
        "canonical_comparison_given_integral_rho": "CLOSED",
        "isomorphism_criterion": ["ker_Z(rho)=Bsat", "rho(C0)=L_T"],
        "rational_exactness_closes_kernel_condition": True,
        "remaining_coordinate_image_defect": "L_T/rho(C0)",
        "smith_test": "all induced comparison Smith factors equal 1",
        "boundary_saturation_owner": "Bsat/B",
        "coordinate_image_owner": "L_T/rho(C0)",
        "owners_are_interchangeable": False,
        "counterexample_prime": "(2X-Y)",
        "counterexample_cutoff_T_smith": "diag(1,2,...,2^T)",
        "counterexample_index": "2^(T(T+1)/2)",
        "complete_actual_rho_all_windows": "OPEN",
        "actual_coordinate_identification": "OPEN",
    }
    assert data["residual_eight_owner_propagation_refinement"] == {
        "terminal_class_order": 8,
        "retained_class_next_window_order": 2,
        "owner_arrow": "Z/8 -> Z/2 generator to generator",
        "owner_arrow_kernel_order": 4,
        "new_terminal_Z8_each_window": True,
        "twofold_witness_support": 20,
        "twofold_witness_l1": 649,
        "evaluation_zero": True,
        "emitted_j0_descends_to_H0": False,
        "j0_descent_obstruction_order": 3,
        "boundary_owner_determines_coordinate_owner": False,
    }
    assert data["actual_rho_subclass_and_conormal_barrier_refinement"] == {
        "subclass": "integral monic Groebner plus window-strict Schreyer plus split four-face",
        "subclass_actual_rho_identification": "CLOSED",
        "subclass_bar_rho_smith": "all 1",
        "prototype_prime": "(Y-X^2)",
        "prototype_cutoffs_checked": [0, 8],
        "full_conormal_endpoint_shape": [144, 1164],
        "nonzero_entries_lambda_d1": 24,
        "content_lambda_d1": 3,
        "bare_degree_zero_rho_possible": False,
        "first_missing_equation": "rho_0 d_1 = delta_G rho_1",
        "first_missing_blocks": ["G1", "delta_G", "rho1"],
        "arbitrary_prime_full_actual_rho": "OPEN",
    }
    assert data["minimal_degree1_evaluated_target_refinement"] == {
        "target_complex": "Z --3--> Z",
        "rho0": "lambda",
        "rho1": "lambda*d1/3",
        "rho0_d1_equals_delta_rho1": True,
        "rho1_d2_zero": True,
        "rho0_primitive": True,
        "rho1_primitive": True,
        "delta_smith": [3],
        "minimal_free_degree1_rank": 1,
        "source_order3_class_maps_to_generator": True,
        "adjacent_windows_checked": [[0, 1], [1, 2]],
        "evaluated_chain_map_status": "CLOSED",
        "torsion_free_actual_coordinate_rho_status": "OPEN",
    }
    assert data["external_integral_rho_plucker_supplier_refinement"] == {
        "monic_integral_groebner_schreyer_subclass_applicable": True,
        "localization_Z_1_D_removes_D_prime_smith_defect": False,
        "artin_rees_supplies_primitive_integral_image": False,
        "spencer_exactness_requires_involutive_symbol": True,
        "spencer_supplies_integral_primitivity": False,
        "LGV_applicable_to_pure_top_additive_block": True,
        "postnikov_total_nonnegative_cell_for_final_object": False,
        "fixed_reorientation_makes_all_required_pluckers_nonnegative": False,
        "ordinary_plucker_relations_force_named_coordinates_nonzero": False,
        "circular_schanuel_equivalent_input_used": False,
    }
    assert data["t2_seven_layer_lattice_bundle_refinement"] == {
        "shared_mode_full_dimension": 45,
        "seven_layer_ranks": [4, 9, 9, 13, 5, 4, 1],
        "transported_based_transition": "identity",
        "positive_gram_exact_pullback": True,
        "gram_exponent_range": [-2, 12],
        "gram_condition_exponent": 14,
        "single_fixed_invariant_lattice_exists": False,
        "fixed_lattice_obstruction": "det(wedge^2 C_(3,m))=(4/3)^117 is not integral",
        "all_B_stack_rank_10": "CLOSED",
        "all_B_full_defect_rank_28": "CLOSED",
        "all_B_chart_cover_size_even": 45,
        "primitive_lattice_log_cost": "O(log(B+1))",
        "first_remaining_blocker": "changing-mode global energy",
        "full_defect_rank_if_blocker_closed": 28,
        "complete_full_defect_proof_B": [5, 6],
        "finite_rank_samples_B": [5, 6, 7, 8, 9, 10, 11, 12],
        "all_B_total_rank_theorem": "CLOSED",
        "all_B_seven_layer_projection_incidence": "CLOSED",
        "seven_layer_plucker_provider": "p01*p23*p24*p47 != 0",
        "seven_layer_provider_all_B_proved": True,
        "seven_layer_provider_proof": "exact odd/even factorization and shifted coefficient positivity for all j>=3",
        "finite_sample_nonvanishing_used": False,
        "seven_layer_fixed_minor_formulas": [
            "1", "(p23/p01)^4", "p23/p01", "(p23/p01)^2",
            "p24*p47/p01^2", "1", "1",
        ],
        "changing_mode_and_cap_to_bottom_energy": "OPEN",
        "metric_gate_status_change": False,
    }
    assert data["actual_to_weighted_gram_typed_interface_refinement"] == {
        "finite_actual_map_shape": [16, 108],
        "actual_evaluation_boundary_content": 3,
        "raw_t2_evaluation_boundary_content": 1,
        "minimal_target_complex_map": {
            "source": "Cone(3)", "target": "Cone(1)",
            "degree_1": 3, "degree_0": 1,
        },
        "same_cone3_raw_integral_lift_possible": False,
        "cone_target_is_torsion_free_actual_rho": False,
        "eta_raw_S_raw_equals_3_eta_actual": True,
        "seven_layer_gram_is_stabilized_source_gram": False,
        "same_integral_raw_map_metric_ratio_counterexample": 2,
        "first_missing_internal_t2_map": "weighted assembly A_N plus positive kernel complement",
        "first_missing_external_maps": "S_N,T_N,J_N plus target-cone map F_N",
        "global_weighted_commonroy_endpoint_closed": False,
    }
    assert data["weighted_assembly_adjacent_window_refinement"] == {
        "adjacent_assembly_shape": [6, 8],
        "kernel_is_exactly_invisible_stabilization": True,
        "positive_kernel_complement": True,
        "same_object_gram_identity": "G_F=A^T G_W A+K",
        "arbitrary_finite_window_lower_triangular_recurrence": "CLOSED",
        "cap_to_bottom_defect_telescope": "CLOSED",
        "actual_changing_mode_operator_inserted": "wedge^2(D_j M_e)",
        "actual_stabilized_source_identified": False,
        "rank28_and_caps_attached": False,
        "accumulated_metric_defect_bound": "OPEN",
    }
    assert data["adjacent_external_typed_diagram_refinement"] == {
        "fixed_window_maps": "S=block U6 plus I, T=I, J=I2, F=Cone(3)->Cone(1) with (3,1)",
        "fixed_window_endpoint_square": True,
        "fixed_window_torsion_free_rho_square": True,
        "fixed_window_degree_0_1_evaluation_square": True,
        "fixed_window_gram_pullback": True,
        "adjacent_endpoint_evaluation_gram_naturality": True,
        "adjacent_rho1_I0": "zero",
        "adjacent_commuting_J": "zero 2x2",
        "adjacent_injective_finite_index_primitive_J_possible": False,
        "first_obstruction": "torsion-free coordinate persistence under window growth",
    }

    order = data["conditional_dependency_order"]
    assert order == [
        "UniversalActualSaturatedEndpoint",
        "WeightedT2AssemblyAndKernelComplement",
        "AugmentedExtensionAndBasedMaps_S_N_T_N",
        "SameObjectWeightedGramPullback",
        "GlobalWeightedTerminalEstimate",
        "CRC-7",
        "GateIProductFormulaNetInequality",
    ]
    assert len(data["no_go"]) == 3
    assert {row["id"] for row in data["no_go"]} == {
        "CONSTANT_IMAGE_GENERATOR_MISMATCH",
        "REDUCED_DIRECT_SUMMAND_MISMATCH",
        "SMITH_DOES_NOT_DETERMINE_METRIC",
    }

    result = data["result"]
    assert result["unconditional_first_blocker"] == first["id"]
    assert result["conditional_first_bridge_blocker"] == "WeightedT2AssemblyAndKernelComplement"
    assert result["metric_is_first_blocker"] is False
    assert result["gate_i"] == "OPEN"
    assert result["schanuel_proved"] is False
    assert result["completion_claim"] is False

    require(REPORT, [
        "CRC-1 universal actual endpoint family = OPEN",
        "UniversalActualSaturatedEndpoint",
        "independently selected P_N and P_(N+1)",
        "CRC1-FINITE-FORWARD-CLOSURE-THEOREM.md",
        "CRC1-ROY-HALO-ABSORPTION.md",
        "CRC1-CANONICAL-SATURATION-PRIMITIVE-ADJACENCY-THEOREM.md",
        "SCHANUEL-RELATION-HASSE-HCHANGE-SUPPLIER-AUDIT.md",
        "T4-PAIRED-DEFECT-ONCE-PAID-SMITH-THEOREM.md",
        "T4-GENERIC-LCI-CONORMAL-HASSE-BRIDGE.md",
        "T4-GENERIC-LCI-INTEGRAL-DESCENT-AUDIT.md",
        "theta^r(x^-1)=(-1)^r r!x^(-r-1)",
        "exceeds the present",
        "T4-REGULAR-SEQUENCE-PRODUCTION-HASSE-TOTALIZATION.md",
        "R_(q,a)=R_q tensor I_(K_a)",
        "T4-GLOBAL-SATURATED-RESOLUTION-DESCENT-AUDIT.md",
        "production-labelled global-resolution attachment",
        "does not change a CRC-1 status bit",
        "T4-GLOBAL-RESOLUTION-PRODUCTION-ATTACHMENT.md",
        "adjacent-window `C_q` is not the T2--T4 extension",
        "T4-EVALUATION-COMPATIBLE-AUGMENTED-NULLHOMOTOPY-AUDIT.md",
        "class is nonzero even over `Q`",
        "T4-ACTUAL-COUPLING-EXTRACTION-AUDIT.md",
        "infinite-order rationally",
        "T4-SURVIVING-HASSE-HOMOLOGY-CRITERION.md",
        "L_(P_N) C_N K_(R_N)=0",
        "homology dimensions `(1,2,1)`",
        "T4-POST-COMMON-BULK-INCIDENCE-SCHEMA.md",
        "d_actual J1=J0 d_literal",
        "C_N=p_raw d i_E",
        "T4-LITERAL-B-CHAIN-COMPARISON.md",
        "denominator `6`",
        "T4-LITERAL-R-ACTUAL-ROLE-CHAIN-COMPARISON.md",
        "One added top target boundary cell per window",
        "T4-COMBINED-BR-CHAIN-COMPARISON.md",
        "true minimal",
        "not cancellable `Cone(id)` blocks",
        "T4-ISOGENY-COMMON-BULK-REPLACEMENT.md",
        "d s+s d=N id",
        "is not yet an once-paid finite",
        "T4-ISOGENY-CONE-TORSION-AUDIT.md",
        "total torsion exponent `24`",
        "No all-`q`",
        "T4-REDUCED-ISOGENY-CONE-SPLITTING-AUDIT.md",
        "q=1: B (H1,H2)=(60,17)",
        "not produce the finite correction",
        "T4-CANONICAL-HOMOLOGY-MATCHED-CORE.md",
        "H_0(Cone F)=(Z/3)^m",
        "C_lower=(I-s0 J0)d_L s1",
        "T4-DERIVED-STABILIZATION-AND-EXT-DIRECTION-AUDIT.md",
        "[C_lower] in Ext^1(P,K)",
        "pushout through `P -> A_core`",
        "T4-CANONICAL-EXTENSION-CLASS-SOLVER.md",
        "C_lower=d_K H1-H0 d_P",
        "99 -> 100",
        "window-natural choice of nullhomotopy",
        "T4-R-MOD2-EXTENSION-OBSTRUCTION-AUDIT.md",
        "obstruction rank `q`",
        "coupling naturality",
        "no all-`q` theorem",
        "T4-SELF-DUALITY-EXT-REVERSAL-NOGO.md",
        "requires `chi(C)=0`",
        "Euclidean Riesz map",
        "T4-CONSUMER-EXTENSION-EXT-LIFT.md",
        "d_E=[[3phi,0],[C,R_K]]",
        "closes the local Ext",
        "T4-CANONICAL-MATCHED-CORE-BUDGET-AUDIT.md",
        "(Z/3)^(8q+16)",
        "exact exponent margin `3/20`",
        "T4-MATCHED-CORE-DETERMINANT-KERNEL-INVISIBILITY-AUDIT.md",
        "0 -> T_B -> T_R -> F_3{halo} -> 0",
        "consumer invisibility is not determinant triviality",
        "Cone(F_B)[1]",
        "T4-BR-DISTINGUISHED-TRIANGLE-AUDIT.md",
        "relative determinant valuation",
        "cannot descend to the halo",
        "actual evaluated relative incidence",
        "T4-EVALUATED-RELATIVE-CONSUMER-SPLITTING-AUDIT.md",
        "Cone(3)_consumer direct-sum ker(g)",
        "candidate determinant cost `9`",
        "five extra target directions",
        "T4-LITERAL-FIVE-DIRECTION-HIGHER-FACE-NOGO.md",
        "diag(1,2,0,0,0)",
        "transition-persistent nonzero",
        "non-product corner incidence",
        "order-eight class",
        "Canonical saturation supplies the conservative positive route",
        "derived reduction modulo three",
        "ker_Z(rho)=B^sat",
        "are distinct owners",
        "Z/8 -> Z/2",
        "rho_0 d_1=delta_G rho_1",
        "T4-LITERAL-BR-INTEGRAL-ROW-LATTICE-INTERSECTION.md",
        "L_B(q) intersect L_R(q) = L_c(q) over Z",
        "Mayer--Vietoris common",
        "saturation factor",
        "SCHANUEL-EXTERNAL-THEOREM-SUPPLIER-AUDIT.md",
        "Schanuel-equivalent",
        "shared-label",
        "no audited external theorem",
        "theta d_f-d_f theta=i_(theta f)",
        "primitive integral",
        "torsion group has order `2^q`",
        "tors(H_0)=B^sat/B",
        "u-s0=7/100",
        "FINITE-FORWARD-COMPLEX",
        "SATURATED-H0",
        "ROY-HALO",
        "actual all-window K_N",
        "augmented extension/based maps S_N,T_N",
        "Schanuel conjecture                                             NOT PROVED",
        "G_1=Z --3--> G_0=Z",
        "rho_1 d_2=0",
        "H_0=Z/3",
        "Integral monic Groebner--Schreyer theory",
        "p01,p23,p24,p47",
        "T2-DEFECT-SEVEN-LAYER-PSI-THEOREM.md",
        "Cone(3)->Cone(1)",
        "weighted assembly A_N",
        "rho_1 I_0=0",
        "G_F=A^T G_W A+K",
    ])
    require(WORK / "T4-MINIMAL-ODD-CORNER-INCIDENCE-AUDIT.md", [
        "exact order eight",
        "outside the integral geometric closure",
    ])
    require(WORK / "T4-PERSISTENT-JET-SATURATION-ABSORPTION-AUDIT.md", [
        "canonical boundary saturation absorbs this class",
        "actual-coordinate SATURATED-H0 identification         OPEN",
    ])
    require(WORK / "T4-MOD2-CORNER-EXTERNAL-MECHANISM-AUDIT.md", [
        "derived reduction modulo three",
        "final-consumer factorization through derived mod three      OPEN",
    ])
    require(WORK / "T2-SEVEN-LAYER-INTEGRAL-LATTICE-BUNDLE-AUDIT.md", [
        "45-dimensional",
        "rank [T_B;K_B] = 10",
        "fixed-lattice impossibility",
    ])
    require(WORK / "T2-DEFECT-ALL-B-RANK28-ATTACHMENT.md", [
        "all-B rank[T_B;K_B]=10",
        "fixed 45-chart even cover",
        "O(log(B+1))",
    ])
    require(WORK / "T4-CANONICAL-SATURATED-H0-ACTUAL-COORDINATE-IDENTIFICATION-AUDIT.md", [
        "ker_Z(rho)=B^sat",
        "diag(1,2,2^2,...,2^T)",
        "coordinate-image defect",
    ])
    require(WORK / "T4-RESIDUAL-EIGHT-OWNER-PROPAGATION-AUDIT.md", [
        "Z/8 -> Z/2",
        "kernel order = 4",
        "j0 supplies an H0 rho section                    DISPROVED",
    ])
    require(WORK / "T4-ACTUAL-RHO-MONIC-PRODUCT-SUBCLASS-AND-CONORMAL-BARRIER.md", [
        "24 nonzero entries, content 3",
        "first un-emitted matrix equation",
        "integral monic",
    ])
    require(WORK / "T4-ACTUAL-CONORMAL-MINIMAL-DEGREE1-TARGET.md", [
        "rho_1d_2=0",
        "SNF",
        "torsion-free actual-coordinate map",
    ])
    require(WORK / "SCHANUEL-EXTERNAL-INTEGRAL-RHO-AND-PLUCKER-SUPPLIER-AUDIT.md", [
        "Pauer",
        "Postnikov",
        "mixed, non-reorientable Plucker signs",
        "actual rho / final Plucker nonvanishing / Schanuel",
    ])
    require(WORK / "T2-DEFECT-SEVEN-LAYER-PLUCKER-REDUCTION.md", [
        "Psi_B=p_01(B) p_23(B) p_24(B) p_47(B) != 0",
        "p_24 p_47",
        "closed by `T2-DEFECT-SEVEN-LAYER-PSI-THEOREM.md`",
    ])
    require(WORK / "T2-DEFECT-SEVEN-LAYER-PSI-THEOREM.md", [
        "sample nonvanishing is used",
        "Psi_B=p_01(B)p_23(B)p_24(B)p_47(B) != 0",
        "changing-mode global energy estimate",
    ])
    require(WORK / "T4-ACTUAL-TO-WEIGHTED-GRAM-TYPED-INTERFACE.md", [
        "\\operatorname{Cone}(3)\\longrightarrow\\operatorname{Cone}(1)",
        "eta_{\\rm raw}S_{\\rm raw}=3\\eta_{\\rm act}",
        "weighted assembly map",
    ])
    require(WORK / "T2-WEIGHTED-ASSEMBLY-ADJACENT-WINDOW.md", [
        "ker A_n=H",
        "cap-to-bottom metric-defect telescope",
        "real stabilized coefficient source",
    ])
    require(WORK / "T4-ADJACENT-EXTERNAL-TYPED-DIAGRAM.md", [
        "rho_1I_0=0",
        "J_{0,1}=0",
        "no injective, finite-index, primitive",
    ])
    require(WORK / "T4-STABLE-COORDINATE-TRANSITION.md", [
        "diagonal translation",
        "multiplication by 3",
        "left boundary",
    ])
    require(WORK / "T4-FIXED-LEFT-COLLAR-ELIMINATION.md", [
        "B(v_1,v_2)=AX",
        "BX=0",
        "3^4",
    ])
    require(WORK / "T4-ACTUAL-COLLAR-ONCE-PAID-OWNER.md", [
        "maximal-minor ideal is the unit ideal",
        "(4q+6)\\log 3",
        "once-paid global owner",
    ])
    require(WORK / "STABLE-REES-COKERNEL-TAIL-CONTRACT.md", [
        "StableReesCokernelTail",
        "t`-torsion-freeness",
        "p=(Y-X^2)",
    ])
    require(WORK / "T2-ACTUAL-SOURCE-TO-STATE-TYPING-AUDIT.md", [
        "type mismatch",
        "negative direction",
        "exterior/determinant",
    ])
    require(WORK / "T2-ACTUAL-EXTERIOR-DETERMINANT-LINE-CHAIN.md", [
        "exact varying metric potential",
        "|Delta_B|^2/q_top",
        "central transversality",
    ])
    require(WORK / "T2-ACTUAL-CENTRAL-TRANSVERSALITY-FIRST-OPEN-POINT.md", [
        "rank(K_B U_B)=2",
        "LOGICAL NON-IMPLICATION",
        "ACTUAL ALL-B STATEMENT: OPEN",
    ])
    require(WORK / "T2-BOTTOM-CLOSURE-NONVANISHING-HEIGHT-AUDIT.md", [
        "det(F Z_B) != 0",
        "exp(-C_2 B log(B+1))",
        "reciprocal height is not an independent bottom gate",
    ])
    require(WORK / "ROY-PRODUCT-FORMULA-ASSEMBLY-AUDIT.md", [
        "Phi_N : F_N -> R_N^sat",
        "construct CommonRoyCertificate(p,N)",
        "CRC-1  one based integral map Phi_N",
        "CRC-7  finite Smith and infinite Gram data are computed on this Phi_N",
    ])
    require(WORK / "SCHANUEL-EXTERNAL-THEOREM-SUPPLIER-AUDIT.md", [
        "proved theorem directly closes S1                         NO",
        "toric generalized-period route                             CIRCULAR",
        "tensor Euclidean shared-label diagnostic                   TRANSFERABLE",
        "WeightedTerminalActualQuotientBridge",
        "CRC-1 / Gate I / Schanuel                                  OPEN",
    ])
    require(WORK / "T4-T2-LITERAL-CONSUMER-BRIDGE-AUDIT.md", [
        "im(D_T2) intersect Z E_T2 = 3 Z E_T2",
        "first:  constant-image Smith generator 1 versus 3",
        "no pullback identity for the weighted T2 Gram",
    ])
    require(WORK / "T4-ACTUAL-QUOTIENT-GRAM-INTERFACE.md", [
        "G_pull=S^T G_T2 S",
        "Smith data and the constant augmentation do not determine",
    ])
    require(WORK / "T2-ALL-PARITY-LOCAL-WEIGHTED-TERMINAL.md", [
        "the actual positive Gram G_T2,N on the stabilized source",
        "the determinant-tower `WeightedTerminalEstimate(N)` remains open",
    ])
    require(WORK / "T4-PAIRED-DEFECT-ONCE-PAID-SMITH-THEOREM.md", [
        "col_Z(K_q)=ker_Z(A_q)",
        "Q_q J_q = direct_sum_(a=0)^(q-1) diag(2,1)",
        "does not by itself close `FINITE_OWNER`",
        "No CRC-1, Gate I, or Schanuel conclusion is claimed",
    ])
    require(WORK / "T4-GENERIC-LCI-CONORMAL-HASSE-BRIDGE.md", [
        "p R_s=(f_1,...,f_c) R_s",
        "theta d_f-d_f theta=i_(theta f)",
        "J_h(d_(f,k-1)) J_h(d_(f,k))=0",
        "close CRC-1, CommonRoy Gate I, or Schanuel",
        "does **not** mean that it resolves the",
        "T4-GENERIC-LCI-INTEGRAL-DESCENT-AUDIT.md",
    ])

    print({
        "object_key_fields": len(expected_key),
        "quantifier_prefix_fields": len(prefix),
        "unconditional_first_blocker": first["id"],
        "conditional_first_bridge_blocker": result["conditional_first_bridge_blocker"],
        "no_go_rows": len(data["no_go"]),
        "gate_i": result["gate_i"],
        "completion_claim": result["completion_claim"],
        "SCHANUEL_COMMONROY_FIRST_BLOCKER_AUDIT": "PASS",
    })


if __name__ == "__main__":
    main()
