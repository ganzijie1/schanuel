"""Low-memory consistency checks for the parallel research gate ledger."""

from __future__ import annotations

from pathlib import Path

import sympy as sp

import check_t4_growing_adelic_log_pade_obstruction as pade_check
import check_t4_stable_top_conormal_affine_slice as affine_check
import check_t4_twolevel_hnf_christoffel_ratio as christoffel_check
import check_t4_hermite_residue_kernel_basis as residue_check
import check_t4_confluent_barycentric_christoffel_recurrence as recurrence_check
import check_t4_multilevel_fullreturn_vs_topconormal_survival as fullreturn_check
import check_t4_derivative_topconormal_multiplicity as derivative_check
import check_t4_selected_prime_derivative_conormal_product_formula as prime_product_check
import check_t4_derivative_conormal_exterior_content as exterior_check
import check_t4_origin_content_increment_subcritical as origin_content_check
import check_t4_smallprime_origin_content_stability as smallprime_content_check
import check_t4_smallprime_halfrank_stability_counterexample as smallprime_counterexample_check
import check_t4_cross_h_boundary_cancellation as cross_h_check
import check_t4_boundary_adelic_covolume as boundary_covolume_check
import check_t4_pade_theta_chain_anisotropic_bridge as pade_theta_check
import check_t4_qh_eh_anisotropic_roy_metric_interface as anisotropic_interface_check
import check_t4_boundary_roy_adelic_quotient_bundle as boundary_quotient_check
import check_t4_eisenstein_pisot_restriction_scalars as pisot_bridge_check
import check_t4_random_exterior_same_minor_selection as random_exterior_check
import check_t4_boundary_christoffel_covariance_kernel as boundary_kernel_check
import check_t4_rivoal_multiple_orthogonal_boundary_nogo as rivoal_boundary_check
import check_t4_smallprime_hasse_residual_reduction as hasse_residual_check
import check_t4_smallprime_hasse_saturated_layers as hasse_layers_check
import check_t4_hasse_lcm_derivation_bridge as hasse_lcm_bridge_check
import check_t4_transverse_higher_conormal_return as transverse_return_check
import check_t4_smallprime_endpoint_column_quotient as endpoint_quotient_check
import check_t4_integral_transverse_conormal_divisibility as integral_conormal_check
import check_t4_multiaxis_conormal_rank_hasse_return as multiaxis_return_check
import check_t4_multiaxis_roy_attachment_collapse as multiaxis_roy_check
import check_t4_roy_principal_conormal_based_factorization as roy_conormal_factor_check
import check_t4_cyclic_endpoint_kernel_last_coordinate as cyclic_kernel_check
import check_t4_hasse_finite_difference_log_toeplitz_normal_form as log_toeplitz_check
import check_t4_arbitrary_relation_roy_totalized_based_factorization as roy_totalized_check
import check_t4_critical_log_toeplitz_alpha_bound as critical_alpha_check
import check_t4_multivariate_roy_linear_provider_prototype as multivariate_roy_provider_check
import check_t4_log_toeplitz_saturated_layer_recurrence as log_toeplitz_recurrence_check
import check_t4_critical_missing_corner_induction as critical_missing_corner_check
import check_t4_r2_multinode_roy_polydisc_budget as r2_polydisc_check
import check_t4_delta_antidifference_boundary_smith_state as boundary_smith_state_check
import check_t4_r2_determinant_line_interpolation_nogo as r2_interpolation_nogo_check
import check_t4_r2_fixed_b3_taylor_shortspace_nogo as r2_fixed_b3_nogo_check
import check_t4_r2_quotient_aware_taylor_covering_budget_nogo as r2_quotient_covering_check
import check_t4_r2_h3_adelic_chain_augmentation_finite_model as r2_chain_augmentation_check
import check_t4_r2_quotient_entropy_parameter_reoptimization as r2_parameter_reoptimization_check
import check_t4_r2_h3_normalized_evaluation_compatible_ski as r2_normalized_ski_check
import check_t4_r2_quotient_balanced_collision_adaptive_six as r2_adaptive_six_check
import check_t4_r2_h3_graph_cone_acyclic_stabilization_nogo as r2_graph_cone_nogo_check
import check_t4_r2_adaptive_to_fixed_b3_translation_nogo as r2_adaptive_translation_nogo_check
import check_t4_r2_large_fibre_b3_node_rank_budget as r2_large_fibre_rank_check
import check_t4_r2_h3_nonsplit_returned_conormal_extension as r2_nonsplit_extension_check
import check_t4_nonsplit_extension_growth as nonsplit_growth_check
import check_t4_r2_layered_taylor_b3_multicolor_covering_nogo as r2_multicolor_nogo_check
import check_t4_nonsplit_actual_label_interface as nonsplit_label_interface_check
import check_t4_r2_taylor_kernel_covering_transference as taylor_covering_check
import check_t4_halfrank_moving_cyclic_scale_layer as moving_cyclic_layer_check
import check_t4_roy_adapted_metrized_stabilization as roy_metric_stabilization_check
import check_t4_r2_primary_literature_two_gap_audit as primary_two_gap_literature_check
import check_t4_filtered_bockstein_carry_interval as filtered_bockstein_check
import check_t4_compatible_pordering_minor_monge as compatible_pordering_check
import check_t4_deletion_contraction_pascal_tail_monge as pascal_tail_check
import check_t4_pascal_window_newton_strictness as newton_strictness_check
import check_t4_multibockstein_lcm_annihilator as multibockstein_check
import check_t4_actual_global_t2_weighted_gram_condition as global_t2_gram_check
import check_t2_actual_linearized_exterior_source_nogo as linearized_exterior_check
import check_t4_r2_conditional_total_assembly_sufficiency as conditional_assembly_check
import check_t4_r2_droc_actual_label_grammar_compilation as droc_grammar_check
import check_t4_absolute_elementary_droc_invariance as absolute_droc_check
import check_t4_r2_droc_scalar_minimal_dependency as scalar_dependency_check
import check_t4_direct_scalar_droc_coefficient_norm_bypass as scalar_bypass_check
import check_t4_r2_direct_affine_roy_owner_covering as affine_owner_covering_check
import check_t4_direct_affine_roy_owner_unimodular_completion as owner_completion_check
import check_t4_r2_adaptive_roy_owner_compiler as adaptive_owner_check
import check_t4_once_paid_factorial_commonroy_return as factorial_return_check
import check_t4_r2_adaptive_roy_row_escape as adaptive_row_escape_check
import check_t4_finite_window_log_staircase_annihilator as log_staircase_check
import check_t4_same_object_adaptive_coefficient_halo as adaptive_coefficient_halo_check
import check_t4_relation_dependent_adaptive_scalar_augmentation as relation_adaptive_scalar_check
import check_t4_log_staircase_common_projection as staircase_projection_check
import check_t4_r2_triple_ideal_packet_actual_consumer as triple_ideal_consumer_check
import check_t4_escape_smith_hom_compatibility as escape_hom_check
import check_t4_droc_owner_preservation_reconciliation as droc_owner_reconciliation_check
import check_t4_r2_relation_specialized_triple_ideal_orbit_jet as relation_triple_orbit_check
import check_t4_actual_arbitrary_relation_primitive_owner_split as actual_owner_split_check
import check_t4_global_zerowindow_antidifference_chain as global_antidifference_check
import check_t4_r2_arithmetic_tangential_roy_frame_trace_height as tangential_trace_check
import check_t4_r2_shared_owner_determinant_trace_line as shared_owner_line_check
import check_t4_global_zerowindow_bridge_multifamily as global_bridge_multifamily_check
import check_t4_relative_droc_unimodular_extension as relative_droc_check
import check_t4_r2_h3_relation_conditioned_determinant_line as relation_determinant_line_check
import check_t4_global_bridge_annihilator_criterion as global_bridge_criterion_check
import check_t4_first_six_total_target_to_roy_halo as first_six_roy_halo_check
import check_t4_r2_anchored_jet_determinant_model_metric as anchored_jet_metric_check
import check_t4_halfrank_delta_cyclic_module_maximal_image as delta_cyclic_image_check
import check_t4_actual_r2_b3_direct_target_relative_droc as direct_b3_droc_check
import check_t4_iwasawa_global_bridge_control as iwasawa_bridge_control_check
import check_t4_actual_source_bivariate_iwasawa_r2_provider as bivariate_iwasawa_provider_check
import check_schanuel_iwasawa_tower_actualroy_divisor_separation as iwasawa_divisor_separation_check
import check_schanuel_marked_biplace_iwasawa_smith_framework as marked_biplace_iwasawa_check
import check_mbist_marked_higher_fitting_smith as marked_higher_fitting_smith_check
import check_t4_fixed_b_q_tower_control as fixed_b_q_tower_check
import check_t4_fixed_q_node_tower_deletion_control as fixed_q_node_tower_check
import check_t4_p_power_residual_iwasawa_variable as ppower_iwasawa_variable_check
import check_mbist_marked_pro_smith_envelope as marked_pro_smith_check
import check_t4_fixed_q_prequotient_transfer_obstruction as prequotient_transfer_check
import check_t4_fixed_q_enlarged_edge_correspondence as enlarged_edge_check
import check_t4_pdenominator_transfer_height_budget as pdenominator_budget_check
import check_mbist_endpoint_edge_mapping_cone as edge_mapping_cone_check
import check_t4_fixed_anchor_long_memory_stabilization as long_memory_check
import check_schanuel_rational_edge_memory_biplace_tower as rembt_check
import check_rembt_parameter_denominator_budget as rembt_parameter_budget_check
import check_rembt_varying_qt_divided_power_mahler_edge as rembt_qt_edge_check
import check_t4_varying_qt_rational_edge_correspondence as rembt_finite_correspondence_check
import check_rembt_marked_rank_one_chain_lift as rembt_rank_one_lift_check
import check_rembt_diagonal_positive_pair_terminal_map as rembt_diagonal_terminal_check
import check_bhargava_chabert_finite_hasse_alpha_eta as bhargava_hasse_check
import check_rembt_cyclic_derivative_strict_tor as rembt_cyclic_tor_check
import check_rembt_confluent_scale_translation_bridge as rembt_scale_translation_check
import check_t4_actual_roy_edge_same_object_attachment as actual_roy_edge_check
import check_schanuel_marked_orbit_homotopy_pullback as mohp_check
import check_rembt_confluent_scale_translation_literature_consistency as rembt_scale_literature_check
import check_rembt_adjacent_derivative_success_chain as rembt_success_chain_check
import check_t4_first_finite_actual_mohp_prototype as actual_mohp_prototype_check
import check_rembt_relative_unit_step_orbit_calculus as relative_orbit_check
import check_t4_relative_node_adjunction_actual_orbit_edge as relative_node_edge_check
import check_rembt_cs2_roy_wronskian_conormal_supplier as cs2_supplier_check
import check_rembt_global_exterior_spectral_discriminant as gesd_check
import check_rembt_fixed_diagonal_pregular_smith as fixed_diagonal_smith_check
import check_rembt_gesd_hciz_trace_cap_nogo as hciz_trace_cap_check
import check_t4_hnf_relative_mark_attachment_and_k2_owner as hnf_relative_attachment_check
import check_biconfluent_hciz_factorial_owner_split as hciz_owner_split_check
import check_rembt_global_schur_divided_power_endpoint as global_schur_endpoint_check
import check_t4_multilevel_theta_virtual_node_capacity as theta_virtual_node_check
import check_rembt_schur_rees_tail_defect_complex as schur_rees_tail_check
import check_rubinstein_rh_v2_methodology_schanuel_audit as rubinstein_rh_check
import check_t4_selected_pn_relative_edge_congruence_escape as selected_pn_edge_check
import check_rembt_theta_small_family_slope as theta_family_slope_check
import check_t4_rubinstein_height2_roy_formal_group as roy_height2_check
import check_rembt_selected_pn_targeted_character_large_sieve as selected_tls_check
import check_t4_inhomogeneous_affine_congruence_roy_selection as affine_roy_selection_check
import check_t4_filtered_seed_multiplication_uniform_smith as filtered_seed_uniform_check
import check_rembt_mod16_scale_translation_code_spectral as mod16_code_spectral_check
import check_t4_shrunk_packet_mod16_covering_code as shrunk_packet_code_check
import check_t4_origin_filter_dense_block_code as origin_filter_block_code_check
import check_t4_h12_direct_target_span_compiler as h12_direct_span_check
import check_t4_shrunk_roy_mod2_span_transference as shrunk_mod2_span_check
import check_t4_filtered_lattice_explicit_mod16_basis as filtered_lattice_basis_check
import check_t4_active_box_filtered_template_capacity as active_template_capacity_check
import check_t4_filtered_seed_actual_roy_body_feasibility as actual_seed_feasibility_check
import check_t4_actual_roy_observation_polar_poisson_incidence as actual_observation_poisson_check
import check_t4_hurwitz_null_mask_bockstein_lift as hurwitz_bockstein_check
import check_t4_singlelevel_congruence_hermite_pade_roy_incidence as singlelevel_incidence_check
import check_t4_exponential_jet_2primary_bockstein_recurrence as jet_bockstein_recurrence_check
import check_langlands_arithmetic_geometry_mu_mark_audit as langlands_arithmetic_geometry_check
import check_t4_stirling_layer_smith_content_and_last_minimum as stirling_last_minimum_check
import check_t4_bost_slope_actual_jet_kernel as bost_slope_jet_check
import check_condensed_solid_schanuel_gate as condensed_solid_check
import check_t4_valuated_matroid_hereditary_pluecker_slope_nogo as valuated_matroid_slope_check
import check_t4_2saturated_exponential_profile_packet as profile_packet_check
import check_t4_minimum_2adic_basis_fundamental_circuit_packet as minimum_basis_packet_check
import check_t4_actual_jet_roy_gauge_hereditary_tau_counterexample as actual_jet_tau_check
import check_stepanov_exponential_chebyshev_schanuel as stepanov_chebyshev_check
import check_t4_primitive_support_exchange_bockstein_closure as profile_bockstein_closure_check
import check_t4_bost_hn_exterior_stepanov_semistability as bost_hn_stepanov_check
import check_t4_adapted_hn_flag_minimum_basis_circuit as adapted_hn_flag_check
import check_t4_theta_smoothed_adelic_equilibrium_profile as theta_equilibrium_check
import check_t4_theta_prefix_stepanov_multiplication_nogo as theta_prefix_nogo_check
import check_t4_theta_prefix_composition_same_map as theta_prefix_composition_check
import check_harmonic_automorphic_schanuel_audit as harmonic_automorphic_check
import check_t4_su2_diagonal_binomial_residue as su2_boundary_check
import check_t4_stationary_transfer_2primary_iwasawa_marker as stationary_2primary_check
import check_t4_stationary_transfer_redundancy_threshold as redundancy_threshold_check
import check_t4_sobolev_gram_bivariate_symbol as sobolev_symbol_check
import check_t4_sobolev_boundary_block_symbol as sobolev_boundary_check
import check_t4_fraction_free_exterior_recurrence as exterior_recurrence_check
import check_t4_git_operator_capacity_exterior_inequality as operator_capacity_check
import check_frontier_arithmetic_geometry_schanuel_gate_audit as frontier_geometry_check
import check_t4_uniform_quotient_theta_local_clt as quotient_theta_check
import check_t4_capacity_tail_transfer_c2_c3 as capacity_tail_check
import check_t4_literal_jet_wrapped_energy_inverse as wrapped_inverse_check
import check_t4_smith_fourier_major_minor_arcs as smith_arcs_check
import check_t4_direct_rankone_diophantine_barrier as rankone_barrier_check
import check_t4_mesoscopic_local_packet_rational_span as local_packet_span_check
import check_t4_redundant_hermite_frame_local_reconstruction as redundant_frame_check
import check_t4_translation_forney_kernel_code as forney_code_check
import check_t4_matrix_channel_coupling_denominator as matrix_channel_check
import check_t4_minimal_window_forney_smith_covolume as minimal_forney_covolume_check
import check_schanuel_missing_inequality_classification as missing_inequality_classification_check
import check_t4_special_congruence_breaker_toeplitz_nogo as special_breaker_nogo_check
import check_t4_multiwindow_exceptional_state_observability as multiwindow_observability_check
import check_t4_threefold_bockstein_diagonal_matching as threefold_diagonal_check
import check_t4_natural_double_breaker_transverse_jet as transverse_breaker_check
import check_t4_canonical_short_space_cross_window as canonical_shell_check
import check_t4_cross_diagonal_second_bockstein_fan as second_bockstein_fan_check
import check_t4_spencer_normal_coupler_contact as spencer_normal_coupler_check
import check_t4_shell_threshold_dual_escape as shell_dual_escape_check
import check_t4_higher_cross_diagonal_bockstein_fan as higher_bockstein_fan_check
import check_t4_spencer_active_principal_height as spencer_active_height_check
import check_frontier_tool_missing_inequality_routing as frontier_tool_routing_check
import check_t4_external_directional_escape_toeplitz_siegel_audit as external_escape_check
import check_t4_spencer_unit_normal_gain as spencer_unit_gain_check
import check_t4_h3_global_hermite_pade_staircase as h3_staircase_check
import check_t4_matrix_spencer_contact_ideal_primorial as matrix_spencer_primorial_check
import check_t4_h3_newton_log_confluent_endpoint as h3_newton_log_check
import check_t4_matrix_spencer_rational_content_saturation as matrix_spencer_content_check
import check_t4_raw_jet_primorial_dual_nosemistability as raw_jet_primorial_check
import check_t4_ordinary_endpoint_zero_threshold_scan as ordinary_threshold_check
import check_t4_h3_integer_log_staircase_seed_shift as h3_seed_shift_check
import check_t4_alternative_integral_owner_feasibility as alternative_owner_check
import check_t4_h3_exponential_pade_seed_content as exponential_seed_content_check
import check_t4_primorial_transverse_hierarchy as primorial_hierarchy_check
import check_t4_primorial_hn_core_codimensional_consumer as codimensional_consumer_check
import check_t4_h3_all_s_primitive_content_residue as all_s_content_check
import check_t4_multilevel_primorial_wronskian_rank as multilevel_wronskian_check
import check_t4_h3_small_prime_confluent_block as small_prime_confluent_check
import check_t4_multilevel_full_short_dual_frontier as full_frontier_check
import check_t4_codimensional_marked_incidence as marked_incidence_check
import check_t4_staircase_kernel_covolume_schur_smith_gram as staircase_covolume_check
import check_t4_h3_p2_multilevel_residue_lift as p2_residue_lift_check
import check_t4_variable_good_affine_augmented_bockstein as variable_bockstein_check
import check_t4_staircase_dyadic_sobolev_gram_terminal as dyadic_sobolev_check
import check_t4_full_frontier_fitting_bockstein as fitting_bockstein_check
import check_t4_h3_global_half_quadratic_primitive as half_quadratic_primitive_check
import check_t4_dyadic_same_object_q2_false as dyadic_q2_false_check
import check_t4_h3_finite_height_crt_companion as finite_height_crt_check
import check_t4_linear_multiauxiliary_roy_exterior_provider as linear_multiauxiliary_check
import check_t4_cutoff_free_primorial_corrected_excess as cutoff_free_primorial_check
import check_t4_h3_endpoint_height_barrier as endpoint_height_barrier_check


ROOT = Path(__file__).resolve().parents[1]


def require(path: str, tokens: tuple[str, ...]) -> None:
    text = (ROOT / path).read_text(encoding="utf-8")
    for token in tokens:
        assert token in text, (path, token)


def determinant(B: int, q: int) -> sp.Expr:
    n = B + 1
    qq = sp.Integer(q)
    D = sp.Matrix(
        n,
        n,
        lambda i, j: (
            0 if i == j else sp.Rational(i - j, 1) / (qq ** (i - j) - 1)
        ),
    )
    one = sp.ones(n, 1)
    return sp.cancel(sp.Matrix.hstack(*(D**k * one for k in range(n))).det())


def product_candidate(B: int, q: int) -> sp.Expr:
    qq = sp.Integer(q)
    value = (-1) ** (B * (B + 1) // 2)
    value *= (qq - 1) ** (B * (B**2 - 1) // 3)
    for k in range(2, B + 1):
        q_integer = (qq**k - 1) / (qq - 1)
        value *= q_integer ** (2 * (B - k + 1) * (B - 2 * k + 1))
    return sp.cancel(value)


def main() -> None:
    require(
        "T4-GROWING-ADELIC-LOG-PADE-OBSTRUCTION-AUDIT.md",
        (
            "GROWING ADELIC LOG APPROXIMATION BOUND:          PROVED BY PADE",
            "log H(b) >= (1/2-o(1))Tn log3",
            "H(x)^A<=H(b)",
            "SAME-ORDER o(Tn) CONORMAL COMPRESSION:           IMPOSSIBLE",
            "SCHANUEL PROVED:                                FALSE",
        ),
    )
    require(
        "T4-STABLE-TOP-CONORMAL-AFFINE-SLICE-AUDIT.md",
        (
            "LITERAL_TAU_EQUALS_ONE_AFFINE_SLICE:                 MAY_BE_EMPTY",
            "ACTIVE_IDEAL_EXCLUSION_EXPONENT_GAP:                 MINUS_ONE_HALF",
            "AffineConormalRoySelection(N)",
            "STABLE_TOP_CONORMAL_SHORTBODY_SURVIVAL:              OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-TWOLEVEL-HNF-CHRISTOFFEL-RATIO-AUDIT.md",
        (
            "UNIFORM POWER-WEIGHTED UPPER BOUND:                 PROVED",
            "TWO-NODE CONFLUENT CHRISTOFFEL RATIO REDUCTION:      EXACT",
            "DIRECT COPRIME TOP-FACTOR BEZOUT:                    CRITICAL_THETA_T",
            "TWO-LEVEL HNF-PROJECTOR COERCIVITY:                  OPEN_EXPLICIT_RATIO",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-HERMITE-RESIDUE-KERNEL-BASIS-AUDIT.md",
        (
            "HERMITE RESIDUE BASIS OF ker_Q O:                  PROVED",
            "PROJECTOR FROM RESIDUE BASIS:                      EXACT",
            "RESIDUE DENOMINATORS ARE FREE IN THE LATTICE:      FALSE",
        ),
    )
    require(
        "T4-MESOSCOPIC-LOCAL-PACKET-RATIONAL-SPAN-AUDIT.md",
        (
            "LOCAL_SHORT_SUBSPACE_CODIMENSION_BOUND:             PROVED",
            "M_INDEPENDENT_TARGET_SCALE_LOCAL_VECTORS:           PROVED",
            "SHORT_PACKET_GLOBAL_SPAN_EQUIVALENT_TO_TOEPLITZ_RANK: PROVED",
            "ZK_F_T_MINUS_K_PROPER_STABLE_CHANNEL:               PROVED",
            "Z_W_A_REFLECTION_CLOSURES_FORCE_FULL_CHANNEL_RANK:  FALSE",
            "FILTRATION_BREAKING_B_OPERATOR_PRESERVES_F_T:       PROVED",
            "B_ITERATION_BUDGET_CLOSES_CURRENT_MISSING_CHANNELS: FALSE",
            "M_X_DELTA_R_SUBLINEAR_SPECTRAL_BREAKER:             IMPOSSIBLE",
            "ACTIVE_SHORT_PACKET_TOEPLITZ_CONTROLLABILITY:       OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-REDUNDANT-HERMITE-FRAME-LOCAL-RECONSTRUCTION-AUDIT.md",
        (
            "TWO_OVERLAPPING_FULL_RANK_WINDOWS_SPAN_GLOBAL_KERNEL: PROVED",
            "BV_SHORT_FRAME_EXCEPTIONAL_DIMENSION_POWER:           17/10",
            "MINIMAL_BALANCED_WINDOW_CIRCUIT_HEIGHT:                exp(Omega(T))",
            "LARGER_WINDOW_EXCEPTIONAL_STATE_ELIMINATION:           OPEN",
            "SCHANUEL_PROVED:                                       FALSE",
        ),
    )
    require(
        "T4-TRANSLATION-FORNEY-KERNEL-CODE-AUDIT.md",
        (
            "JET_KERNEL_IS_A_TRANSLATION_CONVOLUTIONAL_CODE:      PROVED",
            "FORNEY_INDICES:                                      floor(T/m),ceil(T/m)",
            "SHIFTS_OF_FORNEY_GENERATORS_FORM_Q_BASIS:            PROVED",
            "SHORT_FORNEY_HEIGHT_IMPLIES_RANK_ONE_GATE:           PROVED",
            "CANONICAL_EXTRAPOLATION_GENERATOR_LOG_HEIGHT:        Omega(T)",
            "CANONICAL_FORNEY_BASIS_CLOSES_ACTIVE_GATE:           FALSE",
            "ACTIVE_PRIMITIVE_FORNEY_HEIGHT_O_N:                  OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-MATRIX-CHANNEL-COUPLING-DENOMINATOR-AUDIT.md",
        (
            "O_R_LOWERS_R_ADDITIVE_CHANNELS:                     PROVED",
            "RESTRICTED_OPERATOR_DENOMINATOR_LOG_LOWER_BOUND:    Theta(r)",
            "ACTIVE_R_EQUALS_N_23_OVER_20_IS_SUBCRITICAL:        FALSE",
            "SPECIAL_CONGRUENCE_SHORT_PACKET_TOEPLITZ_RANK:      OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-MINIMAL-WINDOW-FORNEY-SMITH-COVOLUME-AUDIT.md",
        (
            "MINIMAL_WINDOW_LOG_COVOLUME_OVER_RANK_OMEGA_T:             PROVED",
            "MINIMAL_WINDOW_EXP_oN_INTEGRAL_RATIONAL_FRAME:             IMPOSSIBLE",
            "LARGER_WINDOW_EXCEPTIONAL_STATE_ELIMINATION:               OPEN",
            "SCHANUEL_PROVED:                                            FALSE",
        ),
    )
    require(
        "T4-SPECIAL-CONGRUENCE-BREAKER-TOEPLITZ-NOGO-AUDIT.md",
        (
            "ONE_BREAKER_OUTPUTS_SHARE_M_R_FACTOR:                PROVED",
            "ONE_BREAKER_TOEPLITZ_RANK_DEFICIT:                   (r-1)B+m-T",
            "ACTIVE_ONE_BREAKER_SPECIAL_PACKET_FULL_RANK:         FALSE",
            "MULTIBREAKER_FINITE_BEZOUT_CERTIFICATE:              SUFFICIENT",
            "REFLECTED_PAIR_QUOTIENT_LENGTH:                      2r-2",
            "ADJACENT_TAYLOR_PAIR_QUOTIENT_LENGTH:                r",
            "ACTIVE_TWO_BREAKER_MULTIPLIER_DIMENSION_SCREEN:       PASSES",
            "ACTIVE_MULTIBREAKER_CERTIFICATE:                     OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-MULTIWINDOW-EXCEPTIONAL-STATE-OBSERVABILITY-AUDIT.md",
        (
            "THIRD_WINDOW_CLOSES_IFF_EXCEPTIONAL_MAP_SURJECTIVE:  PROVED",
            "LOCAL_CODIMENSION_BOUNDS_FORCE_OBSERVABILITY:         FALSE",
            "ALIGNED_RATIONAL_EXCEPTION_FOR_ANY_FINITE_WINDOW_SET: PROVED",
            "CROSS_WINDOW_SHORT_SPACE_OBSERVABILITY:               OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-THREEFOLD-BOCKSTEIN-DIAGONAL-MATCHING-AUDIT.md",
        (
            "FIXED_TOTAL_ORDER_NEWTON_MATCHING:                  CLASSIFIED",
            "ONE_DIAGONAL_ALL_ENDPOINT_ABSORPTION:               iff T<=M+min(M,q-1)",
            "ONE_DIAGONAL_PROVES_THREEFOLD_REDUNDANCY:           FALSE",
            "THREEFOLD_PROOF_REQUIRES_CROSS_DIAGONAL_BOCKSTEIN: TRUE",
            "THREEFOLD_REDUNDANCY_ODDNESS_THEOREM:              OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-NATURAL-DOUBLE-BREAKER-TRANSVERSE-JET-NOGO-AUDIT.md",
        (
            "TRANSVERSE_ROWS_INDEPENDENT_MOD_LONGITUDINAL_ROWS:  PROVED",
            "REFLECTED_PAIR_FULL_TOEPLITZ_RANK:                  FALSE",
            "ADJACENT_PAIR_FULL_TOEPLITZ_RANK:                   FALSE",
            "DOUBLE_BREAKER_RANK_DEFICIT_LOWER_BOUND:            r",
            "SPECIAL_CONTENT_REPAIRS_TRANSVERSE_DEFICIT:          FALSE",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-CANONICAL-SHORT-SPACE-CROSS-WINDOW-AUDIT.md",
        (
            "TWO_THRESHOLD_SHELL_OBSERVABILITY_RANK_FORMULA:       PROVED",
            "LITERAL_CANONICAL_H2_6_GLOBAL_SHIFT_RANK:              8_OF_9",
            "LITERAL_CANONICAL_H2_8_GLOBAL_SHIFT_RANK:              9_OF_9",
            "TRANSLATION_AND_OVERLAP_FORCE_CANONICAL_OBSERVABILITY: FALSE",
            "ACTIVE_SHELL_OBSERVABILITY_MINOR:                      OPEN",
            "SCHANUEL_PROVED:                                       FALSE",
        ),
    )
    require(
        "T4-CROSS-DIAGONAL-SECOND-BOCKSTEIN-FAN-AUDIT.md",
        (
            "TWO_DIAGONAL_SECOND_BOCKSTEIN_FAN:                PROVED",
            "FIRST_ADDITIVE_OVERRUN_ENDPOINT_EQUALITY:          PROVED",
            "PROTOTYPE_6_6_12_LITERAL_JET_EQUALITY:             PROVED",
            "FACTOR_THREE_SOURCE:                               LOGARITHMIC_QUADRATIC_CARRY",
            "GENERAL_THREEFOLD_REDUNDANCY_ODDNESS_THEOREM:      OPEN",
            "SCHANUEL_PROVED:                                   FALSE",
        ),
    )
    require(
        "T4-SPENCER-NORMAL-COUPLER-CONTACT-CLASSIFICATION-AUDIT.md",
        (
            "FORMAL_CONTACT_CLASSIFICATION:                      NECESSARY_AND_SUFFICIENT",
            "SPENCER_COUPLER_PRESERVES_F_T:                       PROVED",
            "SPENCER_COUPLER_CAN_GENERATE_TRANSVERSE_JETS:        PROVED_IN_STABLE_RANGE",
            "ACTIVE_TYPED_SUBCRITICAL_HEIGHT:                     OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-SHELL-THRESHOLD-DUAL-ESCAPE-AUDIT.md",
        (
            "WINDOW_OBSERVABILITY_MINMAX_THRESHOLD:              PROVED",
            "COVOLUME_MEAN_CONTROLS_ESCAPE_RADIUS:                FALSE",
            "LITERAL_CANONICAL_OBSERVABILITY_THRESHOLD_SQUARED:  8",
            "ACTIVE_SHELL_OBSERVABILITY_MINOR:                    OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-HIGHER-CROSS-DIAGONAL-BOCKSTEIN-FAN-AUDIT.md",
        (
            "H1_MAXIMAL_FAN_INTEGRAL_CONTRACTION:                PROVED",
            "H2_MAXIMAL_FAN_2LOCAL_CONTRACTION:                  PROVED",
            "H3_MAXIMAL_FAN_2LOCAL_CONTRACTION:                  FALSE",
            "GENERAL_THREEFOLD_REDUNDANCY_ODDNESS_THEOREM:       OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-SPENCER-ACTIVE-SCALE-PRINCIPAL-IDEAL-HEIGHT-AUDIT.md",
        (
            "SINGLE_SPENCER_FULL_TOEPLITZ_RANK:                  FALSE",
            "ACTIVE_STABLE_RANGE_DEFICIT_POWER:                  7/4",
            "HOMOGENEOUS_CONTACT_INTEGER_HEIGHT:                 exp(o(N))",
            "TRANSVERSE_ACTIVE_NORMALIZED_HEIGHT:                UNRESOLVED",
            "MULTI_MULTIPLIER_MATRIX_SPENCER_REQUIRED:            TRUE",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "FRONTIER-TOOL-LIST-MISSING-INEQUALITY-ROUTING-AUDIT.md",
        (
            "ARCHIMEDEAN_DIRECTIONAL_ESCAPE_GATE:                 OPEN",
            "FINITE_PLACE_SECOND_FAN_GATE:                        OPEN",
            "INHOMOGENEOUS_SIEGEL_OUTSIDE_SUBSPACE_IS_SUBCRITICAL: FALSE",
            "PRISMATIC_OR_NYGAARD_STRUCTURE_ON_LITERAL_JETS:      NOT_CONSTRUCTED",
            "AX_SCHANUEL_IMPLIES_NUMBER_SCHANUEL:                  FALSE",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-EXTERNAL-DIRECTIONAL-ESCAPE-TOEPLITZ-SIEGEL-AUDIT.md",
        (
            "GENERAL_AVOIDANCE_HEIGHT_USES_FULL_SUBSPACE_HEIGHT:     YES",
            "AVOIDANCE_FULL_HEIGHT_DEPENDENCE_IS_SHARP:              YES",
            "FORNEY_THEORY_SUPPLIES_INTEGER_COEFFICIENT_HEIGHT:      NO",
            "ARITHMETIC_NULLSTELLENSATZ_RETURNS_UNIT_IDENTITY:       NO",
            "DIRECT_EXTERNAL_RHO_OBS_SUPPLIER:                       NOT_FOUND",
            "CONDITIONAL_ARITHMETIC_UNIMODULAR_COMPLETION_ROUTE:     OPEN",
            "SCHANUEL_PROVED:                                        FALSE",
        ),
    )
    require(
        "T4-SPENCER-UNIT-NORMAL-GAIN-REDUCTION-AUDIT.md",
        (
            "TRANSVERSE_RANK_REQUIRES_R_NORMALIZED_GAIN_JETS:     FALSE",
            "TRANSVERSE_RANK_REQUIRES_NONZERO_CONSTANT_GAIN:      TRUE",
            "TRANSVERSE_CONVOLUTION_DETERMINANT:                  a0^r",
            "MINIMUM_LINEAR_EXISTENCE_ROW_COUNT:                  T+1",
            "ACTIVE_GAIN_SMITH_INDEX_CONTROL:                     OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-H3-GLOBAL-HERMITE-PADE-STAIRCASE-AUDIT.md",
        (
            "H3_LITERAL_SMITH_EQUALITY_Q4_TO_Q8:                 VERIFIED",
            "H3_SHORT_INTEGER_ENDPOINT_CERTIFICATES:             VERIFIED",
            "H3_6_6_15_EXPLICIT_CERTIFICATE:                     PROVED",
            "H3_FIXED_WIDTH_MAXIMAL_FAN:                         IMPOSSIBLE",
            "H3_PARAMETERIZED_GLOBAL_STAIRCASE_FORMULA:          OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-CONFLUENT-BARYCENTRIC-CHRISTOFFEL-RECURRENCE-AUDIT.md",
        (
            "CONFLUENT BARYCENTRIC KERNEL BASIS:                 PROVED",
            "FRACTION-FREE CHRISTOFFEL RECURRENCE:               PROVED",
            "HNF-NORMALIZED INTEGER RICCATI RECURRENCE:           PROVED",
            "TOP-FACTOR ADJACENT-EXTERIOR CANCELLATION:           OPEN_EXPLICIT_DIVISIBILITY",
            "83*193*311 / [2^2*3^5*5*13*2081]",
        ),
    )
    require(
        "T4-ORIGIN-CONTENT-INCREMENT-SUBCRITICAL-AUDIT.md",
        (
            "LARGE_PRIME_CHARACTERISTIC_INCREMENT:              PROVED",
            "LARGE_PRIME_ORIGIN_CONTENT_SUBCRITICAL:             PROVED",
            "SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL:             OPEN",
            "ORIGIN_CONTENT_INCREMENT_SUBCRITICAL:               NOT_PROVED",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-SMALLPRIME-ORIGIN-CONTENT-STABILITY-AUDIT.md",
        (
            "FINITE_DIFFERENCE_ENDPOINT_BLOCK:                  PROVED",
            "PADIC_TAYLOR_BOUNDARY_FILTRATION:                  PROVED",
            "SMALL_PRIME_HALF_RANK_STABILITY:                   FALSE",
            "INITIAL_DERIVATIVE_LOAD_FORMULA:                   FALSE",
            "SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL:            NOT_PROVED",
        ),
    )
    require(
        "T4-SMALLPRIME-HALFRANK-STABILITY-COUNTEREXAMPLE-AUDIT.md",
        (
            "DUAL_JET_LATTICE_DETERMINANTAL_DIVISOR_IDENTITY:    PROVED",
            "EXPLICIT_PRODUCT_POLYNOMIAL_CERTIFICATE:            PROVED",
            "SMALL_PRIME_HALF_RANK_STABILITY:                    FALSE",
            "SMALL_PRIME_ZERO_INCREMENT_HIGH_MULTIPLICITY:       FALSE",
            "HIGH_MULTIPLICITY_FACTORIAL_QUOTIENT_DIVISIBILITY:  FALSE",
        ),
    )
    require(
        "T4-MULTILEVEL-FULLRETURN-VERSUS-TOPCONORMAL-SURVIVAL-AUDIT.md",
        (
            "ACTIVE_FULL_RETURN_SHORTBODY_SURVIVAL:             PROVED",
            "FULL_RETURN_SURVIVAL_IMPLIES_TOP_CONORMAL_SURVIVAL: FALSE",
            "COMMON_TOP_CONORMAL_KERNEL_WITH_NONZERO_RETURN:     PROVED",
        ),
    )
    require(
        "T4-CROSS-H-BOUNDARY-CANCELLATION-AUDIT.md",
        (
            "CROSS_H_COMPLETE_BOUNDARY_CANCELLATION_RANK:     AT_MOST_A",
            "BOUNDARY_DIRECTIONS_REQUIRED_FOR_FULL_MINOR:     AT_LEAST_R_MINUS_A",
            "TRIANGULAR_DIFFERENCE_ALONE_CLOSES_PRODUCT:      FALSE",
            "LABEL_COMPATIBLE_BOUNDARY_ESTIMATE:               OPEN",
        ),
    )
    require(
        "T4-ALPOGE-CLAUDE-THETA-CHAIN-INTERFACE-AUDIT.md",
        (
            "PrimeDerivativeAdelicPairingBridge",
            "AdelicPairingToPrimeDerivative",
            "finite_gain",
            "archimedean_same_map",
            "strict_budget",
        ),
    )
    require(
        "T4-BOUNDARY-ADELIC-COVOLUME-AUDIT.md",
        (
            "SAME_MINOR_LABELLED_FACTOR:                       EXACT",
            "GRAM_CAUCHY_BINET_LEDGER:                         EXACT",
            "PURE_LATTICE_SUBCRITICAL_INDEX_TRANSFORM:         IMPOSSIBLE",
            "ROY_ANALYTIC_PAIRING_GAIN:                        OPEN",
            "TAUTOLOGICAL_BETA_INVERSE_METRIC_GAIN:            EXACTLY_CANCELLED",
        ),
    )
    require(
        "T4-PADE-THETA-CHAIN-ANISOTROPIC-BRIDGE-AUDIT.md",
        (
            "SCALAR_PADE_SAME_OBJECT_BRIDGE:                    PROVED",
            "FUNCTORIAL_PADE_THETA_LIFT_SUBCRITICAL:            IMPOSSIBLE",
            "NONFUNCTORIAL_HERMITE_PADE_BOUNDARY_FRAME:         OPEN",
        ),
    )
    require(
        "T4-QH-EH-ANISOTROPIC-ROY-METRIC-INTERFACE-AUDIT.md",
        (
            "ESSENTIAL_BOUNDARY_QUOTIENT_DIMENSION:             AT_LEAST_R_MINUS_A",
            "CURRENT_T2_GRAM_ACTION_ON_Y_I_BD:                  NOT_TYPED",
            "FIRST_CROSS_OBJECT_FAILURE:                        BOUNDARY_TO_T2_BASED_MAP",
            "ANISOTROPIC_ROY_BOUNDARY_REALIZATION:              OPEN",
        ),
    )
    require(
        "T4-BOUNDARY-ROY-ADELIC-QUOTIENT-BUNDLE-AUDIT.md",
        (
            "INTRINSIC_BOUNDARY_ADELIC_BUNDLE:                 CONSTRUCTED",
            "BOUNDARY_RANK_ON_SAME_OBJECT:                     AT_LEAST_R_MINUS_A",
            "FINITE_LOCAL_LATTICE_FORMULA:                     EXACT_TROPICAL_PLUCKER",
            "FINITE_NORM_AND_NONVANISHING_SAME_OBJECT:          PROVED",
            "ROY_ARCHIMEDEAN_SMALLNESS_ON_BOUNDARY_QUOTIENT:   OPEN",
        ),
    )
    require(
        "T4-EISENSTEIN-PISOT-RESTRICTION-SCALARS-AUDIT.md",
        (
            "H_LAYER_BLOCK_SMITH_ACCUMULATION:              PROVED",
            "ACTUAL_BLOCK_RANK_R_VALUATION:                 PROVED",
            "SMALL_CONJUGATE_GALOIS_NORM_SURPLUS:           NONE",
            "AUTOMATIC_RESTRICTION_SCALARS_BRIDGE:          NO_GO_AS_STATED",
            "PISOT_LAYER_WITH_NEW_LARGE_PLACE_CANCELLER:    OPEN",
        ),
    )
    require(
        "T4-RANDOM-EXTERIOR-SAME-MINOR-SELECTION-AUDIT.md",
        (
            "ADAPTIVE_QUOTIENT_EXTERIOR_FUNCTIONAL:          BASIS_INVARIANT",
            "CONDITIONAL_SAME_MINOR_SELECTION:               PROVED",
            "UNCONDITIONAL_VOLUME_DPP_BALANCE:               FALSE_IN_GENERAL",
            "ADAPTIVE_BOUNDARY_JOINT_MOMENT_PROVIDER:        OPEN",
            "SCHANUEL_PROVED:                                FALSE",
        ),
    )
    require(
        "T4-BOUNDARY-CHRISTOFFEL-COVARIANCE-KERNEL-AUDIT.md",
        (
            "ACTUAL_THETA_FIXED_QUOTIENT_KERNEL:                 CONSTRUCTED",
            "IID_EXTERIOR_SECOND_MOMENT:                         EXACT_COVARIANCE_FORMULA",
            "CHRISTOFFEL_CAUCHY_BINET_OPERATOR_IDEAL:             SAME_FUNCTIONAL",
            "AMBIENT_BOUNDARY_ENERGY_UPPER_BOUND:                 PROVED_BY_COMPRESSION",
            "BOUNDARY_CHRISTOFFEL_JOINT_KERNEL_PROVIDER:          OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-RIVOAL-MULTIPLE-ORTHOGONAL-BOUNDARY-NOGO-AUDIT.md",
        (
            "RIVOAL_SMALL_OBJECT_EQUALS_ACTUAL_THETA:         FALSE",
            "FIXED_QUOTIENT_METRIC_CHANGED:                   FALSE",
            "STRICT_BUDGET_FROM_RIVOAL:                       NOT_AVAILABLE",
            "BOUNDARY_ROY_ANALYTIC_ESTIMATE:                  OPEN",
            "SCHANUEL_PROVED:                                 FALSE",
        ),
    )
    require(
        "T4-SMALLPRIME-HASSE-RESIDUAL-REDUCTION-AUDIT.md",
        (
            "ORDINARY_TO_HASSE_CHARACTERISTIC_ERROR:             PROVED",
            "SMALLPRIME_REDUCTION_TO_HASSE_RESIDUAL:             PROVED",
            "HASSE_LARGE_PRIME_RESIDUE_VANISHING:                PROVED",
            "HASSE_SHALLOW_RESIDUE_TREE_STABILITY:                PROVED",
            "HASSE_INITIAL_DERIVATIVE_LOAD_FORMULA:               FALSE",
            "HASSE_RESIDUAL_LOG_DEPTH_BOUND:                     OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-SMALLPRIME-HASSE-SATURATED-LAYER-AUDIT.md",
        (
            "HASSE_CHARACTERISTIC_AS_SATURATED_LAYER_DEPTH:       PROVED",
            "HASSE_ENDPOINT_GAIN_AS_LOST_LAYER_COUNT:             PROVED",
            "NAIVE_INTEGRAL_ZERO_POLYNOMIAL_LAYER_MODEL:           FALSE",
            "ARBITRARY_DERIVATIVE_MINORS_RETAINED_BY_SATURATION:   PROVED",
            "HASSE_SATURATED_LAYER_EXCHANGE_LOG_BOUND:             OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-HASSE-LCM-DERIVATION-BRIDGE-AUDIT.md",
        (
            "TRUNCATED_LOG_DERIVATION_IDENTITY:                  PROVED",
            "ONE_DERIVATIVE_COMMON_CLEARING:                     LCM_1_TO_T",
            "ONE_DERIVATIVE_P_DEPTH:                             FLOOR_LOG_P_T",
            "FINITE_WINDOW_STABLE_UNDER_FORWARD_DIFFERENCE:      FALSE",
            "LCM_OPERATOR_DESCENDS_TO_SATURATED_ENDPOINT_QUOTIENT: OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-TRANSVERSE-HIGHER-CONORMAL-RETURN-AUDIT.md",
        (
            "TRANSVERSE_AXIS_FOR_EVERY_RELATION_PRIME:             PROVED",
            "HIGHER_CONORMAL_HASSE_READOUT:                        PROVED",
            "PRINCIPAL_LINE_RETURN_AFTER_FIXED_LOCALIZATION:       PROVED",
            "WHOLE_CONORMAL_GRADE_RETURN:                          FALSE_IN_GENERAL",
            "INTEGRAL_LCI_GRADED_CONORMAL_READOUT:                  PROVED",
            "AMBIENT_DIVIDED_DERIVATION_IS_INTEGRAL:                FALSE_IN_GENERAL",
            "TRANSVERSE_SCALAR_POWER_OWNER:                         OPEN",
            "SAME_OWNER_ROY_SMALL_EXTERIOR_RETURN:                  OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-SMALLPRIME-ENDPOINT-COLUMN-QUOTIENT-AUDIT.md",
        (
            "ENDPOINT_COLUMN_QUOTIENT_EXACT_SEQUENCE:             PROVED",
            "ENDPOINT_GAIN_EQUALS_TRUNCATION_KERNEL_LENGTH:       PROVED",
            "ENDPOINT_TRUNCATION_KERNEL_IS_CYCLIC:                PROVED",
            "GAIN_BOUNDED_BY_ENDPOINT_QUOTIENT_EXPONENT:          PROVED",
            "FLOOR_LOG_ENDPOINT_QUOTIENT_EXPONENT_BOUND:          FALSE",
            "CEIL_LOG_ENDPOINT_QUOTIENT_EXPONENT_BOUND:           FALSE",
            "SATURATED_LAYER_EXCHANGE_LOG_BOUND:                  OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-INTEGRAL-TRANSVERSE-CONORMAL-DIVISIBILITY-AUDIT.md",
        (
            "INTEGRAL_LCI_GRADED_CONORMAL_READOUT:                 PROVED",
            "CONORMAL_FACTORIAL_EXACT_DIVISIBILITY:                PROVED",
            "NEW_FACTORIAL_DENOMINATOR_ON_CONORMAL_GRADE:          FALSE",
            "AMBIENT_DIVIDED_DERIVATION_IS_INTEGRAL:               FALSE_IN_GENERAL",
            "PRINCIPAL_LINE_LOCALIZATION_HAS_FIXED_INTEGRAL_COST:  FALSE_IN_GENERAL",
            "RESTRICTED_ROY_GRADED_LATTICE_FACTORIZATION:          OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-MULTIAXIS-CONORMAL-RANK-HASSE-RETURN-AUDIT.md",
        (
            "ROY_AXIS_NORMAL_RANK_LOWER_BOUND:                    ELL_MINUS_D",
            "INDEPENDENT_TRANSVERSE_AXES:                         AT_LEAST_ELL_MINUS_D",
            "SYMMETRIC_HASSE_RETURNED_RANK:                       BINOMIAL_H_PLUS_R_MINUS_1",
            "MULTIAXIS_GENERIC_LCI_RETURN:                        PROVED",
            "INTEGRAL_JACOBIAN_MINOR_OWNER:                       OPEN",
            "SAME_OWNER_ROY_SMALL_MULTIAXIS_RETURN:               OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-MULTIAXIS-ROY-ATTACHMENT-COLLAPSE-AUDIT.md",
        (
            "MULTIAXIS_ROY_CHAIN_RULE:                             EXACT",
            "FIXED_NODE_TOTAL_ORDER_ANALYTIC_RANK:                AT_MOST_ONE",
            "AXIS_NODE_MIXED_DERIVATIVES:                         ZERO",
            "GENERIC_SYMMETRIC_CONORMAL_RANK_AUTOMATICALLY_ROY:   FALSE",
            "TENSORIZED_OR_MULTIVARIABLE_ROY_PROVIDER:             OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-FINITE-HASSE-ENDPOINT-LITERATURE-AUDIT.md",
        (
            "FARHI_GLOBAL_ONE_DERIVATIVE_LCM:                    PROVED",
            "BHARGAVA_MIXED_DIVIDED_DIFFERENCE_BASIS:            PROVED",
            "JOHNSON_ARBITRARY_SUBSET_RESIDUE_SHUFFLE:           PROVED",
            "FINITE_SET_ORDINARY_DERIVATIVE_HERMITE_GLUE:        PROVED",
            "NODEWISE_HASSE_EQUALS_MIXED_DIVIDED_DIFFERENCE:     FALSE",
            "CYCLIC_TRUNCATION_KERNEL_BOUND_IN_LITERATURE:        NOT_FOUND",
            "FACTORIAL_BASELINE_QUOTIENT_BOUND_IN_LITERATURE:    NOT_FOUND",
            "FINITE_WINDOW_SATURATED_LOG_BRIDGE:                 OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-ROY-PRINCIPAL-CONORMAL-BASED-FACTORIZATION-AUDIT.md",
        (
            "ROY_TO_PRINCIPAL_GRADED_FLAG:                         PROVED_IDENTITY",
            "SAME_RAW_COLUMNS_AND_PREFIXES:                        PROVED",
            "FACTORIAL_IN_GRADED_THETA_PLACEMENT:                  NONE",
            "AMBIENT_ORDINARY_ROWS_REALIZE_GRADED_EXTRACTION:      FALSE",
            "A_H_FACTORIZATION_IS_ACTUAL_THETA_FACTORIZATION:      FALSE",
            "AUTOMATIC_FACTORIAL_CANCELLATION:                     FALSE",
            "ARBITRARY_RELATION_TOTALIZED_BASED_FACTORIZATION:     OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-CYCLIC-ENDPOINT-KERNEL-LAST-COORDINATE-AUDIT.md",
        (
            "ENDPOINT_RESIDUAL_IDEAL_FORMULA:                    PROVED",
            "CYCLIC_KERNEL_AS_RESIDUAL_IDEAL_QUOTIENT:           PROVED",
            "DUAL_LEADING_COEFFICIENT_FORMULA:                   PROVED",
            "HALFRANK_FULL_ENDPOINT_QUOTIENT_FACTORIAL_BOUND:    FALSE",
            "HALFRANK_CYCLIC_KERNEL_FACTORIAL_BOUND:              FALSE",
            "BOUNDED_FACTORIAL_SCAN_AS_PROOF:                    INVALIDATED",
            "SATURATED_LAYER_EXCHANGE_LOG_BOUND:                 OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-HASSE-FINITE-DIFFERENCE-LOG-TOEPLITZ-NORMAL-FORM-AUDIT.md",
        (
            "INTEGRAL_FALLING_FACTORIAL_ROW_CHANGE:              UNIMODULAR",
            "INTEGRAL_NODE_TO_DIFFERENCE_COLUMN_CHANGE:          UNIMODULAR",
            "HASSE_MATRIX_LOG_TOEPLITZ_NORMAL_FORM:               PROVED",
            "COMMON_ROW_FACTOR_ENDPOINT_CANCELLATION:             PROVED",
            "HIGH_JET_ENDPOINT_ZERO_RANGE:                        PROVED",
            "CRITICAL_FIRST_TAIL_ENDPOINT_FORMULA:                PROVED",
            "HALF_RANK_FACTORIAL_ENDPOINT_ANNIHILATOR:             FALSE",
            "GENERAL_LOG_TOEPLITZ_DETERMINANTAL_DIVISORS:         OPEN",
            "SATURATED_LAYER_EXCHANGE_LOG_BOUND:                  OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-ARBITRARY-RELATION-ROY-TOTALIZED-BASED-FACTORIZATION-AUDIT.md",
        (
            "LOCALIZED_MULTIGENERATOR_GRADED_PLACEMENT:             PROVED_IDENTITY",
            "DEGREE_H_RETURN_MATRIX:                                SYM_H_J",
            "PREFIX_JACOBIAN_DETERMINANT_EXPONENT:                  BINOM_H_PLUS_R_MINUS_1_R_PLUS_1",
            "SAME_LABELLED_WINDOW_EXTERIOR_OWNER:                   PROVED_KRONECKER_POWER",
            "UNIVERSAL_INTEGRAL_SECTION_WITHOUT_MINOR_INVERSION:    FALSE",
            "SCALAR_ROY_FULL_SYMMETRIC_PROVIDER:                    IMPOSSIBLE_R_GT_1",
            "ARBITRARY_RELATION_TOTALIZED_BASED_FACTORIZATION:      CONDITIONAL_ON_NEW_PROVIDER",
            "SCHANUEL_PROVED:                                       FALSE",
        ),
    )
    require(
        "T4-CRITICAL-LOG-TOEPLITZ-ALPHA-BOUND-AUDIT.md",
        (
            "CRITICAL_ALPHA_TO_MIXED_DIFFERENCE_EQUIVALENCE:     PROVED",
            "CRITICAL_ZERO_GAIN_FOR_P_GREATER_THAN_T:            PROVED",
            "CRITICAL_ZERO_GAIN_FOR_TWO_NODES:                   PROVED",
            "GENERAL_CRITICAL_MIXED_DIFFERENCE_INTEGRALITY:      PROVED_BY_DELTA_INDUCTION",
            "CRITICAL_ALPHA_684_INSTANCE_DVR_SCAN:               PASS_CONSISTENCY_CHECK",
            "GENERAL_CRITICAL_ENDPOINT_GAIN_ZERO:                PROVED",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-MULTIVARIATE-ROY-LINEAR-PROVIDER-PROTOTYPE-AUDIT.md",
        (
            "R2_H_LE_3_GENUINELY_LINEAR_PROVIDER:                 CONSTRUCTED_ALGEBRAICALLY",
            "H3_SYMMETRIC_LABEL_COUNT:                            6",
            "H3_SELECTED_ORDINARY_JET_MINOR:                      4",
            "H3_ANALYTIC_EVALUATION_RANK:                        6",
            "SAME_LABELLED_EXTERIOR_OWNER:                       4_TIMES_DELTA_TO_4",
            "ONE_NODE_DIRICHLET_SMALLNESS_EXPONENT_IN_Q:         NEGATIVE_ONE_THIRD",
            "MULTINODE_ROY_HALO_SMALLNESS:                       OPEN",
            "TENSOR_PRODUCT_OF_SCALAR_VALUES_IS_LINEAR_PROVIDER: FALSE",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-LOG-TOEPLITZ-SATURATED-LAYER-RECURRENCE-AUDIT.md",
        (
            "STIRLING_PASCAL_TAIL_RECURRENCE:                    PROVED",
            "CONSECUTIVE_PASCAL_WINDOW_UNIMODULARITY:            PROVED",
            "THETA_CASCADE_INTEGRAL_RECURRENCE:                  PROVED",
            "ENDPOINT_CASCADE_DIAGONAL:                          (B!)^q",
            "INDEPENDENT_FACTOR_ONE_SCALE_CHARGE:                FALSE",
            "CRITICAL_LAYER_ZERO_GAIN:                           PROVED_BY_DELTA_INDUCTION",
            "SATURATED_LAYER_EXCHANGE_LOG_BOUND:                 OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-CRITICAL-MISSING-CORNER-INDUCTION-AUDIT.md",
        (
            "GENERAL_CRITICAL_MIXED_DIFFERENCE_INTEGRALITY:      PROVED",
            "CRITICAL_MISSING_CORNER_INTEGER_BEZOUT:             PROVED",
            "GENERAL_CRITICAL_ENDPOINT_GAIN_ZERO:                PROVED",
            "GENERAL_DIFFERENCE_ALPHA_RECURRENCE:                 PROVED",
            "SATURATED_LAYER_EXCHANGE_LOG_BOUND:                 OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-R2-MULTINODE-ROY-POLYDISC-BUDGET-AUDIT.md",
        (
            "FULL_R2_GRID_DIRECT_NODEWISE_27_OVER_20:              FALSE_BY_BUDGET",
            "R2_POLYDISC_TAYLOR_BOX_HALO:                          PROVED",
            "R2_POLYDISC_CURRENT_TUPLE:                            STRICTLY_FEASIBLE",
            "COEFFICIENT_TO_ANALYTIC_DETERMINANT_LINE_INTERTWINER:  OPEN",
            "FIXED_B3_SAME_LABELLED_EXTERIOR_SURVIVAL:              OPEN",
            "MULTIVARIATE_ROY_HALO_PROVIDER:                        OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-DELTA-ANTIDIFFERENCE-BOUNDARY-SMITH-STATE-AUDIT.md",
        (
            "BOUNDARY_QUOTIENT_AS_BETA_IMAGE:                     PROVED",
            "ADJACENT_GAIN_ONCE_PAID_RECURRENCE:                  PROVED",
            "BOUNDARY_STATE_VERTICAL_EDGE_IS_CYCLIC:              PROVED",
            "GAIN_AS_RELATION_LATTICE_SQUARE_DEFECT:              PROVED",
            "FIXED_TAIL_MINIMAL_KERNEL_DIMENSION:                 PROVED",
            "BALANCED_PADE_COMMON_ANCHOR:                         PROVED",
            "FULL_BOUNDARY_ONE_LCM_UNDER_HALFRANK:                FALSE",
            "HALFRANK_6363_INSTANCE_SCAN:                         PASS_EVIDENCE_ONLY",
            "UNRESTRICTED_SINGLE_LCM_BOUND:                       FALSE",
            "HALFRANK_SATURATED_LAYER_EXCHANGE_LOG_BOUND:         OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-R2-DETERMINANT-LINE-INTERPOLATION-NOGO-AUDIT.md",
        (
            "COMPLEX_BASED_INTERPOLATION_INVERSE_HEIGHT_O_OF_U:      IMPOSSIBLE",
            "SIX_COLUMN_DETERMINANT_LINE_INVERSE_COST:               AT_LEAST_6U_MINUS_O_U",
            "ADELIC_OR_CHAIN_AUGMENTATION_PAIRING_STILL_REQUIRED:    TRUE",
            "SCHANUEL_PROVED:                                        FALSE",
        ),
    )
    require(
        "T4-R2-FIXED-B3-TAYLOR-SHORTSPACE-NOGO-AUDIT.md",
        (
            "FIXED_B3_WEDGE_FOR_EVERY_TAYLOR_SHORT_SPACE:          FALSE",
            "INTEGRAL_TRIPLE_NODE_IDEAL_COUNTERSPACE:              PROVED",
            "PRESCRIBED_B3_SIX_VECTOR_SELECTION:                   OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-R2-QUOTIENT-AWARE-TAYLOR-COVERING-BUDGET-NOGO-AUDIT.md",
        (
            "TRIPLE_IDEAL_QUOTIENT_ENTROPY_MARGIN:                 NEGATIVE_1_OVER_20",
            "COUNTING_FORCES_CROSS_QUOTIENT_COLLISION:             FALSE_BY_BUDGET",
            "QUOTIENT_COVERING_RADIUS_BOUND:                       OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-R2-H3-ADELIC-CHAIN-AUGMENTATION-FINITE-MODEL-AUDIT.md",
        (
            "R2_H3_SPLIT_CHAIN_AUGMENTATION_MODEL:                  CONSTRUCTED",
            "FULL_FINITE_DETERMINANT_OWNER:                         4_A_DELTA_TO_4",
            "ADJACENT_FINITE_OWNER:                                 A",
            "NORMALIZED_EVALUATION_COMPATIBLE_SKI:                  OPEN",
            "SCHANUEL_PROVED:                                       FALSE",
        ),
    )
    require(
        "T4-R2-QUOTIENT-ENTROPY-PARAMETER-REOPTIMIZATION-AUDIT.md",
        (
            "EXACT_REOPTIMIZED_TUPLE:                              (1,7/15,16/15,8/15,1,17/15)",
            "MAXIMUM_COMMON_ACTIVE_SLACK:                          1/15",
            "QUOTIENT_ENTROPY_MARGIN:                              1/15",
            "PRESCRIBED_QUOTIENT_CLASS_COVERING:                   OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-R2-H3-NORMALIZED-EVALUATION-COMPATIBLE-SKI-AUDIT.md",
        (
            "ORDER_ZERO_RELATION_EVALUATION_DESCENT                  PROVED",
            "POSITIVE_RAW_JET_DESCENT_FOR_ARBITRARY_RELATIONS         FALSE",
            "GRAPH_CONORMAL_DUAL_COCYCLE_R2_H3                        PROVED",
            "GRAPH_CONORMAL_DUAL_COCYCLE_GENERAL_r_H                  PROVED",
            "CONTROLLED_ISOGENY_COMPARISON_WITH_DENOMINATOR_3         PROVED",
            "CONORMAL-CORRECTED_ROY-SMALL_NORMALIZED_COCYCLE           OPEN",
            "NORMALIZED_EVALUATION_COMPATIBLE_SKI                     OPEN",
            "SCHANUEL_PROVED                                          FALSE",
        ),
    )
    require(
        "T4-R2-QUOTIENT-BALANCED-COLLISION-ADAPTIVE-SIX-AUDIT.md",
        (
            "QUOTIENT_BALANCED_FIBRE_DIMENSION_LOWER_BOUND: PROVED",
            "ADAPTIVE_SIX_QUOTIENT_MINOR: NONZERO_INTEGER",
            "FIXED_B3_FROM_QUOTIENT_DIMENSION: FALSE",
            "ACTUAL_B3_TRANSLATION_RESTRICTED_INVERTIBILITY: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-R2-H3-GRAPH-CONE-ACYCLIC-STABILIZATION-NOGO-AUDIT.md",
        (
            "GRAPH_ONLY_DUAL_COCYCLE                              PROVED",
            "GRAPH_ONLY_PRESERVES_ORIGINAL_HOMOLOGY                FALSE",
            "CONE_ID_CREATES_POSITIVE_ROY_COCYCLE                  FALSE",
            "ACTUAL_LABELLED_IDENTITY_RETURN_ARROW                 OPEN",
            "SCHANUEL_PROVED                                       FALSE",
        ),
    )
    require(
        "T4-R2-ADAPTIVE-TO-FIXED-B3-TRANSLATION-NOGO-AUDIT.md",
        (
            "ADAPTIVE_SIX_TO_SOME_TRANSLATED_B3_NODE: FALSE",
            "COUNTERSPACE_INTEGRAL_QUOTIENT_OWNER: NONZERO_INTEGER",
            "LARGE_FIBRE_EXISTENTIAL_B3_TRANSVERSALITY: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-R2-LARGE-FIBRE-B3-NODE-RANK-BUDGET-AUDIT.md",
        (
            "FULL_ROW_RANK_B3_SUFFICIENT_THRESHOLD_C_LT_K2: PROVED",
            "FULL_HIGH_JET_SAMPLING_INJECTIVITY_IMPLIES_LOW_B3_NODE: FALSE",
            "ACTUAL_ARITHMETIC_LARGE_FIBRE_B3_TRANSVERSALITY: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-R2-H3-NONSPLIT-RETURNED-CONORMAL-EXTENSION-AUDIT.md",
        (
            "FINITE_DUAL_COCYCLE                                  PROVED",
            "FINITE_OWNER_PRESERVATION                            PROVED",
            "GENERAL_EXISTENCE_AS_ABSTRACT_ELEMENTARY_EXPANSION    PROVED",
            "GENERAL_SUBCRITICAL_BEZOUT_HEIGHT                     CLOSED_SEPARATELY",
            "SCHANUEL_PROVED                                       FALSE",
        ),
    )
    require(
        "T4-NONSPLIT-RETURNED-CONORMAL-GROWTH-AUDIT.md",
        (
            "GENERAL_SHORT_BEZOUT_EXISTENCE                         PROVED",
            "GENERAL_LOGARITHMIC_HEIGHT_WITHOUT_RANK_FACTOR          PROVED",
            "R2_PARABOLA_ALL_PREFIX_SHORT_VECTOR                     PROVED",
            "ACTUAL_LABELLED_FORWARD-CLOSED REALIZATION              OPEN",
            "SCHANUEL_PROVED                                         FALSE",
        ),
    )
    require(
        "T4-R2-LAYERED-TAYLOR-B3-MULTICOLOR-COVERING-NOGO-AUDIT.md",
        (
            "HOMOGENEOUS_LARGEST_FIBRE_FORCES_B3_RANK6: FALSE",
            "SEVEN_COLOR_COMMON_HIGH_CELL_FROM_CARDINALITY: FALSE",
            "EXACT_MULTICOLOR_TRIANGULAR_COUNTERMODEL: CONSTRUCTED",
            "ACTUAL_TAYLOR_KERNEL_COVERING_RADIUS_BOUND: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-NONSPLIT-ACTUAL-LABEL-AND-METRIC-INTERFACE-AUDIT.md",
        (
            "EXISTING_ACTUAL_LABEL SUPPLIER                         ABSENT",
            "ABSOLUTE_BASED ELEMENTARY EXPANSION                    VALID",
            "AMBIENT-RELATIVE ELEMENTARY EXPANSION                  INVALID",
            "OWNER AND UNMETRIZED DETERMINANT                       PRESERVED",
            "ACTUAL T2 WEIGHTED SAME-OBJECT METRIC                  OPEN",
            "SCHANUEL_PROVED                                        FALSE",
        ),
    )
    require(
        "T4-R2-TAYLOR-KERNEL-COVERING-TRANSFERENCE-AUDIT.md",
        (
            "AUGMENTED_TAYLOR_LATTICE_DUAL_FORMULA: PROVED",
            "LIOUVILLE_BAKER_SCALE_SUFFICIENT_FOR_COVERING: FALSE",
            "ACTUAL_TAYLOR_KERNEL_DUAL_MINIMUM_BOUND: OPEN",
            "COVERING_ALONE_SUPPLIES_FIXED_B3_SAME_OWNER: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-HALFRANK-MOVING-CYCLIC-SCALE-LAYER-AUDIT.md",
        (
            "lambda_s(R)=#{i:a_i>=s}",
            "tau_s=min(s,g0)+min(s,e)-min(s,g)-min(s,e0)",
            "NAIVE_SIGNED_ONCE_POSITIVE_PER_SCALE=FALSE",
            "FILTERED_BOCKSTEIN_CATEGORICAL_CONTROL=OPEN",
            "SCHANUEL_PROVED=FALSE",
        ),
    )
    require(
        "T4-ROY-ADAPTED-METRIZED-ELEMENTARY-STABILIZATION-AUDIT.md",
        (
            "EXACT_RANK_ONE_PULLBACK_SPECTRUM                     PROVED",
            "ROY_FUNCTIONAL_TRANSPORT                              PROVED",
            "LITERAL_G_INVARIANCE                                  FALSE",
            "GLOBAL_ACTUAL_T2_WEIGHTED_GRAM                        OPEN",
            "SCHANUEL_PROVED                                       FALSE",
        ),
    )
    require(
        "T4-R2-PRIMARY-LITERATURE-TWO-GAP-AUDIT.md",
        (
            "FILTERED_BOCKSTEIN_TO_SMITH_CARRY_PRIMARY_BRIDGE     NOT FOUND",
            "GLOBAL_WEIGHTED_GRAM_CONDITION_NUMBER_PRIMARY_BOUND NOT FOUND",
            "BHARGAVA_IMPLIES_CONFLUENT_HASSE_SMITH_INTERLACING           NO",
            "BGS_GIVES_SUBCRITICAL_UNIFORM_ANOMALY_BOUND                  NO",
            "DIRECT_PRIMARY_SUPPLIER_FOR_EITHER_ACTIVE_GAP_FOUND          NO",
        ),
    )
    require(
        "T4-DERIVATIVE-TOPCONORMAL-MULTIPLICITY-AUDIT.md",
        (
            "DERIVATIVE_CONORMAL_DIVISIBILITY:                   PROVED",
            "C3_DEPTH_A_ROWS_RETAIN_T_MINUS_O_T_ORDER:           PROVED",
            "UNIFORM_DERIVATIVE_CONORMAL_KRYLOV_RANK:            PROVED_FOR_SELECTED_LEVELS",
            "DERIVATIVE_TOPCONORMAL_SHORTBODY_SURVIVAL:           PROVED",
            "FIXED_C3_TOPCONORMAL_SHORTBODY_SURVIVAL:             OPEN",
            "EXTERIOR_SMITH_CONTENT_ON_DERIVATIVE_STACK:         OPEN",
        ),
    )
    require(
        "T4-SELECTED-PRIME-DERIVATIVE-CONORMAL-PRODUCT-FORMULA-AUDIT.md",
        (
            "FACTORIAL_CLEARING_REPLACES_LCM_POWER:              PROVED",
            "PRIMITIVE_CONORMAL_HAS_SUBFINITE_LOG_HEIGHT:        FALSE",
            "ARBITRARY_BALANCING_PRESERVES_ROY_SMALLNESS:         FALSE",
            "PrimeDerivativeConormalAnalyticBridge(N)",
            "PRODUCT_FORMULA_CLOSURE:                             OPEN",
        ),
    )
    require(
        "T4-DERIVATIVE-CONORMAL-EXTERIOR-CONTENT-AUDIT.md",
        (
            "FACTORIAL_COMMON_CLEARING:                         PROVED",
            "SELECTED_MINOR_ROW_MODULUS_FACTORIZATION:         PROVED",
            "FULL_PACKET_SELECTED_PRIME_SMITH_CONTENT:         FALSE",
            "LABEL_COMPATIBLE_ANALYTIC_OWNERSHIP:              OPEN",
            "BOUNDARY_STATE_THETA_RECURRENCE:                  PROVED",
            "BOUNDARY_FREE_THETA_LIFT:                         OPEN",
            "LabelCompatibleQuotientMinorBound",
        ),
    )
    require(
        "SCHANUEL-TOOLCHAIN-READINESS.md",
        (
            "GrowingAdelicLogApproximation` is now proved in the obstructive direction",
            "## 264. Affine conormal selection is an inhomogeneous covering problem",
            "same-character growing-level compression route is now closed",
            "## 265. The HNF path bound proves the uniform upper frame estimate",
            "TwoNodeConfluentChristoffelRatio",
            "direct top-factor Bezout extension",
            "ALL_S_MARKED_RELATIVE_COFACTOR_CONTENT               ONE",
            "RATIONAL_POPOV_DEGREE_CONTROLS_INTEGER_HEIGHT        FALSE",
            "FINITE_S_ENDPOINT_HEIGHT_LOWER_BOUNDS                PROVED",
            "ASYMPTOTIC_QUADRATIC_ENDPOINT_LOWER_BOUND            NOT_PROVED",
        ),
    )
    require(
        "SCHANUEL-PROOF-ASSEMBLY-GATES.md",
        (
            "rule out `o(Tn)` same-character\ncompression",
            "`AffineConormalRoySelection(N)`",
            "ideal-exclusion exponents are `11/5<27/10`",
            "`UniformPowerWeightedUpper` is now\nproved",
            "`TwoNodeConfluentChristoffelRatio`",
            "`2^T x+3^T y=1`",
        ),
    )
    require(
        "SCHANUEL-PARALLEL-RESEARCH-GATE-LEDGER-2026-11-26.md",
        (
            "803-module, 477,124-line manifest is the\nauthoritative full-readable-corpus scope",
            "76,000-line compact edition is not a substitute",
            "module-level\ncoverage must never be reported as completion",
        ),
    )
    require(
        "RH-FULL-CORPUS-HIDDEN-CHANNEL-CENSUS-BATCH2.md",
        (
            "13/803",
            "3884/477124",
            "full_census=false",
            "compiled_trace=false",
            "mathematical_completion_claim=NONE",
        ),
    )
    require(
        "RH-FULL-CORPUS-REDUCTION-SEMANTIC-CENSUS-BATCH3.md",
        (
            "23/803",
            "7225/477124",
            "full_census=false",
            "mathematical_completion_claim=NONE",
            "双语义误差对象",
            "局部亏损汇总约束",
            "IndexLe + CovolumeLe + HeightLe",
            "780/803",
            "469899",
        ),
    )
    require(
        "RH-FULL-CORPUS-SELECTOR-AND-LOCAL-DEFECT-CENSUS-BATCH4.md",
        (
            "32/803",
            "11720/477124",
            "771 个模块",
            "465404 行",
            "near-isometry and Hilbert--Schmidt moment",
            "同一个局部误差同时支付 valuation 与 colength",
            "seesaw 的同对象绑定",
            "full_census=false",
        ),
    )
    require(
        "RH-FULL-CORPUS-MOMENT-SUPPLIER-CENSUS-BATCH5.md",
        (
            "38/803 modules",
            "17,022/477,124 lines",
            "full_census=false",
            "exact block owner",
            "exact global-to-local identity",
            "RationalWeightedRoyFrame",
            "Arbitrary real whitening is insufficient",
            "Gate I",
            "Schanuel remain open",
        ),
    )
    require(
        "RH-FULL-CORPUS-SATURATED-QUOTIENT-OWNER-CENSUS-BATCH6.md",
        (
            "44/803 modules",
            "22,133/477,124 lines",
            "full_census=false",
            "Do not split the quotient: saturate the image",
            "exists_originFunctions_factorization_det_dvd",
            "SaturatedRoyQuotientFrame",
            "without choosing a rational complement",
            "No `SaturatedRoyQuotientFrame` is proved",
            "Schanuel remain open",
        ),
    )
    require(
        "RH-FULL-CORPUS-CHAIN-PROPAGATION-CENSUS-BATCH7.md",
        (
            "50/803` modules",
            "25,565/477,124` lines",
            "full_census=false",
            "square-local commutation to triangular-chain propagation",
            "BasedRoySquareTriangle",
            "COMMONROY OWNER-PRESERVING LOCAL SQUARE                 OPEN",
            "G1 / CRC-1 / GATE I / SCHANUEL                          OPEN",
        ),
    )
    require(
        "RH-FULL-CORPUS-EXCHANGE-SUPPLIER-CENSUS-BATCH8.md",
        (
            "62/803` modules",
            "34,327/477,124` lines",
            "`full_census=false`",
            "possibly-zero `SquareLaw`",
            "ChangedOwnerRoyExchangeSquare",
            "RH COMMON SQUARE SCALAR kappa != 0                       NOT SUPPLIED",
            "COMMONROY COMBINED PRIMITIVE FIRST EDGE                  CLOSED FINITELY",
            "G1 / CRC-1 / GATE I / SCHANUEL                            OPEN",
        ),
    )
    require(
        "RH-FULL-CORPUS-ADJOINT-RALLIS-CENSUS-BATCH9.md",
        (
            "64/803` modules",
            "35,580/477,124` lines",
            "full_census=false",
            "ChangedOwnerRoyRallisWitness",
            "SNF(F)=(1^12)",
            "RH NONZERO GRAM CONSTANT AND LOCAL FACTORS               CLOSED",
            "COMMONROY MATCHED SQUARE = POSITIVE GRAM PATH            OPEN",
            "COMMONROY kappa != 0                                     OPEN",
            "G1 / CRC-1 / GATE I / SCHANUEL                            OPEN",
        ),
    )
    require(
        "RH-FULL-CORPUS-DIVIDED-LATTICE-GLUING-CENSUS-BATCH10.md",
        (
            "68/803` modules",
            "38,521/477,124` lines",
            "full_census=false",
            "RoyDividedLatticeGluing",
            "two 2-primary factors over Z/4Z",
            "RH NONZERO TWIST COMPARISON FACTOR                      CLOSED",
            "COMMONROY MOD-FOUR DIVIDED-LATTICE GLUING               OPEN",
            "G1 / CRC-1 / GATE I / SCHANUEL                           OPEN",
        ),
    )
    require(
        "RH-FULL-CORPUS-LINE-FACTOR-GLUED-FORM-CENSUS-BATCH11.md",
        (
            "71/803` modules",
            "40,690/477,124` lines",
            "full_census=false",
            "RoyLineFactorGluing",
            "RH SAME COORDINATE NORM/DEGREE/DENOMINATOR                 CLOSED",
            "RH DECLARED GLUING DENOMINATOR EXPONENT                    CLOSED",
            "COMMONROY RoyLineFactorGluing                              OPEN",
            "G1 / CRC-1 / GATE I / SCHANUEL                             OPEN",
        ),
    )
    require(
        "RH-FULL-CORPUS-PEAK-SEPARATION-CENSUS-BATCH12.md",
        (
            "75/803` modules",
            "44,247/477,124` lines",
            "full_census=false",
            "RoyPeakSeparation",
            "RH PRODUCTS-SPAN INJECTIVITY ON GOOD FORMS               CLOSED",
            "COMMONROY RoyPeakSeparation                              OPEN",
            "COMMONROY SAME-OBJECT ANALYTIC INJECTIVITY               OPEN",
            "G1 / CRC-1 / GATE I / SCHANUEL                           OPEN",
        ),
    )
    require(
        "RH-FULL-CORPUS-COMPARISON-OPERATOR-HEIGHT-CENSUS-BATCH13.md",
        (
            "77/803` modules",
            "45,650/477,124` lines",
            "full_census=false",
            "RoyComparisonOperator",
            "RH POSITIVE SAME-OBJECT COMPARISON OPERATOR                CLOSED",
            "RH FALSE-LIFT PROJECTION NORM NONINCREASE                  CLOSED",
            "COMMONROY RoyComparisonOperator                           OPEN",
            "G1 / CRC-1 / GATE I / SCHANUEL                             OPEN",
        ),
    )
    require(
        "RH-FULL-CORPUS-INTEGRAL-MEASURE-CENTRAL-LINE-CENSUS-BATCH14.md",
        (
            "80/803` modules",
            "46,914/477,124` lines",
            "full_census=false",
            "RoyIntegralMeasureLine",
            "RH ONE GROUP-RING ELEMENT FOR ALL FIXED-MODULUS TWISTS    CLOSED",
            "RH RANK-ONE PROJECTION DENOMINATOR BOUND                  CLOSED",
            "COMMONROY RoyIntegralMeasureLine                          OPEN",
            "COMMONROY LABEL-SENSITIVE FINITE ACTION / LOG EVALUATION  OPEN",
        ),
    )
    require(
        "RH-FULL-CORPUS-CHARACTER-LIFT-RALLIS-CENSUS-BATCH15.md",
        (
            "82/803` modules",
            "48,332/477,124` lines",
            "full_census=false",
            "RoyCharacterLiftLine",
            "RH DESCENT = INNER PRODUCT WITH DEFINING KERNEL            CLOSED",
            "RH SAME-LINE RALLIS NORM FORMULA                            CLOSED",
            "COMMONROY RoyCharacterLiftLine                              OPEN",
            "COMMONROY LABEL-PRESERVING ADELIC CHARACTER/KERNEL          OPEN",
        ),
    )
    require(
        "RH-FULL-CORPUS-TWISTED-RATIO-HEIGHT-CENSUS-BATCH16.md",
        (
            "85/803` modules",
            "50,165/477,124` lines",
            "full_census=false",
            "RoyTwistedRatioHeight",
            "RH EXACT ENDPOINT LOCAL INSERTION FACTOR                  CLOSED",
            "RH INVERSE-RATIO HEIGHT WITH DIRECTION SAVING             CLOSED",
            "COMMONROY RoyTwistedRatioHeight                           OPEN",
            "COMMONROY REGULAR LABEL TWISTS / DIRECTION SURPLUS        OPEN",
        ),
    )
    require(
        "RH-FULL-CORPUS-FALSE-LIFT-TOWER-CENSUS-BATCH17.md",
        (
            "88/803` modules",
            "52,903/477,124` lines",
            "full_census=false",
            "RoyFalseRelationTower",
            "RH BLOCK DATUM -> ALL FINITE DATA VANISHING              CLOSED",
            "RH FALSE-LIFT PRODUCT PERIODS VANISH                     CLOSED",
            "COMMONROY RoyFalseRelationTower                          OPEN",
            "COMMONROY METRIC KERNEL = ACTUAL PERIOD KERNEL            OPEN",
        ),
    )
    require(
        "RH-FULL-CORPUS-ADELIC-SELF-DUALITY-CENSUS-BATCH18.md",
        (
            "94/803` modules",
            "56,885/477,124` lines",
            "full_census=false",
            "RoyAdelicCharacterCompiler",
            "RH FINITE ADELE CHARACTER NONDEGENERACY                  CLOSED",
            "RH S-SUPPORTED STRONG APPROXIMATION                      CLOSED",
            "COMMONROY RoyAdelicCharacterCompiler                     OPEN",
            "G1 / CRC-1 / GATE I / SCHANUEL                            OPEN",
        ),
    )
    require(
        "RH-READABLE-BOOK-PIVOT-AND-SCHANUEL-TRANSFER-AUDIT.md",
        (
            "1582 PDF pages",
            "Sixty-three proofs",
            "Nine-interface map",
            "same-object pipeline",
            "SOURCE_SCAN_POLICY: PIVOTED_TO_DEPENDENCY_GUIDED",
            "SCHANUEL_TRANSFER: PROMISING_BUT_OPEN",
            "GATE_I: OPEN",
        ),
    )
    require(
        "RH-BOOK-PART-IV-V-SAME-OBJECT-SLOPE-AUDIT.md",
        (
            "Theorem 18.4",
            "Proposition 19.2",
            "Theorem 20.16",
            "Theorem 23.7",
            "Theorem 25.12",
            "same divided column lattice",
            "RH_COMMON_DUAL_DIVISION: EXTRACTED",
            "COMMONROY_REALIZATION: OPEN",
            "SCHANUEL_GATE_I: OPEN",
        ),
    )
    require(
        "RH-BOOK-PART-III-THETA-MULTIPLICITY-SCHANUEL-AUDIT.md",
        (
            "Dwork-type phase normal form",
            "factorial supply - enumerated denominator demand - digit loss",
            "integral intertwining polynomial",
            "SchanuelThetaMultiplicityProvider",
            "RH_PART_III_HECKE_PREFIX_INDUCTION: CLOSED",
            "SCHANUEL_THETA_KERNEL_PROVIDER: OPEN",
            "COMMONROY_SAME_OBJECT_RETURN_MAP: OPEN",
            "GATE_I: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "RH-BOOK-PART-VI-VWIN-SCHANUEL-AUDIT.md",
        (
            "three budgets have different owners",
            "common window is a finite-centre theorem",
            "SchanuelResidualWindow",
            "C_t = c_TO + 24 = 401",
            "THREE-BUDGET OWNERSHIP (2, MINUS, PLUS)                  CLOSED",
            "FINITE-CENTRE COMMON-WINDOW MECHANISM                    CLOSED",
            "COMMON--ROY TWISTED-COKERNEL OWNER                       OPEN",
            "SCHANUEL SAME-OBJECT ARCHIMEDEAN DOMINATION               OPEN",
        ),
    )
    require(
        "COMMONROY-SECOND-MOMENT-SELECTOR-TRANSFER-AUDIT.md",
        (
            "ROY MULTIPLIER ORBIT UNITARY IN A FIXED POSITIVE METRIC     FALSE",
            "SCALAR-NORMALIZED UNITARY ORBIT                              FALSE",
            "VERBATIM RH SECOND-MOMENT SELECTOR TRANSFER                  REFUTED",
            "RATIONAL WEIGHTED-FRAME REPLACEMENT                          DEFINED",
            "WEIGHTED FRAME HEIGHT / SMITH OWNER                          OPEN",
            "G1 / CRC-1 / GATE I / SCHANUEL                               OPEN",
        ),
    )
    require(
        "T2-JOINT-NEWTON-WEIGHTED-FIRST-REDUCTION.md",
        (
            "D(e) = diag(1,1,e,e^2,1,e,1,1,1,1)",
            "IRREGULAR ORDER 3 -> ORDER 1 PROVED",
            "DIAGONAL-POWER ORDER 1 -> ORDER 0 IMPOSSIBLE",
            "NONDIAGONAL REGULAR-SINGULAR REDUCTION OPEN",
            "middle coordinate 2: (1, 12 z^2)",
            "det Q=1",
            "four-difference stability",
            "any all-B endpoint or Schanuel statement",
        ),
    )
    require(
        "T2-JOINT-NONDIAGONAL-NEWTON-BLOCK.md",
        (
            "rank A_1(z)=2",
            "x^2(x+12z^2)",
            "Pi^2=Pi,        rank Pi=1",
            "N^2=0,          rank N=1",
            "P(z)^(-1)A_1(z)P(z)=-12z^2 E_(0,0)+E_(3,1)",
            "|12z^3/z'| >= 12 z_0^3/z_1 > 0",
            "REGULAR-SINGULAR REDUCTION NOT PROVED",
            "any all-B endpoint or Schanuel conclusion",
        ),
    )
    require(
        "T2-JOINT-ORDER-ZERO-HOMOLOGICAL-OBSTRUCTION.md",
        (
            "(B_0^Schur)_(1,2) = -32/5",
            "SLOPE-ONE BLOCK SEPARATED THROUGH ORDER ZERO",
            "SQUARE-ZERO/REMAINDER SEPARATION OBSTRUCTED BY -32/5",
            "C(z_4,z_3) C(z_3,z_2) C(z_2,z_1) C(z_1,z_0)",
            "does not make the full dynamical remainder telescope",
            "Therefore no discrete Levinson theorem is invoked",
            "any all-B endpoint or Schanuel conclusion",
        ),
    )
    require(
        "T2-MINIMAL-ENLARGED-RESONANT-TRANSFER.md",
        (
            "E={2,1,3}",
            "C^2=I",
            "det(10I+C)=99",
            "polynomial factor\nof degree at most one",
            "[e]L_4=(-3232/5,-5151/5)",
            "Lambda^1: degree 1",
            "Lambda^2: degree 1",
            "Lambda^3: degree 0",
            "summability of the discarded ten-dimensional remainder",
            "any all-B or Schanuel conclusion",
        ),
    )
    require(
        "T2-ENLARGED-NEGATIVE-LAYER-CLOSURE-AUDIT.md",
        (
            "N^2=0",
            "112/9801",
            "40/3267",
            "{2,1,3,4,5}",
            "`0,4,5`",
            "Theta(e^2)",
            "Lambda^1 remainder: Theta(e^2)",
            "no discrete Levinson theorem is used",
            "any Levinson, all-B, or Schanuel conclusion",
        ),
    )
    require(
        "COMMONROY-Q2-CHANGED-OWNER-INTEGRAL-SQUARE-AUDIT.md",
        (
            "minimal lowering- and window-compatible completion",
            "dim U0 + dim U1 = 2+3=5",
            "D=Z^24",
            "j0 g0 = j1 g1",
            "SNF(j0 g0)=(1^9,2,2,2)",
            "cokernel contains `(Z/2)^3`",
            "lambda=1 in Z subset Q",
            "RH MATCHED / ADJOINT / RALLIS SQUARE                       OPEN",
            "UNIFORM q,N OWNER COST / NEAR-ISOMETRY / HS / G1           OPEN",
        ),
    )
    require(
        "COMMONROY-Q2-MOD4-DIVIDED-GLUING-METRIC-AUDIT.md",
        (
            "SNF (1^9,2,2,2),  three glue blocks",
            "SNF (1,1,2,2),     two glue blocks",
            "8^3 * 8^2 = 32768",
            "PeriodFinite` is a permutation map",
            "G_F = G_A + W^*W",
            "rank(W)=rank(W^*W)=10",
            "ANALYTIC/RH PERIOD MAP OR KAPPA NONZERO                  OPEN",
            "RALLIS / UNIFORM q,N / NEAR-ISOMETRY / HS / G1          OPEN",
        ),
    )
    require(
        "COMMONROY-Q2-COMPARISON-OPERATOR-PERIOD-EMBEDDING-AUDIT.md",
        (
            "MINIMAL REAL METRIC COMPENSATION DIMENSION              10",
            "det M=1900=2^2\\cdot5^2\\cdot19",
            "operatorname{Smith}(M)=(1^8,10,190)",
            "FALSE-RELATION SUBSPACE                                 rank 2",
            "c=2288515494=2\\cdot3\\cdot381419249",
            "U^2=cU",
            "rank `12+32768=32780`",
            "ANALYTIC PERIOD/RALLIS IDENTIFICATION                    NOT CLAIMED",
            "UNIFORM q,N / G1 / SCHANUEL                             OPEN",
        ),
    )
    require(
        "COMMONROY-Q2-FINITE-PERIOD-COUPLED-COMPARISON-AUDIT.md",
        (
            "COMMONROY/PERIODFINITE SAME COMPARISON IDENTITY          CLOSED FINITELY",
            "NONTRIVIAL OFF-DIAGONAL COUPLING RANK                    10",
            "PERIOD TEST KERNEL                                      rank 2 EXACT",
            "L^TL=32768 I_{10}",
            "operatorname{rank}X=10",
            "operatorname{Smith}(S)=(2,4)",
            "operatorname{rank}[D_0,P_c]=6",
            "COMMUTING COMPRESSED LOWERING DENOMINATOR                381419249",
            "ANALYTIC RALLIS / UNIFORM q,N / G1 / SCHANUEL           OPEN",
        ),
    )
    require(
        "COMMONROY-Q2-FINITE-GROUP-RING-CHARACTER-LINE-AUDIT.md",
        (
            "FINITE ENDPOINT GROUP                                    (Z/4 x Z/2)^5",
            "ONE INTEGRAL GROUP-RING ELEMENT FOR ALL FINITE TWISTS    CLOSED FINITELY",
            "ALL-FINITE-CHARACTER COMMON KERNEL                       rank 2 EXACT",
            "TEN ACTIVE CHARACTERS ALREADY SUFFICE                    YES",
            "DESCENT = PAIRING WITH DEFINING FINITE CHARACTER         CLOSED FINITELY",
            "ACTIVE CENTRAL FIXED LINE                                ABSENT",
            "RANK-ONE CHARACTER PROJECTION DENOMINATOR                32768",
            "UNIFORM q,N / G1 / SCHANUEL                              OPEN",
        ),
    )
    require(
        "COMMONROY-Q2-CENTRAL-FIXED-AUGMENTATION-AUDIT.md",
        (
            "MINIMAL AUGMENTATION FOR A CENTRAL FIXED LINE            +1 trivial character",
            "ELEVEN-LINE SPECTRAL PROJECTION DENOMINATOR              32768",
            "MINIMAL SUPPORT FOR PROJECTION DENOMINATOR <= 2^5        1024 characters",
            "ADDITIONAL CHARACTERS AT THE 2^5 OPTIMUM                 1014",
            "OPTIMAL SUPPORT UNIQUE                                   YES",
            "FULL FINITE-TEST KERNEL                                  ker R, rank 2 EXACT",
            "COMMUTING COMPRESSED LOWERING DENOMINATOR                381419249 UNCHANGED",
            "ANALYTIC RALLIS / UNIFORM q,N / G1 / SCHANUEL            OPEN",
        ),
    )
    require(
        "COMMONROY-Q2-RATIONAL-WEIGHTED-FRAME-AUDIT.md",
        (
            "q=2 RATIONAL METRIC-ONLY NEAR-ISOMETRY                    FINITE WITNESS",
            "RELATION KERNEL OF THAT WITNESS                            NOT PRESERVED",
            "TYPED q=2 EPSILON<7/17 NEAR-ISOMETRY                       REFUTED",
            "INTEGER OWNER-PRESERVING q=2 SUPPLIER                      NOT SUPPLIED",
            "UNIFORM RationalWeightedRoyFrame                           OPEN",
            "(24t+5)/(10t+2) > 12/5",
            "rank(Phi diag(P_met,P_met) ker(Phi))=4",
        ),
    )
    require(
        "COMMONROY-Q2-SATURATED-QUOTIENT-LOWERING-ESCAPE.md",
        (
            "STATIC SATURATION INDEX 2; LOWERING ESCAPE RANK 4 OF SMITH TYPE 1,2,2,2",
            "naked saturated quotient carries lowering                 FALSE",
            "minimum auxiliary typed-column dimension              AT LEAST 4",
            "lowering escape Smith factors                           (1,2,2,2)",
            "owner-retaining stabilized frame                           OPEN",
        ),
    )
    require(
        "COMMONROY-Q2-QUOTIENT-STABILIZATION-AUDIT.md",
        (
            "NAKED QUOTIENT LOWERING                                   NOT DEFINED",
            "NAKED QUOTIENT INDIVIDUAL MODE MAPS                       NOT DEFINED",
            "RATIONAL ORTHOGONAL COMPLEMENT OWNER SPLITTING            FALSE",
            "MINIMAL TRIANGULAR GRAPH STABILIZATION DIMENSION           6",
            "q=2 INTEGRAL OWNER-RETAINING STABILIZED ENDPOINT           FINITE WITNESS",
            "STABILIZED SAME-OBJECT WEIGHTED MODE FRAME                 OPEN",
            "SNF_nonzero(Phi_st)=(1^13,2)",
            "det(F^T F)=4",
        ),
    )
    require(
        "COMMONROY-Q2-INDEXED-STABILIZED-MODE-FRAME-AUDIT.md",
        (
            "rank(C_0)=rank(C_1)=9",
            "H=ker_Z(C_0)=ker_Z(C_1)",
            "H direct_sum H",
            "FIXED-OWNER INDEXED FRAME LOWER BOUND                      REFUTED",
            "MINIMAL RANK-ONLY MIXED TARGET DIMENSION                   2",
            "LOWERING/WINDOW-COMPATIBLE MIXED CORNER                    OPEN",
            "UNIFORM RationalWeightedRoyFrame / G1 / CRC-1 / SCHANUEL  OPEN",
        ),
    )
    require(
        "COMMONROY-Q2-TYPED-MIXED-CORNER-CLOSURE.md",
        (
            "LOWERING-COMPATIBLE MIXED CORNER, FINITE q=2          CLOSED",
            "WINDOW-COMPATIBLE MIXED CORNER, FINITE q=2            CLOSED",
            "COMBINED POSITIVE FRAME LOWER BOUND                    CLOSED",
            "COMBINED PRIMITIVE INTEGRAL FIRST EDGE                 CLOSED",
            "OLD FIXED OWNER RETAINED                               FALSE",
            "OWNER LOSS SMITH FACTORS                               (1,1,2,2)",
            "COMPATIBLE RATIONAL NEAR-ISOMETRY / HS MOMENT          OPEN",
            "G1 / CRC-1 / GATE I / SCHANUEL                         OPEN",
        ),
    )
    require(
        "T2-RESONANT-PATH-DEPTH-AUDIT.md",
        (
            "7 -> 9 -> 5",
            "-3/2 (H_n^2-H_n^(2))",
            "(lambda+z)(lambda-3-3z)(lambda-2-2z)",
            "JointRegularSingularReduction",
            "LEADING H^2 NOT ESTABLISHED",
        ),
    )
    require(
        "T2-DISCRETE-LEVINSON-SUPPLIER-AUDIT.md",
        (
            "LITERATURE SUPPLIER IDENTIFIED; T2 INPUT THEOREM NOT YET PROVED",
            "10.1002/sapm1987773195",
            "10.1080/10236190500489897",
            "10.1080/10236198.2012.738676",
            "JointRegularSingularReduction",
            "DiscreteLevinsonPropagation",
        ),
    )
    require(
        "ROY-COEFFICIENT-FUNCTORIAL-PRODUCTION-ENDPOINT.md",
        (
            "M_N(p_N)=sum_(i,j) p_(i,j) T_(N,i,j)",
            "COEFFICIENT VECTOR ALONE DETERMINES RELATION QUOTIENT   FALSE",
            "ARBITRARY-PRIME SATURATED TENSOR T_N                    OPEN",
            "SCHANUEL                                                NOT CLAIMED",
        ),
    )
    require(
        "ARBITRARY-PRIME-FINITE-NORMAL-FORM-COMPILER.md",
        (
            "K_Z=L intersect K_Q",
            "kappa_N=content_R(rho(e_0))",
            "saturated quotient  ==> primitive labelled constant",
            "uniform log kappa_N=o(N^u) for a fixed Groebner package   PROVED",
            "CommonRoyCertificate / Gate I                             OPEN",
        ),
    )
    require(
        "CONSTANT-INDEX-GROBNER-DENOMINATOR-BOUND.md",
        (
            "kappa_T divides D_p^(c_p T+c_p)",
            "u-t_0=3/20>0",
            "kappa_T=m^T",
            "log kappa_N=o(N^u) on the active Roy tuple                 PROVED",
            "CRC-1 / Gate I                                              OPEN",
        ),
    )
    require(
        "ROY-LINEAR-PRIME-SATURATED-ENDPOINT.md",
        (
            "ALL-DEGREE SATURATED NORMAL FORM FOR PRIMITIVE LINEAR p PROVED",
            "EXACT INTEGRAL LOWERING INTERTWINER               PROVED",
            "FOUR-FACE LABELS AND INCIDENCE MATRICES           EMITTED",
            "ACTUAL FFR TRUNCATION-COMMUTATOR HOMOTOPY          OPEN",
            "SUBCRITICAL ALL-CUTOFF RETURN COST                 OPEN",
            "SCHANUEL                                           NOT CLAIMED",
        ),
    )
    require(
        "ROY-LINEAR-PRIME-RETURN-FACTOR-BOUND.md",
        (
            "a_N divides c_m",
            "log a_N=O(N^(6/5+o(1)))=o(N^(27/20))",
            "u-t_0=3/20",
            "D_m divides |c_m|",
            "ordinary endpoint log|a_N D_m|=o(N^u)",
            "lowering-stable folded-complex complement",
            "Schanuel                                              NOT CLAIMED",
        ),
    )
    require(
        "ROY-LINEAR-PRIME-FFR-HOMOTOPY-AUDIT.md",
        (
            "CELLULAR TRUNCATION COMMUTATOR                    COMPUTED: ZERO",
            "GENUINE FOUR-RETURN SHIFT COMMUTATOR              VERIFIED",
            "VERBATIM CELLULAR/SHIFT IDENTIFICATION            REFUTED",
            "TANGENT LOWERING CELLULAR CHAIN EXTENSION         REFUTED",
            "ACTUAL PRODUCTION FFR HOMOTOPY                    OPEN",
            "SCHANUEL                                         NOT CLAIMED",
        ),
    )
    require(
        "SELECTED-ROY-AFREC-T4-SAME-OBJECT-BRIDGE-AUDIT.md",
        (
            "selected-p specialization is a chart-value functional      PROVED",
            "direct fixed-packet AFREC -> T4 same-object bridge       IMPOSSIBLE",
            "contract T_N with p_N before taking exterior          REQUIRED ORDER",
            "arbitrary-prime integral rho_N and T_N                      OPEN",
            "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
            "Schanuel                                             NOT CLAIMED",
        ),
    )
    require(
        "ROY-LINEAR-PRIME-TYPED-SPENCER-INCIDENCE.md",
        (
            "ACTUAL R/S/C SPENCER INCIDENCE                 EMITTED",
            "PRIMITIVE UNIT COHERENCE CONTRACTION           PROVED",
            "LOCAL SPENCER D                                1",
            "RETURN-ONLY EVALUATION COMPATIBILITY           REFUTED",
            "GLOBAL ENDPOINT D_N BOUNDARY CONTROL           OPEN",
            "SCHANUEL                                       NOT CLAIMED",
        ),
    )
    require(
        "ROY-LINEAR-PRIME-FOLDED-FACE-SMITH-AUDIT.md",
        (
            "COMPLETE CURRENT FACE-OWNER LEDGER              EMITTED",
            "MINIMAL RETAINED DEFECT RANK                    4 per face",
            "NEW TWO-PRIMARY SMITH DIRECTIONS                AT LEAST 2",
            "SYNCHRONIZED ACTUAL COMPANIONS CLOSE FACE       FALSE",
            "EXACT SATURATED FACE DENOMINATORS               6 and 24",
            "GLOBAL D_N BOUNDARY SCALE                       OPEN",
            "SCHANUEL                                        NOT CLAIMED",
        ),
    )
    require(
        "A2-Z1-FOUR-STEP-GOOD-SECTOR-DEFECT.md",
        (
            "j=0,1,2,3:  1,18,45,20",
            "84-state good-sector Laplace identity                 PROVED ALL r>=3",
            "84-only coefficient cocycle through excess three     FALSE AS STATED",
            "first retained two-sided defect gap                  EXACTLY ONE",
            "first literal 84-sector coefficient mismatch       DEGREE THREE",
            "finite two-sided signature enumeration                  OPEN",
            "Schanuel                                              NOT CLAIMED",
        ),
    )
    require(
        "A2-Z1-TWO-SIDED-SIGNATURE-COCYCLE.md",
        (
            "complete reachable graph r=7..14 through degree three       PROVED",
            "transitions r=7,8,10 -> r+4                           EXACTLY CLOSED",
            "transition r=9 -> 13                             FOUR NEW ENTRANTS",
            "first entrant coefficient at normalized degree two             ONE",
            "period-four closure of the present signature type               FALSE",
            "Schanuel                                                   NOT CLAIMED",
        ),
    )
    require(
        "A2-Z1-SECOND-HALL-PREFIX-REDUCTION.md",
        (
            "49 sharp capacity inequalities",
            "1,352,078",
            "356,703",
            "12,673,240",
            "21,474,922",
            "Gamma>=4",
            "Schanuel",
        ),
    )
    require(
        "A2-Z1-FIXED-TYPE-COMPLETION-FLOW.md",
        (
            "B_r(L) = r M(L) + beta_(r mod 4)(L)",
            "flow dual variables                                            24",
            "ell<=1 and |E|<=2 on r=7..10                      VERIFIED FINITE",
            "repeated-prefix exact gap                                     NINE",
            "parametric core dual                                       OPEN",
            "uniform Gamma>=4                                          OPEN",
            "Schanuel                                              NOT CLAIMED",
        ),
    )
    require(
        "A2-Z1-SUPPORT-AGE-DEFECT-EXTENSION.md",
        (
            "generalized state G_r(E,H)                         DEFINED ALL r",
            "q^2 entrant routed by three standard sources                 PROVED",
            "scalar support-age or E-only extension                        FALSE",
            "minimal audited closed family                         119 STATES",
            "audited closure range                                      r=7..10",
            "exact symbolic support translation                  PROVED ALL r",
            "explicit external support gap                           EXACTLY 17",
            "all-order closure of the 119-state family                       OPEN",
            "Schanuel                                               NOT CLAIMED",
        ),
    )
    require(
        "A2-Z1-PARAMETRIC-CORE-RECURRENCE-AUDIT.md",
        (
            "T_r = 18r + kappa_(r mod 4)",
            "24-variable boundary LP",
            "Gamma_(r+4)(tau,sigma) = Gamma_r(tau,sigma)",
            "At `r=13` exactly five states",
            "unconditional recurrence from every order                  FALSE",
            "support-age-qualified core recurrence                     OPEN",
            "uniform Gamma>=4                                          OPEN",
        ),
    )
    require(
        "A2-Z1-SUPPORT-AGE-HALL-AND-POTENTIAL-BAND.md",
        (
            "uniform integer cutoff is therefore `R=14`",
            "rho=1: n=0  -> 82,   n=1 -> 32,   n=2 -> 5",
            "initial margin = -2",
            "slope          = 4-3 = 1",
            "exact feasibility age of all 119 states                PROVED ALL r",
            "uniform Gamma>=4                                           OPEN",
        ),
    )
    require(
        "A2-Z1-ALL-ORDER-CORE-PERIODIC-CERTIFICATE.md",
        (
            "A_(r+4)(E,H) = A_r(E,H) + 4 S_r(E,H) + 18r + d_(r mod 4)",
            "d_0=88, d_1=88, d_2=87, d_3=88",
            "rho=0: r=16;   rho=1: r=17;   rho=2: r=14;   rho=3: r=15",
            "Gamma_(r+4)(tau,sigma)=Gamma_r(tau,sigma)",
            "age2_not_yet_paid",
            "all-order closure of the 119 transition family               OPEN",
            "uniform Gamma>=4 over every all-order transition             OPEN",
            "No Schanuel conclusion is asserted",
        ),
    )
    require(
        "A2-Z1-ALL-ORDER-TRANSITION-CLOSURE.md",
        (
            "119 generalized corner states are closed at every order",
            "Gamma >= 4",
            "rho=0:  541 states",
            "rho=1: 1727 states",
            "rho=2: 1172 states",
            "rho=3: 1527 states",
            "rho=0: 1451 / 1451",
            "rho=3: 2411 / 2411",
            "internal 119-state parity/coefficient transfer         OPEN",
        ),
    )
    require(
        "A2-Z1-EXTERNAL-SOURCE-UNIFORM-BOUND-AUDIT.md",
        (
            "edgewise external reduced-cost bound >=4                 FALSE",
            "first exact edge counterexample                            r=10",
            "forced complete-source gap                                  16",
            "correct replacement invariant                 COMPLETION GAP",
            "polynomial continuation                              OBSERVED",
            "all-order external-source degree bound                       OPEN",
            "Schanuel                                               NOT CLAIMED",
        ),
    )
    require(
        "A2-Z1-COMPLETION-GAP-TAIL-COMPRESSION.md",
        (
            "exposed-hole compression                              PROVED ALL r",
            "degree<=3 tail holes are chain prefixes                PROVED ALL r",
            "low source slots                                      AT MOST NINE",
            "maximum compressed hole level                                 50",
            "uniform corner-type upper bound                         49,250,019",
            "finite reduction                                         PROVED",
            "uniform Gamma check on all finite types                     OPEN",
            "Schanuel                                             NOT CLAIMED",
        ),
    )
    require(
        "T2-UNORIENTED-CENTRAL-GRAM-HIDDEN-FIBRE-AUDIT.md",
        (
            "rank(K_7 C_5 U_5)=2",
            "rank(K_7 C_5 V)=1",
            "surjective onto `Mat_(2x4)(Q)` and has output rank eight",
            "CURRENT PACKET NOT CLOSED; ACTUAL CENTRAL NONVANISHING: OPEN",
        ),
    )
    require(
        "T2-CENTRAL-FIVE-PACKET-OBSERVABILITY-STATE.md",
        (
            "rank O_5^(h)=2h       for h=1,2,3,4,5",
            "rank O_5^(6)=10",
            "The first eight rows of `T_5` are `[0_(8x2) I_8]`",
            "FIRST-STEP CLOSED; ALL-B CENTRAL NONVANISHING: OPEN",
        ),
    )
    require(
        "T2-FIVE-PACKET-OBSERVABILITY-MODULAR-CASORATIAN-AUDIT.md",
        (
            "D_B != 0 for every integer 5 <= B <= 18",
            "(r,d) = (1,0), (1,1), (1,2), (2,0), (3,0)",
            "UniformFivePacketObservability",
            "FINITE NONZERO THROUGH B=18; ALL-B OBSERVABILITY: OPEN",
        ),
    )
    require(
        "T2-FIVE-PACKET-FUNDAMENTAL-GAUGE-CASORATIAN.md",
        (
            "C_B=F_(B+2) F_B^(-1)",
            "O_B^(5)=mathcal L_B F_B^(-1)",
            "X_B=O_B^(5)U_B=mathcal L_B J",
            "FundamentalCasoratianTransversality",
            "CASORATIAN NONZERO OPEN",
        ),
    )
    require(
        "T2-PROJECTIVE-DIFFERENCE-CASORATIAN-FRONTIER.md",
        (
            "PROJECTIVE DIFFERENCE IDENTITY PROVED; EVENTUAL SIGN OPEN",
            "CommonFiveChartCover",
            "FINITE ASYMPTOTIC CANDIDATE ONLY",
            "rank(L_B J)=2 is a separate statement",
            "det mathcal L_B != 0 for all B",
        ),
    )
    require(
        "T2-CASORATIAN-POLYHOMOGENEOUS-ORDER-LEDGER.md",
        (
            "ORDER LEDGER PROVED CONDITIONALLY; ACTUAL EXPANSION OPEN",
            "A pure Laurent model starts no earlier than B^(-26)",
            "A logarithmic polyhomogeneous model has tropical order B^(-23)",
            "P_23=0,     P_24=0",
            "40320 order-23 permutation terms",
            "rank(L_B J) remains independent",
            "a nonzero order-25 coefficient or its sign",
        ),
    )
    require(
        "T2-DEPTH-ONE-HARMONIC-CASORATIAN-NORMAL-FORM.md",
        (
            "DEPTH-ONE MODEL FORCES P23=P24=0; ACTUAL NORMAL FORM OPEN",
            "rank M_23 <= 4+1+1=6",
            "rank[M_23 M_24] <= 7",
            "P_25=99421782016",
            "If a leading coefficient may contain `H_n^2`",
            "DepthOneJointNormalForm",
            "actual order-25 constants or their parity signs",
        ),
    )
    require(
        "T2-RESONANT-PATH-DEPTH-AUDIT.md",
        (
            "TWO-PASSAGE SUPPORT EXISTS; LEADING H^2 NOT ESTABLISHED",
            "full coordinate indices 7 -> 9 -> 5",
            "-3/2 (H_n^2-H_n^(2))",
            "(lambda+z)(lambda-3-3z)(lambda-2-2z)",
            "A nonzero two-step support path forces leading H_n^2",
            "JointRegularSingularReduction",
            "any all-B Casoratian or central-rank statement",
        ),
    )
    require(
        "T2-B-PLUS-TWO-AUGMENTED-TRANSFER.md",
        ("zero-curvature", "does not\nyet prove the fixed-minor sign"),
    )
    require(
        "T2-B-PLUS-TWO-DEFECT-QUOTIENT-NOGO.md",
        ("rank([M_5;N_5])=4", "det T_B=m_(B+2)/m_B"),
    )
    require(
        "T2-B-PLUS-TWO-FOUR-STATE-RESIDUAL.md",
        (
            "Pi_B=(det J_B)^2 m_B m_(B+2)",
            "No all-`B` proof of",
            "(0.3) is obtained here",
        ),
    )
    require(
        "T2-PI-HOLONOMIC-MARGIN-AUDIT.md",
        (
            "no rational formula `p(B)/q(B)` with both degrees at most three",
            "odd B>=5:  A0>0, B0<0, G0>0, D0<0, R_B^(2)>0",
            "the all-`B` sign and remainder target (6.8)",
        ),
    )
    require(
        "A1-DISTRIBUTED-SELECTOR-TOEPLITZ-CONTROLLABILITY.md",
        ("PBH controllability criterion", "settles right-unimodularity"),
    )
    require(
        "A1-TOEPLITZ-CONTROLLABILITY-DETERMINANT.md",
        (
            "all B, all real q>1 nonvanishing: THEOREM",
            "general-q product (13):           OPEN",
        ),
    )
    require(
        "A1-SELECTOR-EXPLICIT-RIGHT-INVERSE.md",
        (
            "right inverse of literal A=1 selector, degree <=B+1: THEOREM",
            "projective height O(B^2 log B):                   OPEN",
        ),
    )
    require(
        "A1-SELECTOR-COMMONROY-BUDGET-INTERFACE.md",
        (
            "u-2t1=27/20-6/5=3/20>0",
            "general growing-A distributed selector:                    OPEN",
        ),
    )
    require(
        "A1-STRIDED-ORBIT-CONSUMER-HEIGHT.md",
        (
            "strided A=1 determinant height (0.3):       THEOREM",
            "strided A=1 rational archimedean norm O(B^2 log B): THEOREM",
            "actual endpoint finite Smith/content owner: OPEN",
            "CRC-1 / Gate I / Schanuel:                   OPEN",
        ),
    )
    require(
        "A1-STRIDED-ACKERMANN-FINITE-PLACE-SEPARATION.md",
        (
            "Ackermann denominator as intrinsic FINITE-OWNER:        FALSE IN GENERAL",
            "actual endpoint adjacent Smith/content bound:           OPEN",
        ),
    )
    require(
        "A1-CONTROLLABILITY-LAX-TRACE-TARGET.md",
        (
            "identity d log|Delta|/dt = tr X:           PROVED",
            "adjoint formula tr X=tr(Z Ddot):           PROVED",
            "trace formula (10), all B:                 OPEN",
            "q=2 bound (14):                            CONDITIONAL ON (10)",
        ),
    )
    require(
        "A1-Q1-MULTILEVEL-THETA-VALUATION.md",
        (
            "ord_(q=1) Delta_B(q)=B(B^2-1)/3",
            "Phi_1 valuation (1), all B:              THEOREM",
            "Phi_d valuation for d>=2, all B:         OPEN",
        ),
    )
    require(
        "A1-CYCLOTOMIC-MULTIBLOCK-VALUATION.md",
        (
            "The bounded rational-function calculations are checks, not an all-`B` proof",
            "Phi_d valuation, every d>=2:             OPEN",
            "boundary projection has order exactly `j` and nonzero leading coefficient",
        ),
    )
    require(
        "A1-TOEPLITZ-SECH2-SPECTRAL-INTERFACE.md",
        (
            "periodic sech^2 symbol identity:       PROVED",
            "Krylov spectral factorization:        PROVED",
            "simple-loop hypotheses for q=2:       PROVED",
            "boundary projection estimate (4.1):   OPEN",
        ),
    )
    require(
        "A2-DISTRIBUTED-SELECTOR-MINIMAL-STATE-COMPANION.md",
        ("companion pencil", "Right-unimodularity for all `B` remains open"),
    )
    require(
        "A2-COMPANION-LEFT-PRIME-AND-MINIMAL-INDEX-AUDIT.md",
        (
            "exactly `3(B+1)`",
            "nullspace minimal indices and Bezout-certificate",
            "s=1 all-B left prime                 OPEN",
        ),
    )
    require(
        "A2-Z1-BLOCK-CASORATIAN-BOUNDARY-WEYL.md",
        (
            "all-B orbit-to-block-Casoratian equivalence       PROVED",
            "rank-one boundary-Weyl identity                  PROVED",
            "s=1 all-B left primeness / Z1                    OPEN",
            "right minimal indices and polynomial-right-inverse degrees are",
        ),
    )
    require(
        "A2-Z1-TWO-CHART-COMMON-ROOT-AUDIT.md",
        (
            "S_n h_n=0",
            "Q_n/P_n = r_n W_n^(-1) e_(3n)",
            "all-n boundary controllability/observability    OPEN",
            "gcd(P_n,Q_n)=1 for every n                      OPEN",
        ),
    )
    require(
        "A2-Z1-TRIMMED-BOUNDARY-PBH.md",
        (
            "conditional 3n-state trimmed construction       PROVED when det L_n != 0",
            "PBH equivalence (3.1)                            PROVED when det L_n != 0",
            "all-n controllability                            OPEN",
            "all-n observability                              OPEN",
        ),
    )
    require(
        "A2-Z1-LEADING-EXPONENTIAL-VANDERMONDE.md",
        (
            "det L_n = 2^(-n) det(V)^3 det(C)^2 det(E_n)",
            "Hence `det C!=0` for every even `n`",
            "balanced primitive-divisor theorem proves the first\nassertion for every `n>=2`",
            "All orders of `det E_n!=0` remain open",
        ),
    )
    require(
        "A2-Z1-PRIMITIVE-DIVISOR-DESCENT.md",
        (
            "det C != 0 for every n>=2",
            "p^e D_n = direct_sum_r A (J_(s_r)-I_(s_r))  (mod p)",
            "v_p(det D_(n-2)) < e",
            "v_43(det D_13)=1",
            "(V^(-1))_(i,j)=m^(-1)(q^(-ij)-q^(1+i+j))",
            "det E_n != 0 for every n>=3",
        ),
    )
    require(
        "A2-Z1-SECOND-DARBOUX-VALUATION-FILTRATION.md",
        (
            "F_2=0",
            "det(F_3)=-2 d^3 !=0 (mod p)",
            "Phi_d = p^(-1) L^t E_n R (mod p)",
            "det E_n != 0 for every n>=3                   OPEN",
        ),
    )
    require(
        "A2-Z1-MULTILEVEL-DARBOUX-LIFT.md",
        (
            "rank(Phi_8 mod 17)=7",
            "next kernel-to-cokernel scalar is `11 mod 17`",
            "all-d invertibility of Phi_d                     REFUTED",
            "all-order termination of the filtration          OPEN",
        ),
    )
    require(
        "A2-Z1-FILTERED-TERMINATION-AND-PRIMITIVE-CONTENT.md",
        (
            "F_n(0) odd  ==>  D_n(2)!=0",
            "F_n(0)=+/-1 for 3<=n<=8",
            "unit-strength primitive-content claim            REFUTED AT n=9",
            "all-real-q>1 poisedness                          REFUTED",
            "all-order primitive content / termination        OPEN",
        ),
    )
    require(
        "A2-Z1-TWO-PRIMARY-BINARY-HASSE-REDUCTION.md",
        (
            "D_n=2^(2n) H_n over Z[q]                         PROVED ALL ORDER",
            "n=5 second Smith page / TwoPrimary content       PROVED",
            "unique/minimum assignment shortcut at n=7       REFUTED",
            "standard confluent-alternant direct shortcut     NOT TYPE-CORRECT",
            "BinaryDoubleHasseStrictness for every n          OPEN",
            "TwoPrimaryPrimitiveContent for every n>=3        OPEN",
        ),
    )
    require(
        "A2-Z1-PERIOD4-BOUNDARY-CONDENSATION.md",
        (
            "period-four shifted-core identity (1.1)--(1.2)       PROVED ALL ORDER",
            "one-state boundary condensation                     REFUTED (gap 6)",
            "total order 10 unique leading defect state          EXACT CERTIFICATE",
            "total order 11 three-state odd packet               EXACT CERTIFICATE",
            "all-order finite boundary closure (5.1)             OPEN",
        ),
    )
    require(
        "A2-Z1-MULTILEVEL-DARBOUX-LIFT.md",
        (
            "rank(Phi_8 mod 17)=7",
            "scalar is `11 mod 17`",
            "[[A_d^o,A_d^o],[B_d^o,B_d^o]]",
            "all-order termination of the filtration          OPEN",
            "det E_n != 0 for every n>=3                      OPEN",
        ),
    )
    require(
        "OM3-RESTRICTED-BRIDGE-PRIMARY-SUPPLIER-AUDIT.md",
        ("no proved theorem", "not proved here"),
    )
    require(
        "OM3-FIXED-CERTIFICATE-LOCAL-ADELIC-ENDPOINT-AUDIT.md",
        (
            "finite-or-arithmetic fork",
            "CertifiedStableSampling",
            "AA1  beta_N is algebraic and Delta_N(beta_N) != 0",
            "RESTRICTED_OM3                                  = OPEN",
        ),
    )
    require(
        "OM3-COMMONROY-STABLE-SAMPLING-MATRIX.md",
        (
            "row count is not the first\nobstruction",
            "sigma_min(W_(A_*,B))",
            "u-2t1=3/20>0",
            "RECTANGULAR_OVERSAMPLED_OR_QUOTIENT_FRAME_BOUND = OPEN",
        ),
    )
    require(
        "OM3-OVERSAMPLED-COMMONROY-FRAME-REDUCTION.md",
        (
            "H[(beta,k),(a,h)]",
            "t0+2t1=12/5>u",
            "MATRIX_HERMITE_MZ_FOR_GROWING_A_B              = OPEN",
            "OVERSAMPLED_COMMONROY_FRAME                    = CONDITIONAL",
        ),
    )
    require(
        "OM3-MATRIX-HERMITE-MZ-SUBRAYLEIGH-REGION.md",
        (
            "MATRIX_HERMITE_MZ_KAPPA_MAX(a+b,2b)            = PROVED IN REGION (0.2)",
            "ACTUAL_POINT_ONE_NODE_DIMENSION_GAP             = 13/25",
            "FULL_OVERSAMPLED_MATRIX_HERMITE_MZ              = OPEN",
        ),
    )
    require(
        "OM3-COHERENT-KERNEL-GRAM-REDUCTION.md",
        (
            "exp((h+t)(z+m y))",
            "product of a finite geometric kernel and a truncated modified\nBessel kernel",
            "L_(B,J)(D)=product_(m=0)^B (D-m y)^(J+1)",
            "FIXED_ORDER_EXPONENTIAL_SPLINE_THEOREM        = NOT UNIFORM ENOUGH",
            "MATRIX_HERMITE_MZ_AT_PRODUCTION              = FALSE AS STATED",
        ),
    )
    require(
        "OM3-COHERENT-KERNEL-MAXTYPE-ROUTE-AUDIT.md",
        (
            "sigma_min(G)<=||v_(A,0)||_2",
            "Theta(AB log(AB))",
            "(1+5epsilon/4)-u=7epsilon/8>0",
            "DIRECT_MATRIX_CHRISTOFFEL_MAXTYPE_BOUND       = FALSE AT PRODUCTION",
        ),
    )
    require(
        "COMMONROY-OM3-PARAMETER-REOPTIMIZATION-NOGO.md",
        (
            "r+2h+w+d=0",
            "inf_(Roy-admissible tuples) (t0+t1-s0)=0",
            "FULL_TRANSLATED_OR_QUOTIENT_FRAME          = OPEN",
            "SCHANUEL                                   = NOT CLAIMED",
        ),
    )
    require(
        "COMMONROY-EPSILON-SECOND-PRODUCTION-TRACK-BUDGET.md",
        (
            "ANY_FULL_AB_LOSS                               = SUPERCRITICAL",
            "max-type coherent-kernel/frame theorem",
            "RELATION_BASIS_METRIC                          = OPEN",
            "SCHANUEL                                       = NOT CLAIMED",
        ),
    )
    require(
        "COMMONROY-RELATION-BASIS-METRIC-SUPPLIER-AUDIT.md",
        (
            "U_d(M)=I_d+M S_d",
            "sigma_min(U_d(M))",
            "MONIC_STANDARD_MONOMIAL_RELATION_SECTION          = rho_Q=0",
            "ACTUAL_ARBITRARY_PRIME_Q_N^dp_MATRIX              = NOT EMITTED",
        ),
    )
    require(
        "OM3-ACTUAL-RELATION-MAP-TYPE-AND-GRAM-AUDIT.md",
        (
            "Q_Roy,N^dp = D_A=diag_(a,b)(a!)",
            "E_(p,N): Lambda_Roy,N -> direct_sum_(m,k) L_(p,T(m,k))",
            "FULL-LATTICE PRODUCTION MatrixHermiteMZ WITH kappa<u     = IMPOSSIBLE",
            "CORRECTED SYLVESTER / FIXED-ROY EXTERIOR OBJECTS         = EMITTED",
            "MAX-TYPE / FINITE-CUTOFF FREA BOUND                      = OPEN",
        ),
    )
    require(
        "OM3-COHERENT-DIVIDED-DIFFERENCE-NEAR-KERNEL.md",
        (
            "L=(A+1)(B+1),   n=L-1",
            "-log sigma_min(G_M)",
            "MAXTYPE_COHERENT_GRAM_TARGET                = FALSE",
            "CURRENT_RELATION_QUOTIENT_ESCAPE             = TYPE-INVALID",
            "CORRECTED_CERTIFICATE_RESULTANT_ENDPOINT      = OPEN",
        ),
    )
    require(
        "T4-ACTUAL-CONE3-ALL-WINDOW-THEOREM.md",
        (
            "For every integer `q>=0`",
            "rho_0,q d_1,q = 3 rho_1,q",
            "UniversalActualSaturatedEndpoint",
            "CRC-1, Gate I and Schanuel remain",
        ),
    )
    require(
        "CORRECTED-EAAC-LITERAL-SYLVESTER-ENDPOINT.md",
        (
            "LITERAL LABELLED SYLVESTER MATRIX                 = EMITTED",
            "NONVANISHING WITHOUT ALGEBRAIC INDEPENDENCE       = PROVED",
            "ROY-SMALL SELECTED-BRANCH FACTOR                  = PROVED",
            "MAX-TYPE STRUCTURED RESULTANT LOWER BOUND         = OPEN",
        ),
    )
    require(
        "RESULTANT-EXTERIOR-FIXED-ROY-ENDPOINT-REDUCTION.md",
        (
            "REA_N=",
            "REA_N=o(N^u)",
            "FULL-COLUMN FRAME REQUIREMENT        REMOVED FROM TARGET",
            "FINITE-CUTOFF FREA                   OPEN",
        ),
    )
    require(
        "CORRECTED-SYLVESTER-MAXTYPE-COMPRESSION-AUDIT.md",
        (
            "COMMON-P PRIMITIVE COMPLEMENTARY-MINOR COMPRESSION   FALSE",
            "EXACT H^(r-1) COUNTEREXAMPLE                         PROVED HERE",
            "CURVE-CONDITIONED GRID/BLOCK COMPRESSION              OPEN",
        ),
    )
    require(
        "CURVE-NORM-HASSE-ORBIT-RECURRENCE-BARRIER.md",
        (
            "ROY TRANSLATIONS AND D-HASSE JETS = ONE ORBIT          PROVED",
            "ONCE-PAID RECURRENCE HEIGHT Omega_G(A B^2)              PROVED",
            "EPSILON-TRACK STRUCTURAL RECURRENCE ROUTE                SUPERCRITICAL",
            "ROY-SMALLNESS-DEPENDENT SPECTRAL COLLAPSE                OPEN",
        ),
    )
    require(
        "ROY-SMALL-SPECTRAL-QUOTIENT-EXACTIFICATION-GATE.md",
        (
            "NUMERICAL SMALLNESS IMPLIES EXACT FREQUENCY DELETION   FALSE IN GENERAL",
            "ADELIC RESIDUAL EXACTIFICATION                         PROVED",
            "ACTUAL RESIDUALS R_m(log 2) ARE NUMBER-FIELD ELEMENTS  NO",
            "DIRECT QUANTITATIVE SUBSPACE THEOREM APPLICATION        TYPE-INVALID",
            "ADELIC RESIDUAL LIFT FOR SELECTED ROY P_N              OPEN",
        ),
    )
    require(
        "ADELIC-RESIDUAL-LIFT-CONSTRUCTION-AUDIT.md",
        (
            "BRANCH NORM REMOVES V BUT NOT U                      PROVED",
            "BRANCH FIELD AT log(2) IS A NUMBER FIELD             FALSE",
            "EXACT ALGEBRAIC exp(alpha)=2 SPECIALIZATION           IMPOSSIBLE",
            "CURRENT RESULTANT DATA EMITS ADELIC RESIDUAL LIFT     NO",
            "ANCHORED ADELIC COMPARISON                            OPEN",
        ),
    )
    require(
        "ANCHORED-ADELIC-COMPARISON-CONSERVATION-AUDIT.md",
        (
            "COEFFICIENT ZERO REFLECTION                         PROVED",
            "NONZERO ENDPOINT PRESERVATION UNDER COEFFICIENT MAP PROVED",
            "ONE-DIRECTION ARAKELOV DEGREE CHARGE               EXACTLY lambda",
            "STANDARD CANDIDATES HAVE POSITIVE ANCHOR-RANK DEFECT NO",
            "RELATION-CONDITIONED ANCHOR-RANK DEFECT              OPEN",
            "ANCHORED ADELIC COMPARISON                           OPEN",
        ),
    )
    require(
        "ANCHORED-RELATION-RANK-DEFECT-SMALL-BLOCK-AUDIT.md",
        (
            "EXACT BASED RELATIONS = ANCHORED RATIONAL RELATIONS   PROVED",
            "ORDINARY SCALAR ANCHOR-RANK DEFECT                    ZERO",
            "SELECTED SYLVESTER ENDPOINT SURVIVES RELATION QUOTIENT PROVED",
            "NUMERICAL ROY SMALLNESS IS AN EXACT RELATION           FALSE",
            "POSITIVE METRIC/EXTERIOR DEFECT                        OPEN",
        ),
    )
    require(
        "FINITE-CUTOFF-FREA-STRICT-REDUCTION.md",
        (
            "Actual finite-cutoff Rees endpoint certificate (AFREC)",
            "FIXED-THREE-NODE ALL-RANK STRICTNESS      FALSE",
            "ACTUAL ROY-BOX UNIFORM EXTERIOR PACKING   OPEN",
            "FINITE-CUTOFF FREA                        OPEN",
        ),
    )
    require(
        "AFREC-ACTUAL-ROY-BOX-EXTERIOR-PACKING-NOGO.md",
        (
            "FULL PRINCIPAL-BOREL DEGREE-ZERO SURJECTION   IMPOSSIBLE IN ACTUAL BOX",
            "FULL PRINCIPAL-BOREL AFREC FIRST ARROW        RULED OUT",
            "PARTIAL/ACTUAL-IMAGE CELLULAR TARGET          OPEN",
        ),
    )
    require(
        "AFREC-ACTUAL-IMAGE-REES-FIRST-ARROW.md",
        (
            "ACTUAL-IMAGE INTEGRAL FIRST ARROW                  PROVED",
            "INDUCED ACTUAL-IMAGE REES EMBEDDING z-SATURATED    PROVED",
            "SOURCE-TO-ACTUAL-IMAGE STRICTNESS CRITERION         PROVED",
            "ACTUAL IMAGE = DELETED-MONOMIAL/POLYMATROID TARGET FALSE IN SMALL PACKET",
            "UNIFORM ROY HIDDEN-LOWERING VANISHING               FALSE",
            "CONTROLLED MULTILEVEL SOURCE ENLARGEMENT             OPEN",
            "SIMULTANEOUS ADJACENT REES STRICTNESS                OPEN",
        ),
    )
    require(
        "AFREC-HIDDEN-LOWERING-LEADING-MATRIX-AUDIT.md",
        (
            "LOCALIZED FULL-LAYER VANDERMONDE TRIANGULARITY        PROVED",
            "UNIT/PRIMITIVE FULL-SPECTRAL PIVOT                    FALSE FOR B>=1",
            "UNIFORM HIDDEN-LOWERING VANISHING                     FALSE",
            "FIRST ACTUAL HIDDEN-LOWERING CLASS                    EXPLICIT, A=1",
            "ADJACENT PROJECTION STRICTNESS, QUOTIENT FILTRATION   PROVED",
            "CONTROLLED MULTILEVEL LOWERING COMPLEX                OPEN",
        ),
    )
    require(
        "AFREC-BASED-MULTILEVEL-LOWERING-COMPLEX.md",
        (
            "FINITE BASED MULTILEVEL LOWERING ALGORITHM          PROVED",
            "TERMINATION AT EVERY FINITE CUTOFF                  PROVED",
            "LOCALIZED STRICT ACTUAL-IMAGE PRESENTATION          PROVED",
            "A=1 COMPLETE 5+8+5 LOWERING BASIS                   COMPUTED EXACTLY",
            "UNIVERSAL PLUECKER-ONLY GENERATION                  INSUFFICIENT",
            "SIMULTANEOUS ADJACENT COMMON-BULK HEIGHT BOUND      OPEN",
        ),
    )
    require(
        "AFREC-SPLIT-KERNEL-COMMON-BULK-THEOREM.md",
        (
            "SPLIT-KERNEL COMMON-BULK THEOREM                    PROVED",
            "SPECIALIZED LINEAR SYZYGIES FOR P_(q,J,s)           PROVED ALL RANKS",
            "FINITE DETERMINANT-CONTENT CANCELLATION              EXACT",
            "ARCHIMEDEAN DETERMINANT-VOLUME CANCELLATION          EXACT",
            "ACTUAL ROY SKI WITH SUBCRITICAL |aD|                 OPEN",
            "FINITE-CUTOFF FREA                                   OPEN",
        ),
    )
    require(
        "AFREC-ACTUAL-ROY-SKI-PRIMITIVE-RETURN-AUDIT.md",
        (
            "PRIMITIVE RETURNED VECTOR FROM A DISPLAYED M,B       CONSTRUCTIVE",
            "RETURNED FACTOR a                                    EXACT CONTENT RATIO",
            "FIXED-COMPLEMENT LOCALIZATION D                      EXACT SMITH FORMULA",
            "A=1 EXTERIOR PACKET HAS CONSTANT-LINE RANK DROP      FALSE",
            "ACTUAL ROY M_N,B_N,PRIMITIVE CONSTANT EMITTED        OPEN",
            "ACTUAL ROY SKI WITH log|aD|=o(N^u)                   OPEN",
        ),
    )
    require(
        "T4-ACTUAL-ENDPOINT-FINITE-SKI-AUDIT.md",
        (
            "POINTWISE ALL-WINDOW q>=0 SKI                        EXACT",
            "INCLUSION-NATURAL BOUNDED SPLIT                      PROVED",
            "POINTWISE SIMULTANEOUS BULK LOWERING/ENLARGEMENT      PROVED",
            "a / lambda / D / Dopt                               3 / 0 / 1 / 1",
            "DECLARED ROY G-INVARIANCE                             OPEN",
            "AFREC EXTERIOR SAME-OBJECT IDENTIFICATION             OPEN",
            "WEIGHTED SAME-OBJECT GRAM RATIO                       OPEN",
            "MASULLO_940_PAGE_ROUTE                               EXCLUDED_FALSE_PROOF",
        ),
    )
    require(
        "ROY-LINEAR-PRIME-FILTERED-TRIANGULAR-LOWERING-AUDIT.md",
        (
            "old AFREC tangent-lowering-stable SKI lift                         IMPOSSIBLE",
            "intrinsic connecting class [e] in K/K_0                            NONZERO",
            "D_tri divides the same pure constant c_e                          PROVED",
            "log D_tri=o(N^u)                                                  PROVED",
            "Gate I                                                            OPEN",
            "Schanuel                                                   NOT CLAIMED",
        ),
    )
    require(
        "T2-T4-GROWING-WEIGHTED-SKI-ASSEMBLY-AUDIT.md",
        (
            "ABSTRACT GROWING MULTI-FIBRE ASSEMBLY                  PROVED",
            "EXISTING T2 WINDOWS ON ACTUAL COEFFICIENT SOURCE       TYPE NO-GO",
            "PLUECKER METRIC PULLBACK IS A QUADRATIC GRAM           FALSE",
            "q=2 RAW PULLBACK CROSS ENERGY FRACTION                 19097/51414",
            "MINIMAL LINEARIZED-EXTERIOR PROVIDER                   SPECIFIED",
            "GATE I / SCHANUEL                                      OPEN",
        ),
    )
    require(
        "T2-T4-RAW-WEIGHTED-TERMINAL-UNIFORM-BOUND.md",
        (
            "9/2 <= mu_q <= 198",
            "raw weighted reciprocal height                         O(1)",
            "seven-layer/falling metric same-object assembly          OPEN",
            "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
            "Gate I / Schanuel                                       OPEN",
        ),
    )
    require(
        "A2-FIXED-PRECISION-NOGO-RENORMALIZED-VALUATION-TARGET.md",
        (
            "fixed-precision vanishing-time lemma                    PROVED",
            "precision-five residue-two instance                     PROVED",
            "all fixed precisions for the actual orbit                CONDITIONAL ON DRIFT",
            "RenormalizedBoundaryReturn interface                    DEFINED",
            "Schanuel                                             NOT CLAIMED",
        ),
    )
    require(
        "A2-Z1-PRECISION6-RHO2-RENORMALIZATION-AUDIT.md",
        (
            "cutoff-five general 133-state closure                    FALSE",
            "five external source states                         IDENTIFIED",
            "actual-orbit x_(14+4j)=q^j x_14 mod q^6              PROVED",
            "H_22 normalized q^5 coefficient                     NONZERO",
            "fixed-precision route to all-order nonvanishing       REFUTED",
            "BinaryDoubleHasseStrictness                              OPEN",
            "Schanuel                                             NOT CLAIMED",
        ),
    )
    require(
        "DIVIDED-SQUARE-PLUCKER-LINEARIZATION-AUDIT.md",
        (
            "integral Gamma^2 Pluecker linearization                  PROVED",
            "no division by two / no localization                     PROVED",
            "quartic raw scaling becomes quadratic Gamma^2 Gram       PROVED",
            "actual T4 -> Gamma^2 source comparison                     OPEN",
            "Gate I / Schanuel                                         OPEN",
        ),
    )
    require(
        "RAW-TO-ACTUAL-WEIGHTED-TERMINAL-SPECTRAL-TRANSFER.md",
        (
            "RAW BOUND ALONE -> WeightedTerminalEstimate                 FALSE",
            "9/(2 kappa_N) <= mu_act,N <= 198 kappa_N",
            "RawActualTerminalComparison(N)",
            "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
            "Gate I / Schanuel                                           OPEN",
        ),
    )
    require(
        "T2-ACTUAL-POSTFRAME-GAMMA2-TRANSVERSE-GRAM-AUDIT.md",
        (
            "integral Gamma^2 -> seven-layer Lambda^2 map          PROVED",
            "rank-nine primitive kernel splitting                  PROVED",
            "positive integral transverse Gram                     PROVED",
            "all-B actual-orbit central survival                    OPEN",
            "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        ),
    )
    require(
        "ROY-LINEAR-PRIME-WEYL-SPENCER-TOTALIZATION-AUDIT.md",
        (
            "boundary-only square-zero totalization                        IMPOSSIBLE",
            "exact weighted comparison exponent                            lcm(1,...,K+1)",
            "both filtered leakage arrows absorbed integrally              PROVED",
            "endpoint-compatible face-to-Weyl comparison                   OPEN",
            "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        ),
    )
    require(
        "STOCHASTIC-DERANDOMIZATION-GATE-I-AUDIT.md",
        (
            "FINITE SAMPLE -> EXACT RATIONAL GRAM CERTIFICATE             PROVED",
            "RANDOM FRAME CREATES A RAW->ACTUAL SAME-OBJECT MAP            FALSE",
            "POSITIVE PATH MASS IMPLIES ODD BINARY LEADING COEFFICIENT     FALSE",
            "OddMinimalPathProvider(j)",
            "MASULLO_940_PAGE_ROUTE                         EXCLUDED_FALSE_PROOF",
            "GATE I / SCHANUEL                                             OPEN",
        ),
    )
    require(
        "SIMULATED-MULTIPLICITY-THETA-PROVIDER.md",
        (
            "SIMULATED_MULTIPLICITY_ABSTRACT_THEOREM: PROVED",
            "FINITE_FILTERED_MODEL: VERIFIED",
            "SINGLE_JET_CEILING_BYPASS: CONDITIONAL",
            "sum_(p in P_N) r_(p,N) log p",
            "SAME_OBJECT_A_N_RETURN: OPEN",
            "GATE_I: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "ROY-LINEAR-PRIME-SIMULATED-MULTIPLICITY-PACKET-AUDIT.md",
        (
            "formal associated-graded label independence                 PROVED",
            "positive finite-place gain from label determinant            ZERO",
            "active endpoint prefix nonvanishing                           FALSE",
            "same-a return of complete coherence                           TRIVIAL 0=0",
            "primitive cells themselves simulate multiplicity              NO",
            "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        ),
    )
    require(
        "T4-ACTUAL-SIMULATED-MULTIPLICITY-PACKET-AUDIT.md",
        (
            "ACTUAL_GROWING_GRADED_PACKET: PROVED",
            "CUMULATIVE_V3_BEFORE_EVALUATION: r ON PREFIX r",
            "DISTINGUISHED_CONSTANT_CERTIFICATE: a_q=3",
            "SAME_ACTUAL_EVALUATION_SMITH_CONTENT: 3",
            "CUMULATIVE_RETURN_TO_COMMON_INTEGER: IMPOSSIBLE_FOR_THIS_PACKET",
            "GATE_I: OPEN",
        ),
    )
    require(
        "A2-Z1-RHO2-FIRST-BOCKSTEIN-LEADING-FORM-AUDIT.md",
        (
            "rho=2 n=18..82 valuation d and leading coefficient one      EXACT",
            "largest audited return j                                      16",
            "explicit kernel/cokernel/Bockstein pattern              CONSTRUCTED",
            "all-d symbolic dual and rank recurrence                       OPEN",
            "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        ),
    )
    require(
        "T4-ACTUAL-MULTINODE-VANDERMONDE-RETURN-AUDIT.md",
        (
            "FINITE_MULTINODE_MATRIX_3V: PROVED",
            "VANDERMONDE_TOP_EXTERIOR_RETURN_INDEX: EXACT",
            "RETURN_TO_ORIGINAL_A_Q_EQUALS_3: IMPOSSIBLE AT RANK R_GE_2",
            "NEW_RESULTANT_CERTIFICATE_CONSUMER: OPEN",
            "rho < min(u/3,u-t0)=3/20",
            "GATE_I: OPEN",
        ),
    )
    require(
        "A2-Z1-RHO2-ALLD-FIRST-BOCKSTEIN-CERTIFICATE.md",
        (
            "closed rho=2 dual feasible and optimal for every d>=4          PROVED",
            "displayed K_i complete kernel basis for every d>=4             PROVED",
            "first Bockstein anti-identity for every d>=4                    PROVED",
            "rho=2 binary leading coefficient for every return              PROVED",
            "rho=2 rational/binary initial-order equality                   PROVED",
            "BinaryDoubleHasseStrictness on this residue                    PROVED",
            "TwoPrimaryPrimitiveContent on this residue                     PROVED",
            "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        ),
    )
    require(
        "A2-Z1-RATIONAL-ALLN-FIRST-BOCKSTEIN-CERTIFICATE.md",
        (
            "rational closed dual for every n>=7                         PROVED",
            "rational first-Bockstein determinant +/-81                  PROVED",
            "ord_q^Q H_n=mu_n for every n>=7                             PROVED",
            "rational/binary initial-order equality for every n>=7        PROVED",
            "BinaryDoubleHasseStrictness for n=3,4 and every n>=6          PROVED",
            "n=5 first binary page                              SINGULAR, CLOSED PAGE2",
            "TwoPrimaryPrimitiveContent for every n>=3                     PROVED",
            "Schanuel                                             NOT CLAIMED",
        ),
    )
    require(
        "A2-Z1-BINARY-REMAINING-RESIDUES-ALLD-CERTIFICATE.md",
        (
            "rho=0 binary leading coefficient for every d>=4               1",
            "rho=1 binary leading coefficient for every d>=4               1",
            "rho=3 first Bockstein for every d>=4               ANTI_IDENTITY_2",
            "rho=3 binary leading coefficient for every d>=4               1",
            "BinaryDoubleHasseStrictness              PROVED for n=3,4 and every n>=6",
            "n=5 first binary page                         GENUINELY SINGULAR, CLOSED",
            "TwoPrimaryPrimitiveContent                        PROVED for every n>=3",
            "Schanuel                                             NOT CLAIMED",
        ),
    )
    require(
        "T4-ACTUAL-HIGHER-RANK-CONSUMER-INVENTORY-AUDIT.md",
        (
            "EXISTING_SAME_OBJECT_HIGH_RANK_CONSUMER: NONE",
            "AFREC_53_TO_22_DIRECT_USE: NOT_TYPED_AND_IMPOSSIBLE_LABEL_PRESERVING",
            "T2_EXTERIOR_CHAIN_CONSUMER_RANK: ONE",
            "MINIMAL_NEW_INTERFACE: GradedAlternatingRoyConsumer",
            "GATE_I: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "RH-THETA-PREFIX-RETURN-VS-T4-VANDERMONDE-AUDIT.md",
        (
            "RH_BOOK_INTEGRAL_PREFIX_IDENTITY:              SOURCE-ANCHORED",
            "RH_SHORT_CHAIN_GRAM_FACTORIZATION:             SOURCE-ANCHORED",
            "RH_QUADRATIC_EXCHANGE_COST:                    RETAINED, NOT DECLARED FREE",
            "T4_INTEGRAL_PREFIX_LADDER:                     OPEN",
            "T4_HIGH_RANK_COMMONROY_CONSUMER:               OPEN",
            "T4IntegralPrefixReturnProvider(N,m)",
            "SCHANUEL_PROVED:                               FALSE",
        ),
    )
    require(
        "T4-NEWTON-DIVIDED-POWER-RETURN-AUDIT.md",
        (
            "FALLING_CHANGE_ON_LITERAL_PACKET: UNIMODULAR",
            "BINOMIAL_EVALUATION_MATRIX: UNIT_LOWER_TRIANGULAR",
            "BINOMIAL_OVERLATTICE_INDEX: product_(s=0)^(r-1) s!",
            "DETERMINANT_LINE_RETURN_COST: EXACTLY_VANDERMONDE",
            "EXISTING_T4_HASSE_OWNS_PRODUCTION_BINOMIAL_LATTICE: FALSE",
            "DISTINGUISHED_CONSTANT_CERTIFICATE: a_q=3",
            "GATE_I: OPEN",
        ),
    )
    require(
        "T4-UNRAMIFIED-UNIT-NODE-PROVIDER-AUDIT.md",
        (
            "UNRAMIFIED_UNIT_VANDERMONDE: PROVED",
            "GLOBAL_DEGREE_F_REALIZATION: PROVED",
            "LOCAL_3_ADIC_DISCRIMINANT_COST: ZERO",
            "T4_PACKET_BASE_CHANGE: PROVED",
            "SAME_OBJECT_MULTICONJUGATE_ROY_SMALLNESS: OPEN",
            "SAME_OBJECT_WEIGHTED_GRAM: OPEN",
            "RETURN_TO_RATIONAL_A_Q_EQUALS_3: OPEN",
            "GATE_I: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-UUN-ROY-CONJUGATE-WEIGHTED-GRAM-AUDIT.md",
        (
            "UUN_SELECTED_RESTRICTION_GRAM: PROVED",
            "UUN_FULL_T4_INTEGRAL_COMPLEMENT: PROVED",
            "ALL_CONJUGATE_ROY_SMALLNESS_FROM_NODE_THREE: FALSE",
            "SAME_NODE_PRODUCTION_HASSE_MATRIX: PROVED_UNIMODULAR",
            "PRODUCTION_HASSE_ROY_SMALLNESS: OPEN",
            "TRANSLATED_GAMMA2_DIRECT_SUM: ABSTRACTLY_POSITIVE",
            "T2_GAMMA2_GROWING_COMPLEMENT: NOT_SUPPLIED",
            "GATE_I: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-PRODUCTION-HASSE-PREFIX-EXCHANGE-AUDIT.md",
        (
            "SELECTED_HASSE_CONSUMER_C_R: UNIMODULAR",
            "SELECTED_TOP_EXTERIOR_CERTIFICATE: 3^r_NEW_NOT_A_Q",
            "FULL_PHI_PURE_PRODUCTION_INTERTWINER: FALSE",
            "FULL_PHI_MIXED_HASSE_EXCHANGE: PROVED",
            "SELECTED_PREFIX_EXCHANGE_ALGEBRA: CLOSED",
            "IPR_4_SCALAR_PREFIX_IDENTITY_AS_STATED: OPEN",
            "IPR_4_COMMONROY_SAME_OBJECT: OPEN",
            "IPR_7_HIGH_RANK_PRODUCT_FORMULA_CONSUMER: OPEN",
            "GATE_I: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-PRODUCTION-HASSE-ANALYTIC-ATTACHMENT-AUDIT.md",
        (
            "PRODUCTION_U_EQUALS_WALDSCHMIDT_DISC_VARIABLE: FALSE",
            "LAMBDA3_PRODUCTION_HASSE_IS_DECLARED_ROY_ROW: FALSE",
            "POSITIVE_HASSE_ROW_DESCENDS_ARBITRARY_RELATION: FALSE",
            "SPLIT_FOUR_FACE_AUTOMATIC_REPAIR: FALSE",
            "SAME_OBJECT_ANALYTIC_ATTACHMENT: OPEN",
            "CAUCHY_CONDITIONAL_IS_NOT_A_PROOF",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-DUAL-CONORMAL-PRODUCTION-HASSE-COCYCLE-AUDIT.md",
        (
            "BARE_POSITIVE_HASSE_COCYCLE: FALSE",
            "MINIMAL_PARABOLA_OBSTRUCTION_CLASS: -6 e_0",
            "GRAPH_CONORMAL_DUAL_COCYCLES: PROVED_ALL_ORDER",
            "SPLIT_FOUR_FACE_EXTENSION_AFTER_GRAPH_COMPLETION: PROVED",
            "DECLARED_ROY_LEFT_ROW_EXPANSION: IMPOSSIBLE_IN_LITERAL_ENDPOINT",
            "MIXED_EXCHANGE_RIGHT_ACTION: PROVED_NOT_A_LEFT_ROW_EXPANSION",
            "CONDITIONAL_COEFFICIENT_BUDGET: SUBCRITICAL",
            "ACTUAL_ENDPOINT_GRAPH_CONORMAL_ARROW: OPEN",
            "SAME_OBJECT_ANALYTIC_ATTACHMENT: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-ACTUAL-GRAPH-CONORMAL-REALIZATION-OBSTRUCTION-AUDIT.md",
        (
            "ACTUAL_SAME_ENDPOINT_GRAPH_REALIZATION: IMPOSSIBLE",
            "GRAPH_COKERNEL: AMBIENT_JET_LATTICE_NOT_RELATION_QUOTIENT",
            "HOMOLOGY_PRESERVING_CORRECTION: IMPOSSIBLE_IF_E_MF_NONZERO",
            "INTEGRALITY_AND_PREFIX_COMPATIBILITY_OF_GRAPH: PROVED",
            "GRAPH_SHEAR_HEIGHT: SUBCRITICAL",
            "CONORMAL_FIRST_THICKENING_ROUTE: CONDITIONAL_NEW_GATE",
            "ROY_SMALLNESS_AND_WEIGHTED_GRAM: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "GRADED-ALTERNATING-ROY-INDEPENDENT-SMALL-COLUMNS-AUDIT.md",
        (
            "RAW_WALDSCHMIDT_INDEPENDENT_SMALL_COLUMNS: PROVED",
            "RAW_INDIVIDUAL_NOT_MERELY_PRODUCT_SMALLNESS: PROVED",
            "ONE_P_MONOMIAL_SHIFTS_ARITHMETIC_INDEPENDENCE: FALSE",
            "BOMBIERI_VAALER_PRODUCT_EQUALS_T2_WEIGHTED_GRAM: FALSE",
            "ACTUAL_T4_ENDPOINT_SURVIVAL_OF_R_SHORT_COLUMNS: OPEN",
            "MINIMAL_NEW_THEOREM: RestrictedMultiAuxiliaryRoySurvival",
            "GRADED_ALTERNATING_ROY_CONSUMER: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-THETA-JET-LIFTED-ENDPOINT-SURVIVAL-BUDGET-AUDIT.md",
        (
            "SINGLE_LEVEL_ENDPOINT_RANK_BEATS_SHORT_CODIMENSION: FALSE",
            "THETA_JET_RANK_THRESHOLD: rho>1/2",
            "CURRENT_RHO_33_OVER_50_CLEARS_THRESHOLD: TRUE",
            "FORMAL_REPEATED_SAME_ENDPOINT_GAINS_RANK: FALSE",
            "GRAPH_CONORMAL_COCYCLES_IMPLY_SYMBOL_RANK: FALSE",
            "ACTUAL_THETA_JET_ENDPOINT_RANK: OPEN",
            "RESTRICTED_MULTI_AUXILIARY_ROY_SURVIVAL: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-PRINCIPAL-INFINITESIMAL-THICKENING-RANK-RETURN-AUDIT.md",
        (
            "PRINCIPAL_THICKENING_GRADED_H_COPY_THEOREM: PROVED",
            "MONIC_BOX_RANK_LOWER_BOUND: PROVED",
            "OVERTHICKENED_BOX_MAP_INJECTIVE: PROVED",
            "THICKENED_ENDPOINT_RANK_GROWTH: PROVED_IN_PRINCIPAL_MODEL",
            "THICKENED_SURVIVAL_IMPLIES_ORIGINAL_SURVIVAL: FALSE",
            "EXTRA_THETA_LAYERS_LIE_IN_RELATIVE_CONORMAL_KERNEL: TRUE",
            "HIGHER_INFINITESIMAL_CONORMAL_RETURN: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "RESTRICTED-MULTIAUXILIARY-ROY-SURVIVAL-AUDIT.md",
        (
            "COEFFICIENT_JET_RESTRICTED_SURVIVAL: PROVED",
            "RAW_ANALYTIC_ROY_RESTRICTED_SURVIVAL: PROVED",
            "ABSTRACT_R_CURVE_EQUALS_N^t0_RANK_OBSTRUCTION: INAPPLICABLE_TO_FULL_JET_TUPLE",
            "CONTROLLED_SINGLE_NODE_COEFFICIENT_BLOCK_INVERSE: PROVED",
            "ACTUAL_T4_TOTALIZATION_RESTRICTED_SURVIVAL: OPEN",
            "PRINCIPAL_THICKENED_SYMBOL_RANK: PROVED",
            "GRADED_ALTERNATING_ROY_CONSUMER: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-MOVING-PRINCIPAL-HASSE-THICKENING-RETURN-AUDIT.md",
        (
            "STATIC_THICKENING_PRODUCTION_HS_ENDOMORPHISM: FALSE",
            "MOVING_THICKENING_TRANSLATION_ISOMORPHISM: PROVED",
            "INTEGRAL_PREFIX_COMPATIBILITY: PROVED",
            "PARABOLA_FIRST_CONORMAL_VELOCITY: -6",
            "MOVING_RETURN_PRESERVES_RELATION_SMITH_DATA: PROVED",
            "LITERAL_T4_FOUR_FACE_MOVING_IDENTIFICATION: OPEN",
            "MOVING_WEIGHTED_EXTERIOR_PRODUCT_FORMULA: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "THETA-INFINITESIMAL-THICKENING-PARAMETER-REOPTIMIZATION-AUDIT.md",
        (
            "ROY_2001_FULL_EXPONENT_SYSTEM: PASS",
            "RAW_WALDSCHMIDT_SHORT_SPACE: PASS",
            "EXACT_NORMAL_DEPTH_SYNCHRONIZATION: REQUIRED",
            "CONDITIONAL_THETA_RANK_MARGIN: 7/60",
            "OLD_HARD_CODED_CHECKERS_CERTIFY_NEW_TUPLE: FALSE",
            "NEW_TUPLE_AS_GLOBAL_DROP_IN_REPLACEMENT: NOT YET",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-ALLB-POSTFRAME-PLUCKER-SPAN-ROTATION-AUDIT.md",
        (
            "B=5,...,32 ambient primitive-line rank 28             PROVED",
            "joint seven-layer projection ranks (4,9,9,13,5,4,1)  PROVED",
            "fixed K_5/K_6 identity fold                           STRICT NO-GO",
            "moving adjacent-window residual provider              CONDITIONAL_ON_J_s",
            "cross-cutoff J_s:p_(5+s)^prim->r_s                    OPEN_FIRST_TYPE_GAP",
            "MovingDefectJetReturn finite Pascal package            CONSTRUCTED_CANDIDATE",
            "Gate I / Schanuel                                      OPEN",
        ),
    )
    require(
        "T4-MOVING-T2-PLUCKER-ADJACENT-RESIDUAL-AUDIT.md",
        (
            "formal rational A_n independence and positive Gram          PROVED",
            "same-cutoff actual T2 source identification                  NOT CONSTRUCTED",
            "actual changing-mode map on the standard Z^45 lattices      NOT INTEGRAL",
            "actual T2 constant/evaluation and endpoint return            NOT CONSTRUCTED",
            "all-B nonzero actual orbit p_B                               OPEN",
            "moving-chain replacement of the rank-28 provider             FAILS AS TYPED",
            "J_s:Z p_(5+s)^prim -> r_s(F_T2(B_*))",
        ),
    )
    require(
        "T4-LITERAL-QT4-FIRST-JET-TOTALIZATION-OBSTRUCTION-AUDIT.md",
        (
            "CURRENT_FIRST_JET_Q_T4_RESTRICTED_SURVIVAL: IMPOSSIBLE_FOR_R_AT_LEAST_3",
            "CURRENT_FIRST_JET_TOTALIZED_FREE_RANK: EXACTLY_2",
            "CURRENT_FIRST_JET_TOTALIZED_SMITH_GROUP: PROVED_ALL_WINDOWS",
            "PRIMITIVE_INTEGRAL_LITERAL_TO_ACTUAL_COMPARISON: IMPOSSIBLE_MOD_3",
            "DEPTH_GROWING_HASSE_Q_T4: NOT_EMITTED",
            "REDUCED_POINT_HASSE_PROLONGATION_GIVES_GROWING_HOMOLOGY: FALSE",
            "TOTALIZED_RESTRICTED_ROY_SURVIVAL: OPEN_AFTER_ENDPOINT_REPLACEMENT",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-SAME-OBJECT-CROSS-CUTOFF-RANK2-OBSTRUCTION-AUDIT.md",
        (
            "canonical cross-cutoff defect descent at B=5->7       DISPROVED",
            "lattice-bundle-only repair                            DISPROVED",
            "minimal correction rank                              2 PROVED",
            "rank-two corrected rational defect comparison         CONSTRUCTED_FIRST_STEP",
            "contractible repair preserving canonical T2 projection DISPROVED",
            "horizontal direct-limit Pluecker capacity             <=6",
            "actual same-object J_s                                OPEN",
            "RankTwoDefectCorrectionRealization",
        ),
    )
    require(
        "T4-MONIC-MOVING-ROY-HASSE-FLAG-AUDIT.md",
        (
            "MONIC_RESTRICTED_REES_FLAG_PRIMITIVE: PROVED",
            "RESTRICTED_CONORMAL_READOUT_CONTENT: 1",
            "MOVING_FLAG_TRANSLATION_ISOMORPHISM: PROVED",
            "ALL_T_PREFIXES_COMPATIBLE: PROVED",
            "RESTRICTED_THETA_RANK: a(A+1)",
            "NEW_FLAG_SMITH_HEIGHT: 0",
            "ACTUAL_Q_T4_FLAG_PRESERVATION: OPEN",
            "T2_WEIGHTED_EXTERIOR_IDENTIFICATION: OPEN",
            "TOTALIZED_MONIC_MOVING_ROY_FLAG: CANDIDATE_THEOREM",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-PRINCIPAL-ANISOTROPIC-THICKENING-CONTENT-BUDGET-AUDIT.md",
        (
            "fixed-principal anisotropic normal-form denominator       PROVED",
            "exact f-adic layer determinant                            PROVED",
            "selected rank-r exterior content bound                    PROVED",
            "active exponent 2rho=33/25<u=27/20                       PROVED",
            "literal four-face moving identification                   OPEN",
            "actual T2 weighted exterior comparison                    OPEN",
            "PrincipalMovingWeightedReturn",
            "Gate I / Schanuel                                         OPEN",
        ),
    )
    require(
        "T4-DEPTH-GROWING-HASSE-QT4-FINITE-MODEL-AUDIT.md",
        (
            "DEPTH_GROWING_TENSOR_ENDPOINT_H0: PROVED_FIXED_Q",
            "TWO_LITERAL_FREE_QH_CHANNELS: PROVED_FIXED_Q",
            "THETA_H_BASED_H0_INJECTION: PROVED_AS_NEW_AUGMENTATION",
            "PRODUCTION_INDUCES_THETA_H_INJECTION: FALSE",
            "TOP_ZERO_ROW_PREFIX_NATURALITY: FALSE",
            "EARLIEST_TYPE_GAP: MISSING_RAW_TO_TOP_ZERO_ROW_AUGMENTATION",
            "TOTALIZED_MONIC_MOVING_ROY_FLAG: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-MOVING-FLAG-RETURNED-FACE-HOMOLOGY-AUDIT.md",
        (
            "MOVING_FLAG_COEFFICIENT_DIAGRAM_COMMUTES: PROVED",
            "MOVING_FLAG_RETURNED_COEFFICIENT_OPERATOR: 0",
            "VECTOR_ROY_READOUT_PRESERVED: PROVED",
            "CO_MOVING_SCALAR_AUGMENTATION_COMMUTES: PROVED",
            "FIXED_POINT_SCALAR_AUGMENTATION_COMMUTES: FALSE",
            "PARABOLA_FIRST_CONSTANT_PROJECTION: 6",
            "SPLIT_FOUR_FACE_KILLS_STATIC_OBSTRUCTION: FALSE",
            "CLAUSES_3_4_ON_RESTRICTED_MOVING_FLAG: PROVED",
            "LITERAL_Q_T4_RETURNED_FACE_IDENTIFICATION: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-DEPTH-GROWING-HASSE-FLAG-TO-T2-WEIGHTED-EXTERIOR-AUDIT.md",
        (
            "COEFFICIENT_EXTENDED_TWO_QH_CHANNELS_RANK               2dH",
            "RANK_TWO_CORRECTION_AFTER_H_LAYER_TENSOR                EXACTLY 2H",
            "RESTRICTED_WH2_RESIDUAL_RANK_MATCH                     EXACT_ALGEBRAIC",
            "FIXED_SCALAR_TWO_RESIDUAL_GROWING_PROVIDER              STRICT NO-GO",
            "ACTUAL_DEPTH_GROWING_T2_WEIGHTED_EXTERIOR               OPEN",
            "B_lambda(x,y)=lambda(xy)",
            "O(H log N)=O(N^(33/50) log N)=o(N^(27/20))",
            "DepthGrowingActualExteriorResolution",
        ),
    )
    require(
        "T4-CONSTANT-CERTIFICATE-EXTRACTION-AUDIT.md",
        (
            "OPERATOR_VANDERMONDE_SNF: (3^j*j!) repeated (A+1) times",
            "MAXIMAL_MINOR_IDEAL_UNIT_FOR_H_GE_2: FALSE",
            "MINIMAL_UNIVERSAL_CONSTANT_MULTIPLIER: (H-1)!",
            "EXPLICIT_PRIMITIVE_EXTRACTION_ROW: PROVED",
            "EXTRACTION_ROW_LOG_HEIGHT: O(H log H)",
            "RANK_INDEPENDENCE_IMPLIES_UNIT_IDEAL: FALSE",
            "PRIMITIVE_INPUT_IMPLIES_UNIT_OUTPUT_IDEAL: FALSE",
            "SAME_COMMONROY_INTEGER_EXTRACTION: CONDITIONAL_ON_ELIMINATION_IDEAL",
            "CONSTANT_CERTIFICATE_EXTRACTION: CONTROLLED_ISOGENY_ONLY",
            "LITERAL_Q_T4_CONSTANT_RETURN: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-RAW-TOP-ROW-AUGMENTATION-COUPLING-AUDIT.md",
        (
            "PRODUCT_SPENCER_CHAIN_EQUATION: IMPOSSIBLE",
            "Q2_SPENCER_KERNEL_ESCAPE_RANK: 4",
            "Q2_SPENCER_KERNEL_ESCAPE_SMITH: (1,2,2,2)",
            "MINIMAL_PRIMITIVE_TARGET_COUPLING_ROWS: 5",
            "MINIMAL_UNIT_SOURCE_COLLAR_ROWS: 1",
            "FIXED_MAX_Q2_STRICT_COUPLED_CHAIN_MAP: PROVED",
            "FIXED_MAX_Q2_TOP_THETA_AUGMENTATION: PROVED_ON_NEW_ENDPOINT",
            "OLD_TOP_CLASS_PERSISTENCE_LENGTH: 1",
            "CROSS_Q_TOP_CLASS_ACCUMULATION: IMPOSSIBLE",
            "ACTUAL_T4_LABEL_MAP: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "RECENT-2024-2026-ARITHMETIC-CERTIFICATE-AND-AX-SCHANUEL-TOOLS-AUDIT.md",
        (
            "CLASSICAL_SCHANUEL_PROOF_2024_2026_FOUND: FALSE",
            "CDT_ADELIC_ONCE_PAID_FRAMEWORK: TRANSFER_CANDIDATE",
            "EKEDAHL_POONEN_UNIT_IDEAL_SIEVE: CONDITIONAL_HIGH_PRIORITY",
            "ROY_SHORT_MOD_P_EQUIDISTRIBUTION: NOT_SUPPLIED",
            "ALL_PRIME_COMMON_ZERO_TAIL: NOT_SUPPLIED",
            "RoyShortUnitIdealSieve(N)",
            "a set S_N of m>=3 actual Roy-short output tuples",
            "UNIT-IDEAL BEZOUT HEIGHT o(N^(27/20))                   OPEN",
            "delta(q_N)=1 FROM CURRENT STOCHASTIC TOOLS              NOT PROVED",
            "classical Schanuel conjecture                      OPEN",
        ),
    )
    require(
        "T4-ROY-SMALL-UNIT-IDEAL-SIEVE-AUDIT.md",
        (
            "GOOD_PRIME_OUTPUT_EQUIDISTRIBUTION_FOR_FULL_BOX: PROVED",
            "GOOD_PRIME_LOCAL_BAD_BOUND: O(p^(1-H))",
            "LOCAL_EULER_TAIL_CONVERGES_FOR_H_GE_3: PROVED",
            "FULL_OPERATOR_LOCAL_ADMISSIBILITY_ALL_PRIMES: PROVED",
            "ROY_SHORT_RATIONAL_COMMON_FACTOR_AVOIDANCE: OPEN",
            "ROY_SHORT_MOD_P_EQUIDISTRIBUTION: OPEN",
            "ROY_SHORT_SQUAREFREE_MODULUS_EQUIDISTRIBUTION: OPEN",
            "ROY_SHORT_LARGE_PRIME_EKEDAHL_TAIL: OPEN",
            "AFFINE_SPAN_DIMENSION_IMPLIES_LOCAL_ADMISSIBILITY: FALSE",
            "DELTA_Q_EQUALS_ONE_BY_CURRENT_SIEVE: NOT PROVED",
            "MINIMAL_NEW_THEOREM: RoySmallEkedahlEquidistribution",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-ACTUAL-MINIMAL-COUPLING-REALIZATION-AUDIT.md",
        (
            "ACTUAL_SPLIT_FOUR_FACE_LOWER_LEFT_COUPLING: ZERO",
            "GLOBAL_RESOLUTION_PRODUCTION_KERNEL_DETECTION: IMPOSSIBLE",
            "DUAL_GRAPH_CONORMAL_BIDEGREE_MATCH: FALSE",
            "LITERAL_TAIL_Q2_PRIMITIVE_REALIZATION: FALSE",
            "LITERAL_TAIL_RESIDUAL_SMITH_Q2: (2,2,2)",
            "ALL_Q_SMITH_MINIMAL_COUPLING_ROWS: 2q+1",
            "ALL_Q_FORMULA_ACTUAL_LABEL_OWNER: MISSING",
            "ACTUAL_T4_MINIMAL_COUPLING_REALIZATION: NOT_CONSTRUCTED",
            "TOTALIZED_MONIC_MOVING_ROY_FLAG: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-POST-SIEVE-BEZOUT-HEIGHT-AUDIT.md",
        (
            "GENERIC_UNIT_IDEAL_BEZOUT_LOG_L1: O(A(log H+log(mA)))",
            "GENERIC_BOUND_EXPONENT: 6/5+eta",
            "GENERIC_SUBCRITICAL_HEIGHT_THRESHOLD: eta<3/20",
            "LOG_H_ONLY_o(N^u)_SUFFICIENT: FALSE",
            "CURRENT_LOG_H_EXPONENT: 1",
            "CURRENT_GENERIC_BEZOUT_EXPONENT: 11/5",
            "CURRENT_GENERIC_BEZOUT_SUBCRITICAL: FALSE",
            "A_LOG_H_LOWER_BOUND_WITH_m_GE_3: PROVED",
            "UNIT_RESULTANT_PAIR_REMOVES_A_FACTOR: FALSE",
            "POST_SIEVE_CONSTANT_CERTIFICATE_EXTRACTION: OPEN",
            "RoySmallUnitIdealWithShortCompletion(N)",
            "GATE_I / SCHANUEL: OPEN",
        ),
    )
    require(
        "T4-LABEL-LOCAL-GAMMA-PRIMITIVE-CONE.md",
        (
            "LABEL_LOCAL_GAMMA_WIDTH: 0",
            "LABEL_LOCAL_GAMMA_ROWS: 2q+1",
            "UNIT_MINOR_DETERMINANT: (-1)^q",
            "AUGMENTED_COKERNEL: Z^2",
            "ADJACENT_CHAIN_MAP_WIDTH: 1",
            "SQUARE_ZERO_CONTINUATION: CONSTRUCTED",
            "ACTUAL_LABEL_OWNER: NEW_MAPPING_CONE_CELLS",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-PRESCRIBED-RESIDUE-ROY-APPROXIMATION-AUDIT.md",
        (
            "P_N == Z (mod M_N), M_N>1, WITH ORIGIN FILTRATION: IMPOSSIBLE",
            "PRIMORIAL PRESCRIBED-RESIDUE ROUTE: REFUTED",
            "ORIGIN-KERNEL CORRECTION OF THAT RESIDUE: IMPOSSIBLE",
            "ACTUAL OUTPUT UNIT IDEAL: IMPOSSIBLE (contained in (2,V))",
            "(H-1)! CONTROLLED ISOGENY COST: SUBCRITICAL",
            "ONCE-PAID COMMONROY USE OF THAT ISOGENY: CONDITIONAL",
            "OncePaidFactorialCommonRoyReturn",
            "LITERAL Q_T4 RETURN: OPEN",
            "GATE I: OPEN",
            "SCHANUEL PROVED: FALSE",
        ),
    )
    require(
        "T4-UNIVERSAL-EXTRACTION-MULTIPLIER-SIMULATED-MULTIPLICITY-AUDIT.md",
        (
            "UNIVERSAL_EXTRACTION_MULTIPLIER: (H-1)!",
            "SINGLE_CONSTANT_GUARANTEED_CORRECTED_GAIN: 0",
            "R_FOLD_CONSTANT_GUARANTEED_CORRECTED_GAIN: 0",
            "FULL_BLOCK_RAW_GAIN: v_p(D_H)",
            "FULL_BLOCK_SMITH_COST: v_p(D_H)",
            "FULL_BLOCK_NET_AFTER_SMITH_AND_RETURN: 0",
            "CURRENT_SCALAR_EVALUATION_R_FOLD_RETURN_FOR_R_GE_2: ZERO",
            "C_H_IS_SAME_COMMONROY_SIMULATED_MULTIPLICITY_PROVIDER: FALSE",
            "GATE_I / SCHANUEL: OPEN",
        ),
    )
    require(
        "T4-POST-SMITH-NONUNIT-THETA-DIAGONAL-AUDIT.md",
        (
            "EXISTING_POST_SMITH_NONUNIT_THETA_DIAGONAL: NONE",
            "Q2_ESCAPE_1_2_2_2_IS_THETA_GAIN: FALSE",
            "ALL_WINDOW_TAIL_2_PRIMARY_TORSION_IS_THETA_GAIN: FALSE",
            "ACTUAL_3I_PACKET_POST_SMITH_NET_GAIN: ZERO",
            "PRIMITIVE_GAMMA_CARRIER_SMITH_COST: ZERO",
            "CURRENT_SCALAR_RETURN_RANK_AT_Q1: ONE",
            "EARLIEST_FALSIFIABLE_NEW_WINDOW: q=1",
            "EARLIEST_NEW_CANDIDATE: PRIMITIVE_GAMMA_PLUS_SEPARATE_THETA_PLUS_RANK_TWO_RETURN",
            "GATE_I: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-GAMMA-CONE-PREFIX-READOUT-RETURN-AUDIT.md",
        (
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
        ),
    )
    require(
        "T4-ORIGIN-FILTERED-MULTINODE-LOCAL-ADMISSIBILITY-AUDIT.md",
        (
            "NODE-3 / PRIME-2 OBSTRUCTION SPECIAL: FALSE",
            "SINGLE INTEGER NODE c ORIGIN-BAD PRIMES: p | (c-1)",
            "MULTINODE COMMON ORIGIN-BAD PRIMES: p | gcd_s(c_s-1)",
            "NODE 2 ORIGIN-FORCED FINITE PRIME: NONE",
            "NODES 3 AND 6 COMMON ORIGIN-FORCED PRIME: NONE",
            "FIXED 3,6 RAW ROY SMALLNESS / HEIGHT: ADMISSIBLE",
            "SAME-OBJECT TWO-NODE COMMONROY ENDPOINT: OPEN",
            "UNIT IDEAL FOR THE ACTUAL SELECTED P_N: OPEN",
            "GATE I: OPEN",
            "SCHANUEL PROVED: FALSE",
        ),
    )
    require(
        "T4-TWO-NODE-DISCRETE-ROY-CONSUMER-Q1-AUDIT.md",
        (
            "RAW_SAME_ORBIT_NODES_3_6: EXACT",
            "RAW_RESULTANT_AND_RETURN_INDEX: 3",
            "LITERAL_ACTUAL_Q1_TWO_ROW_MATRIX: 3 V_(3,6)",
            "LITERAL_ACTUAL_Q1_SMITH: (3,9)",
            "JOINT_ORIGIN_PRIMES_2_AND_5: REMOVED",
            "SOLE_FINITE_PACKET_PRIME: 3",
            "MINIMAL_INTERPOLATION_DENOMINATOR: 3",
            "NODE_6_ACTUAL_COMMONROY_ANALYTIC_ROW: OPEN",
            "TWO_NODE_DISCRETE_ROY_CONSUMER_Q1: FINITE MODEL ONLY",
            "GATE I: OPEN",
            "SCHANUEL PROVED: FALSE",
        ),
    )
    require(
        "T4-Q1-GAMMA-TWO-NODE-T2-RANK2-CONSUMER-AUDIT.md",
        (
            "Q1_GAMMA_BOUNDARY_SMITH: ALL_UNITS",
            "Q1_GAMMA_FREE_QUOTIENT_RANK: TWO",
            "TWO_NODE_3_6_EVALUATION_SMITH: (1,3)",
            "ACTUAL_3I2_THEN_TWO_NODE_SMITH: (3,9)",
            "FORMAL_P5_P6_PLUCKER_MAP_SMITH: (1,1)",
            "FORMAL_P5_P6_STANDARD_GRAM: POSITIVE_DEFINITE",
            "FIXED_B_ACTUAL_T2_LINE_CONSUMER_RANK: ONE",
            "Q1_GAMMA_TO_ACTUAL_GRADE_MAP: NOT_CONSTRUCTED",
            "P5_P6_SAME_ACTUAL_T2_WEIGHTED_OBJECT: FALSE",
            "TWO_NODE_TO_ACTUAL_T2_WEIGHTED_CONSUMER: NOT_CONSTRUCTED",
            "GATE_I: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-Q1-LABEL-FILTERED-THETA-CLASSIFICATION.md",
        (
            "Q1_LABEL_FILTERED_THETA_PARAMETER_RANK: 5",
            "PRODUCTION_GRADE_RELATIVE_THETA: a*I_2",
            "UNEQUAL_GRADE_DIAGONAL: IMPOSSIBLE",
            "FORMAL_NONUNIT_RELATIVE_SMITH: (|a|,|a|)",
            "FORMAL_P_IDENTITY_CANDIDATE: EXISTS",
            "AMBIENT_UNIMODULAR_NONUNIT_GRADE: IMPOSSIBLE",
            "MINIMUM_NEW_GRADE_TO_TOP_ARROWS: 2",
            "ARITHMETICALLY_TYPED_THETA_PROVIDER: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-GAMMA-GRADE-TO-TOP-DOUBLE-ARROW-AUDIT.md",
        (
            "EXISTING_GRADE_TO_TOP_CROSS_BLOCK: ZERO",
            "RELATION_TENSOR_AUTOMATIC_SUPPLIER: FALSE",
            "RETURNED_FACE_CREATES_GRADE_TO_TOP: FALSE",
            "Q1_MINIMUM_NEW_ARROWS_FOR_RANK_TWO: 2",
            "Q1_PRIMITIVE_DOUBLE_ARROW: GL_2(Z)",
            "STRICT_LABEL_LOCAL_PRIMITIVE_PAIR: diag(+-1,+-1)",
            "FIXED_MAX_WINDOW_CHAIN_MAP: TRUE",
            "ADJACENT_WINDOW_NATURALITY: IMPOSSIBLE_NONZERO",
            "ROY_SMALL_SAME_OBJECT_DOUBLE_ARROW: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-Q1-ARITHMETIC-POST-SMITH-OPERATOR-AUDIT.md",
        (
            "Q1_GAMMA_BOCKSTEIN: ZERO AT EVERY PRIME",
            "COEFFICIENT_FROBENIUS_RELATIVE_SMITH: UNITS",
            "GRADE_FROBENIUS_Q1_ENDOMORPHISM: FALSE",
            "DWORK_Q1_DIAGONAL: (1,0)",
            "DWORK_AFTER_FROBENIUS: IDENTITY",
            "CARTIER_RELATIVE_SMITH: UNITS",
            "WITT_FV_FORCED_NONUNIT: p*I_2",
            "WITT_VERSCHIEBUNG_SMITH_COST: (p,p)",
            "WITT_CORRECTED_POST_SMITH_GAIN: ZERO",
            "GENUINE_Q1_POST_SMITH_NONUNIT_DIAGONAL: NONE",
            "GATE I: OPEN",
            "SCHANUEL PROVED: FALSE",
        ),
    )
    require(
        "T4-NYGAARD-FROBENIUS-POST-SMITH-THETA-AUDIT.md",
        (
            "NYGAARD_RAW_TWO_WEIGHT_SMITH_AT_I_EQUALS_P: (1,p)",
            "UNEQUAL_DIAGONAL_ARITHMETICALLY_FORCED: TRUE_IN_PRISMATIC_OBJECT",
            "DIVIDED_FROBENIUS_RETURN_COST: p",
            "NET_GAIN_WITH_DIVIDED_FROBENIUS_RETURN: 0",
            "ROY_GAMMA_PRISMATIC_REALIZATION: NOT_CONSTRUCTED",
            "GAMMA_GRADES_EQUAL_NYGAARD_GRADES: NOT_PROVED",
            "NYGAARD_AS_CURRENT_SCHANUEL_THETA_PROVIDER: CONDITIONAL_BRIDGE_MISSING",
            "GATE_I: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T2-FIXED-B5-SECOND-PLUCKER-DIRECTION-AUDIT.md",
        (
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
            "GATE_I: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-Q1-GAMMA-GEOMETRIC-REALIZATION-NOGO.md",
        (
            "GAMMA_TOP_CHAIN_DEGREES: (0,0)",
            "GAMMA_TOP_NATURAL_WEIGHT_GRADES: (w,w)",
            "GM_DE_RHAM_DEGREES: (0,1)",
            "P1_DE_RHAM_DEGREES: (0,2)",
            "KUMMER_1MOTIVE_WEIGHTS: (0,-2)",
            "PRISMATIC_NYGAARD_GRADES: (0,1)",
            "STRICT_GRADED_COMPARISON_MAX_RANK: 1",
            "LINEAR_LCI_COLOUR_SPLITTING: IMPOSSIBLE_WITHOUT_NEW_GRADING",
            "GAMMA_KUMMER_M2_REALIZATION: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-KUMMER-M2-TWO-NODE-GEOMETRIC-HOST-AUDIT.md",
        (
            "KUMMER_M2_WEIGHT_GRADED_FROBENIUS: (1,p), COVARIANT",
            "GOOD_CRYSTALLINE_PRIMES: p != 2",
            "INTEGRAL_NODE_PAIR_COMPARISON: p != 2,3",
            "P3_RESULTANT_OWNER_TRANSFER_TO_M2: IMPOSSIBLE INTEGRALLY",
            "F_AND_V_SMITH: (1,p) AND (1,p)",
            "F_V_ROUND_TRIP: p I_2",
            "F_V_CORRECTED_GAIN: ZERO",
            "DE_RHAM_EXTENSION_PERIOD: log(2)",
            "GAMMA_GRADE_TO_TOP_DOUBLE_ARROWS: NOT SUPPLIED",
            "TWO_NODE_COMMONROY: NOT SUPPLIED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T2-B5-MINIMAL-RANK2-CHAIN-EXTENSION-AUDIT.md",
        (
            "B5_POST_DEFECT_CHANGING_MODE_STEPS: ZERO",
            "B5_RANK2_DEFECT_IMAGE_NONVANISHING: PROVED",
            "B5_ACTUAL_BOTTOM_RESTRICTION_CONTENT: 72",
            "B5_LITERAL_BETA_PLUS_ANY_ROW_PRIMITIVE_RETURN: IMPOSSIBLE",
            "B5_SHARP_LITERAL_BOTTOM_RETURN_SMITH: (1,72)",
            "B5_SATURATED_BOTTOM_RETURN_SMITH: (1,1)",
            "B5_BOTTOM_SATURATION_INDEX: 72",
            "B5_LOCAL_WEIGHTED_CHAIN_GRAM: POSITIVE_DEFINITE",
            "T4_TWO_NODE_RETURN_SMITH: (1,3)",
            "T2_T4_RETURN_RELATIVE_DETERMINANT_FACTOR: 24",
            "Q1_GAMMA_TO_T2_TOP_LABEL_MAP: NOT_CONSTRUCTED",
            "ACTUAL_T4_GRADES_TO_T2_TOP_LABEL_MAP: NOT_CONSTRUCTED",
            "MINIMAL_COMPLETE_EXTENSION: ONE_TOP_LINE_PLUS_BOTTOM_INDEX_72_AND_ONE_ROW",
            "GATE_I: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-GAMMA-CYLINDER-KUMMER36-NOGO.md",
        (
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
        ),
    )
    require(
        "T4-DIAGONAL-KUMMER-ENVELOPE-LOG-REALIZATION-AUDIT.md",
        (
            "DIAGONAL_ENVELOPE_RETAINS_NODE_VALUES: YES",
            "DIAGONAL_ENVELOPE_RETAINS_COMMON_SOURCE: NO",
            "P2_LOG_BOUNDARY_RANK: ENVELOPE 1, ORIGINAL 1",
            "P3_LOG_BOUNDARY_RANK: ENVELOPE 2, ORIGINAL 1",
            "P3_ENVELOPE_BOUNDARY_SMITH: (1,1), NO FACTOR 3",
            "ENVELOPE_FROBENIUS_SMITH: (1,1,p,p)",
            "ENVELOPE_VERSCHIEBUNG_SMITH: (1,1,p,p)",
            "RANK2_MIXED_SUBQUOTIENT_SMITH: (1,p)",
            "RANK2_MIXED_SUBQUOTIENT_PERIOD_RANK: ONE",
            "BOTH_NODE_PERIODS_IN_RANK2_MIXED_SUBQUOTIENT: IMPOSSIBLE",
            "ORIGINAL_TO_ENVELOPE_QUOTIENT: EXTRA PURE WEIGHT-ZERO LINE",
            "ISOGENOUS: NO",
            "CORRECTED_F_V_GAIN: ZERO",
            "CANONICAL_COMMONROY_METRIC: NOT SUPPLIED",
            "GAMMA_GRADE_BRIDGE: NOT SUPPLIED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-GAMMA-COMMON-SOURCE-KUMMER36-ENVELOPE.md",
        (
            "COMMON_SOURCE_KUMMER_OBJECT: [Z -> G_m^2], 1 |-> (3,6)",
            "MINIMUM_NONCONTRACTIBLE_DEGREE_ZERO_CELLS: 1",
            "ENVELOPE_H0_RANK: 3",
            "ENVELOPE_WEIGHT_RANKS_GR0_GRMINUS2: (1,2)",
            "INTEGRAL_FILTERED_CHAIN_QUASI_ISOMORPHISM: CONSTRUCTED",
            "COMMON_SOURCE_PERIOD_COLUMN: (log(3),log(6),1)",
            "GAMMA_TORIC_RANK2_SUBLATTICE: PRIMITIVE_AND_PRESERVED",
            "GAMMA_TO_PRODUCTION_GRADES: NOT_CONSTRUCTED",
            "SAME_OBJECT_T2_RANK2_WEIGHTED_CONSUMER: NOT_CONSTRUCTED",
            "ARITHMETIC_THETA_RANK2_PROVIDER: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-COMMON-SOURCE-KUMMER-ARITHMETIC-THETA-AUDIT.md",
        (
            "COMMON_SOURCE_AND_TWO_LOG_PERIODS: RETAINED IN FULL RANK3 OBJECT",
            "RANK3_FROBENIUS_SMITH: (1,p,p)",
            "RANK3_VERSCHIEBUNG_SMITH: (1,1,p)",
            "RANK3_ROUND_TRIP: pI_3",
            "P2_P3_MONODROMY_SMITH: (1), PRIMITIVE RANK ONE",
            "MIXED_RANK2_FROBENIUS_SMITH: (1,p)",
            "MIXED_RANK2_PERIOD_DIMENSION: ONE",
            "TORIC_RANK2_FROBENIUS_SMITH: (p,p)",
            "LAMBDA2_FROBENIUS_SMITH: (p,p,p^2)",
            "LAMBDA2_CORRECTED_GAIN: ZERO",
            "LAMBDA3_FROBENIUS_SMITH: (p^2)",
            "LAMBDA3_CORRECTED_GAIN: ZERO",
            "T4_NODE_RESULTANT_SMITH: (1,3)",
            "T2_BOTTOM_RETURN_SMITH: (1,72)",
            "T4_TO_T2_RELATIVE_INDEX: 24",
            "SIMULTANEOUS_INTRINSIC_OWNER_OF_LOGS_SOURCE_3_AND_72: NONE",
            "NET_ARITHMETIC_THETA_MULTIPLICITY_GAIN: ZERO",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "RH-ITERATED-THETA-SMITH-RETURN-TRANSFER-AUDIT.md",
        (
            "RH_STAGEWISE_VALUATION_AMPLIFICATION: FORMALIZED",
            "RH_STAGE_SURVIVAL_ON_GOOD_SUBSPACE: FORMALIZED",
            "RH_DENOMINATOR_AND_COLENGTH_LOSSES: EXPLICITLY_BUDGETED",
            "RH_CHAIN_GRAM_FACTORISATION: FORMALIZED",
            "RH_SEESAW_RETURN_IDENTITY: FORMALIZED_UP_TO_NONZERO_SCALAR",
            "SEESAW_ALONE_IMPLIES_NONVANISHING: FALSE",
            "LITERAL_SMITH_NORMAL_FORM_THEOREM_PER_THETA_LEVEL: NOT_LOCATED",
            "SCHANUEL_POST_SATURATION_NET_GAIN: NOT_SUPPLIED",
            "SCHANUEL_INTEGRAL_PREFIX_RETURN: NOT_SUPPLIED",
            "TRANSFER_STATUS: METHODOLOGY_ONLY",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "RH-THETA-TOWER-VS-FIXED-CARRIER-CORRECTION.md",
        (
            "FIXED_CARRIER_POST_SMITH_TEST: VALID_FOR_CYCLIC_MODEL_ONLY",
            "RH_MULTIPLICITY_OBJECT: GROWING_INTEGRAL_THETA_TOWER",
            "RH_RETURN_BY_INVERSE: FALSE",
            "RH_TERMINAL_CONSUMER: HIGH_RANK_PERIOD_LATTICE",
            "RH_GLOBAL_COMPARISON: NEARLY_TIGHT_FRAME_PLUS_SLOPE_SQUEEZE",
            "Q1_NONUNIT_ENDOMORPHISM_NECESSARY_FOR_RH_STYLE_TRANSFER: FALSE",
            "SCHANUEL_GROWING_ALGEBRAIC_CARRIER: CONSTRUCTED",
            "RH_CRITICAL_COST_REDUCTION: QUADRATIC_TO_LINEAR_IN_TOWER_LENGTH",
            "GAMMA_CARRIER_TRANSITION_HEIGHT: LINEAR_IN_N",
            "GAMMA_STAGEWISE_POSITIVE_ARITHMETIC_GAIN: OPEN",
            "SCHANUEL_GROWING_THETA_TOWER: NOT_CONSTRUCTED",
            "COMMONROY_HIGH_RANK_PERIOD_LATTICE: NOT_CONSTRUCTED",
            "COMMONROY_NEARLY_TIGHT_FRAME: NOT_CONSTRUCTED",
            "GATE_I: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-Q1-PRODUCTION-GAMMA-KUMMER-COMPARISON.md",
        (
            "Q1_GRADE_TO_GAMMA_TORIC_CHAIN_MAP: CONSTRUCTED",
            "Q1_COMPARISON_IS_NOT_A_DIFFERENTIAL: TRUE",
            "Q1_STRICT_WEIGHT_FILTERED: TRUE",
            "Q1_STRICT_NODE_GRADE_FILTERED: TRUE",
            "Q1_HOMOLOGY_MAP_SMITH: (1,1)",
            "Q1_HOMOLOGY_COKERNEL: Z_COMMON_SOURCE",
            "NODE_DICTIONARY: E0->t3,E1->t6",
            "FULL_PERIOD_COMPARISON_SQUARE: COMMUTES",
            "ADJACENT_WINDOW_NATURALITY: IMPOSSIBLE_NONZERO",
            "ALL_Q_FIXED_PREFIX_WIDTH: UNBOUNDED",
            "FULL_PRODUCTION_COMPLEX_COMPARISON: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-TWO-NODE-B5-T2-ACTUAL-INTEGRAL-COMPARISON-AUDIT.md",
        (
            "ACTUAL_LITERAL_COMMUTING_DIAGRAM_AFTER_GL2_SHEAR: CONSTRUCTED",
            "IDENTITY_LABEL_COMPARISON_INTEGRAL: FALSE",
            "SIGNED_PERMUTATION_LABEL_COMPARISON_INTEGRAL: FALSE",
            "MINIMAL_RELATIVE_COMPARISON_SMITH: (1,24)",
            "RELATIVE_2_PRIMARY_INDEX: 8",
            "RELATIVE_3_PRIMARY_INDEX: 3",
            "LITERAL_INDEX_FACTORIZATION: 72=3*24",
            "SATURATED_BOTTOM_PRIMITIVE_COMPARISON: CONSTRUCTED",
            "SATURATED_TOP_COMPARISON_SMITH: (1,3)",
            "SATURATED_BOTTOM_COMPARISON_SMITH: (1,1)",
            "SATURATION_PRESERVES_LITERAL_BETA5_OWNERSHIP: FALSE",
            "LABEL_PRESERVING_E_T_T2_CHAIN_MAP: NOT_CONSTRUCTED",
            "FIRST_REMAINING_OBSTRUCTION: LABEL_OWNERSHIP",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-COMMON-SOURCE-KUMMER-FIRST-THETA-STAGE-AUDIT.md",
        (
            "LITERAL_OMOTIVE_CARTIER_PAIRING: PERFECT WITH THE DUAL",
            "LITERAL_OMOTIVE_SELF_POLARIZATION: IMPOSSIBLE BY RANK",
            "POSITIVE_DEFINITE_AMBIENT_DUAL_PAIR: CONSTRUCTIBLE",
            "POSITIVE_DEFINITE_FINITE_LABEL_PRESERVATION: FALSE",
            "SPLIT_HYPERBOLIC_DUAL_PAIR: CONSTRUCTIBLE AFTER ENLARGEMENT",
            "SPLIT_TORUS_LABEL_ELEMENT: D(3,6) IN SO(2,2)(Q)",
            "GLOBAL_THETA_SENSITIVITY_TO_D(3,6): ZERO BY RATIONAL INVARIANCE",
            "INTEGRAL_LATTICE_PRESERVED_AT_P2_P3: FALSE",
            "P2_FORWARD_RETURN_LENGTHS: 1 AND 1",
            "P3_FORWARD_RETURN_LENGTHS: 2 AND 2",
            "ARCHIMEDEAN_JACOBI_LOG_LABELS: RETAINED ANALYTICALLY",
            "FINITE_JACOBI_KUMMER_LABELS: NOT RETAINED",
            "RALLIS_NONVANISHING_FOR_KUMMER_SEED: NOT TYPED",
            "FIRST_STAGE_NET_DIVISIBILITY: ZERO",
            "GROWING_THETA_TOWER_SEED: NOT CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-GAMMA-RENORMALIZED-DIRECT-SYSTEM-AUDIT.md",
        (
            "RENORMALIZED_TRANSFER_T0: i_(q+1) pi_q",
            "RENORMALIZED_TRANSFER_T1: 0",
            "INTEGRAL_CHAIN_MAP: TRUE",
            "TRANSFER_COEFFICIENT_HEIGHT: 0",
            "TRANSFER_LABEL_WIDTH: 1",
            "H0_TRANSFER: I_2",
            "COMMON_SOURCE_H0_TRANSFER: I_3",
            "EXACT_COMPOSABILITY: TRUE",
            "GROWING_DIRECT_SYSTEM_OF_COMPLEXES: CONSTRUCTED",
            "PERSISTENT_DIRECT_LIMIT_RANK: 3",
            "PRODUCTION_BULK_SURVIVES_TRANSFER: FALSE",
            "KUMMER_PERIOD_NODE_COMPATIBILITY: TRUE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-KUMMER-CHARACTERISTIC-JACOBI-THETA-AUDIT.md",
        (
            "CHARACTERISTIC_BREAKS_RATIONAL_INVARIANCE_UNDER_FULL_TRANSPORT: FALSE",
            "FIXED_LATTICE_NONTRIVIAL_COSET_COMPONENTS: POSSIBLE",
            "FIXED_LATTICE_COSET_IS_EXTRA_LEVEL_DATA: TRUE",
            "KUMMER_N_DIVISION_IMAGE: (Z/n)^2",
            "KUMMER_N_DIVISION_IMAGE_ORDER: n^2",
            "KUMMER_TORSOR_CANONICAL_QUADRATIC_FORM: NONE",
            "HYPERBOLIC_QUADRATIC_COMPLETION: H(G_n), EXTRA DUAL DATA",
            "U(n)^2_DISCRIMINANT_GROUP_ORDER: n^4",
            "KUMMER_FOURIER_ORTHOGONALITY_FACTOR: n^2",
            "EXACT_FOURIER_RETURN_DENOMINATOR: n^2",
            "PROJECTOR_CORRECTED_GAIN: ZERO",
            "COMMON_SOURCE_IN_FINITE_WEIL_MODULE: METADATA ONLY",
            "LOG3_LOG6_PATHS_IN_FINITE_WEIL_MODULE: ABSENT",
            "UNIFORM_KUMMER_CHARACTERISTIC_NONVANISHING: NOT PROVED",
            "NET_LOCAL_DIVISIBILITY: ZERO",
            "FIRST_GROWING_THETA_STAGE: NOT CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-B5-SHEARED-EXTENSION-DIRECTION-ABSORPTION-AUDIT.md",
        (
            "SHEARED_FULL_DEFECT_PREIMAGE: CONSTRUCTED",
            "SHEARED_TARGET_PAIR_SMITH: (1,1)",
            "SHEARED_STANDARD_SOURCE_DENOMINATOR: 197192",
            "INCREMENTAL_DENOMINATOR_OVER_SIGMA: 4",
            "SHEARED_ACTUAL_WEIGHTED_GRAM: POSITIVE_DEFINITE",
            "SHEARED_LITERAL_BETA5_RETURN: PRESERVED",
            "SHEARED_LITERAL_RETURN_SMITH: (1,72)",
            "SHEARED_T4_RELATIVE_COMPARISON_SMITH: (1,24)",
            "E0_TO_TAU5_PRIM_E1_TO_SIGMA_TILDE_DICTIONARY: CONSTRUCTED",
            "FIXED_PACKET_LABEL_PRESERVING_CHAIN_DIAGRAM: CONSTRUCTED",
            "OLD_CAP_CONTAINS_SIGMA_TILDE_INTEGRALLY: FALSE",
            "GLOBAL_STABILIZED_T4_T2_CHAIN: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-TO-POSTFRAME-GAMMA2-SEVEN-LAYER-ASSEMBLY-AUDIT.md",
        (
            "unsaturated emitted-frame primitive/evaluation map     STRICT NO-GO",
            "saturated growing direct-sum Gamma^2 chain map         CONSTRUCTED",
            "primitive constant after saturation                    CONSTRUCTED",
            "integral declared evaluation after saturation          CONSTRUCTED",
            "positive saturated direct-sum transverse Gram          CONSTRUCTED",
            "fixed controlled-isogeny exponent d_sat                COMPUTED",
            "single-fibre rank-28 seven-layer assembly               NOT OBTAINED",
            "28-direction same-object rotation/return provider       OPEN",
            "Gate I / Schanuel                                       OPEN",
            "Masullo 940-page material                     EXCLUDED_FALSE_PROOF",
        ),
    )
    require(
        "T2-T4-WEIGHTED-SKI-PULLBACK-CROSS-TERM-AUDIT.md",
        (
            "ALL-q FINITE RAW T2 PULLBACK                         EXACT",
            "RAW PULLBACK CONSTANT/BULK CROSS SUPPORT             23 NONZERO",
            "B-COMPATIBLE WEIGHTED ORTHOGONAL SKI                 IMPOSSIBLE",
            "SEVEN-LAYER 45-GRAM DIRECT FULL-SOURCE PULLBACK      RANK NO-GO",
            "WEIGHTED SAME-OBJECT ASSEMBLY MAP                    MISSING",
            "MASULLO_940_PAGE_ROUTE                               EXCLUDED_FALSE_PROOF",
        ),
    )
    require(
        "FIXED-ROY-SATURATED-ADJACENT-FIRST-PACKET.md",
        (
            "FIXED PRINCIPAL-RELATION 3x8/2x8 ENDPOINT          EMITTED",
            "PRIMITIVE CONSTANT AND RANK JUMP 2 -> 3            PROVED",
            "INTEGRAL SKI / UNIMODULAR COMPLEMENT               PROVED",
            "ADJACENT EXTERIOR MAP J(w)=e_* wedge w             PROVED",
            "PRODUCTION FIXED-p_N ENDPOINT FAMILY               OPEN",
            "FINITE-CUTOFF FREA                                 OPEN",
        ),
    )
    require(
        "FIXED-ROY-ADJACENT-PRIMITIVE-METRIC-DEFECT-AUDIT.md",
        (
            "FIRST PACKET FINITE CONTENT QUOTIENT                 1 EXACTLY",
            "FIRST PACKET RAW PRIMITIVE EUCLIDEAN QUOTIENT        sqrt(74)",
            "FIRST PACKET SAME-OBJECT SKI EXTERIOR QUOTIENT       1 EXACTLY",
            "RAW PRIMITIVE COMPOUND NORM IS GL_Z-INVARIANT        FALSE",
            "BASIS/COST-FREE POSITIVE METRIC DEFECT               STRICT NO-GO",
            "PRODUCTION FIXED-METRIC POSITIVE DEFECT               OPEN",
        ),
    )
    require(
        "A2-Z1-SUPPORT-RECURRENCE-AND-WINDOW-EXPANSION.md",
        (
            "fixed-(a,k) masked anti-Monge exchange             PROVED ALL ORDER;",
            "support recurrence G_n -> G_(n+4)                  PROVED ALL ORDER;",
            "twenty-state closure through excess three           REFUTED;",
            "necessary inclusion of an m=5 state at excess 3    PROVED;",
            "expanded exact parity transfer                      OPEN;",
        ),
    )
    require(
        "A2-Z1-EXPANDED-BOUNDARY-CLOSURE-E3.md",
        (
            "m=3,4,5 state enumeration through excess 3          EXACT FOR r=7..14;",
            "first full residue cycle r=7,8,9,10 -> r+4     EXACT FINITE CLOSURE;",
            "preperiod transition r=6 -> 10                  NOT CLOSED;",
            "need for an m=6 window in audited cycle              NOT FOUND;",
            "all-order ExpandedBoundaryClosure(3)            OPEN;",
        ),
    )
    require(
        "A2-Z1-ALL-ORDER-DUAL-BAND-AUDIT.md",
        (
            "dual low-excess deletion lemma                         PROVED ALL SIZES;",
            "held-out typed cycle r=15..18 -> lists at r=7..10     EXACT;",
            "uniform all-r dual potentials                           OPEN;",
            "finite-width coefficient transfer identity              OPEN;",
            "all-order ExpandedBoundaryClosure(3)                     OPEN;",
        ),
    )
    require(
        "T2-ACTUAL-CENTRAL-FIXED-MINOR-SIGN-COUNTERAUDIT.md",
        (
            "the all-B negative fixed-minor claim is false;",
            "the positive-normalization/interval package is false;",
            "Pi_B>0 for all B is false;",
            "rank(K_B U_B)=2 for every B>=5;",
            "Current status: `FIXED-SIGN CERTIFICATE: REFUTED; CENTRAL NONVANISHING: OPEN`.",
        ),
    )
    require(
        "SCHANUEL-OM4-JACOBI-AUTOMORPHIC-STAGE-AUDIT.md",
        ("TMA-3 fails", "Positive finite-divisor jet gain:** `OPEN`"),
    )
    require(
        "RH-BOOK-PART-VIII-HYPSALT-COMMON-WITNESS-AUDIT.md",
        (
            "one bundle, not 46 witnesses",
            "CommonRoyHypsAltLite",
            "COMMONROY TYPED SINGLE-OBJECT RECORD                    OPEN",
            "COMMONROY ACTUAL QUOTIENT COVOLUME/HEIGHT SUPPLIER      OPEN",
            "GATE I / SCHANUEL                                       OPEN",
        ),
    )
    require(
        "KUMMER-1MOTIVE-SCHANUEL-THETA-PROVIDER-AUDIT.md",
        (
            "KUMMER LABEL-SENSITIVE SAME-OBJECT ROW              PROVABLE",
            "Lemma K5: polarization rank obstruction",
            "KummerBiextensionLabelPacket",
            "LabelledKummerCommonRoyBridge",
            "Items 3--6 are open",
        ),
    )
    require(
        "KUMMER-COMMONROY-Q2-RANK-COMPATIBILITY-AUDIT.md",
        (
            "COMMONROY MOD-2 ACTIVE RANK                         10 EXACT",
            "KUMMER IDENTIFICATION CRITERION                     ker kappa_2 = ker R_2",
            "UNIVERSAL IDENTIFICATION FOR ARBITRARY LABELS       FALSE",
            "ARBITRARY-RANK BASED FACTORIZATION                   OPEN",
            "ADAPTIVE COMMONROY WINDOW                            OPEN",
        ),
    )
    require(
        "A2-Z1-INTERNAL-PARITY-COEFFICIENT-TRANSFER.md",
        (
            "M_2 x_2 = q x_2  (mod q^4)",
            "At `r=26` every one of the 119 normalized core determinants vanishes",
            "degree<=3 nonvanishing transfer                   REFUTED AT r=26",
            "required next change                             PRECISION >=4",
            "Schanuel                                         NOT CLAIMED",
        ),
    )
    require(
        "COMMONROY-HYPSALT-LITE-FINITE-SUBRECORD-ASSEMBLY.md",
        (
            "FINITE SINGLE-OBJECT RECORD                           ASSEMBLED",
            "FINITE MAP/LATTICE/METRIC IDENTITIES                  CLOSED EXACTLY",
            "FINITE TEST KERNEL                                    rank 2 EXACT",
            "FINITE COMMON-WITNESS CORE                            CLOSED",
            "COMMONROYHYPSALTLITE / GATE I / SCHANUEL              OPEN",
        ),
    )
    require(
        "RH-BOOK-PART-VII-COMMON-ASSEMBLY-TRANSFER-AUDIT.md",
        (
            "CommonRoyResidualWindow",
            "CommonRoyFiniteLabelSeries",
            "PART VII -> HYPSALT MINIMAL DEPENDENCY BRIDGE           CLOSED",
            "COMMONROY FINITE-LABEL-SERIES ANALYTIC REALIZATION      OPEN",
            "GATE I / SCHANUEL                                       OPEN",
        ),
    )
    require(
        "KUMMER-COMMONROY-ADAPTIVE-RANK-FACTORIZATION.md",
        (
            "ARBITRARY-RANK COEFFICIENT BASIS SPLIT             ALWAYS, SMITH COST 1",
            "RANK-ONLY UNIVERSAL ADAPTIVE WINDOW                NO-GO",
            "rank(kappa restricted to K_0^perp)=r_K",
            "same existing CommonRoy object after replacement | only proved for permutations; otherwise open",
            "THETA GAIN / SCHANUEL                              NOT CLAIMED",
        ),
    )
    require(
        "COMMONROY-Q2-INTEGRAL-COMMUTING-LOWERING-NOGO.md",
        (
            "EXISTS D in Mat_34(Z) WITH D G=G T AND D P=P D       FALSE",
            "GLUING INDEX                                          2288515494",
            "INTEGRAL COMPLEMENT REPAIR FOR CURRENT P              IMPOSSIBLE",
            "ALTERNATIVE METRIC/NONORTHOGONAL COMPARISON           NOT RULED OUT",
            "GATE I / SCHANUEL                                     OPEN",
        ),
    )
    require(
        "FINITELY-GENERATED-FIELD-KUMMER-HEIGHT-SCHANUEL-AUDIT.md",
        (
            "good specialization preserves all relations in chosen `U` | closed",
            "`(K,P)` controls selected logarithm branch | impossible without extra data",
            "positive-definite L2 Gram on selected logarithms | open",
            "Schanuel conclusion | open",
        ),
    )
    require(
        "A2-Z1-PRECISION4-GAMMA4-TRANSFER-AUDIT.md",
        (
            "119-state precision-four closure                       FALSE",
            "rho=2 fourth-order first term at r=26             NONZERO",
            "surviving fourth-order target states                      TWO",
            "all-order 133-state coefficient closure        PROVED SUBSEQUENTLY",
            "Schanuel                                          NOT CLAIMED",
        ),
    )
    require(
        "A2-Z1-PRECISION4-ALLORDER-CLOSURE-AUDIT.md",
        (
            "minimal coefficient-closed family                    133 STATES",
            "all-order post-anchor precision-four closure              PROVED",
            "finite preperiod r=7..13 closure                          PROVED",
            "assignment-support closure                                  FALSE",
            "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
            "Schanuel                                             NOT CLAIMED",
        ),
    )
    require(
        "A2-Z1-PRECISION4-SUCCESSOR-AUDIT.md",
        (
            "ExpandedBoundaryClosure(4), transition clause            PROVED",
            "BinaryDoubleHasseStrictness                               OPEN",
            "TwoPrimaryPrimitiveContent                                OPEN",
            "PBH from the 133-state operator                           TYPE ERROR",
            "Schanuel                                             NOT CLAIMED",
        ),
    )
    require(
        "A2-Z1-PRECISION5-ANCHOR-RETURN-AUDIT.md",
        (
            "133-dimensional normalized anchor vectors                 CONSTRUCTED",
            "84-state precision-five output                              REFUTED",
            "exact return identity ell_rho T_rho^j x_r                 PROVED",
            "rho=2 first returned output H_22 mod q^5                      ZERO",
            "fixed precision all-order nonvanishing                    REFUTED",
            "next required residue-two field                    PRECISION >=6",
            "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
            "Schanuel                                             NOT CLAIMED",
        ),
    )
    require(
        "COMMONROY-Q2-DESCENDED-LOWERING-MULTILEVEL-NOGO.md",
        (
            "Smith nonzero factors                              (2,4)",
            "one-step v_2 content on saturated image             3",
            "S^2                                                  0",
            "rank(T), rank(T^2), T^3                         4,1,0",
            "CURRENT S SUPPLIES MULTILEVEL L4                     FALSE",
            "CURRENT FINITE RECORD SUPPLIES UNBOUNDED L4           FALSE",
            "GATE I / SCHANUEL                                    OPEN",
        ),
    )
    require(
        "BRANCH-AWARE-MIXED-HODGE-SCHANUEL-BRIDGE-AUDIT.md",
        (
            "EXCLUDED_FALSE_PROOF",
            "T_Z(M) = Lie(G) x_G X",
            "this audit retracts the old full-Roy-lattice frame inequality",
            "Global earliest missing field",
            "complete principal-Borel target is ruled out",
            "controlled actual-image multilevel lowering/source enlargement",
            "lowering-stable integral split-kernel interface (SKI)",
            "subcritical primitive return",
            "BranchFramedReturnedCertificate lemma (open)",
            "Schanuel's conjecture is not proved",
        ),
    )
    require(
        "COMMONROY-Q2-OVERLATTICE-NONORTHOGONAL-REPAIR-AUDIT.md",
        (
            "D-ONLY MINIMAL OVERLATTICE QUOTIENT                  (Z/q)^2",
            "P,D MINIMAL OVERLATTICE QUOTIENT                     Z/q + Z/q + Z/(6q)",
            "FIXED-H POSITIVE NONORTHOGONAL REPAIR                 IMPOSSIBLE",
            "METRIC-CHANGED INTEGRAL REPAIR INDEX/DENOMINATOR      1 / 1",
            "CURRENT FINITE COMMON-WITNESS METRIC FIELD            NOT PRESERVED",
            "GATE I / THETA GAIN / SCHANUEL                        OPEN",
        ),
    )
    require(
        "BRANCH-FRAMED-GRAM-CONSUMER-SUFFICIENCY-AUDIT.md",
        (
            "POSITIVE/COERCIVE GRAM IMPLIES EVALUATION SEPARATION       FALSE",
            "FULL ROY LATTICE SCALAR FRAME                              IMPOSSIBLE",
            "CORRECT ACTUAL INPUT                                      C_N^cert (rank one)",
            "BranchFramedCommonRoySeparation",
            "NORMALIZED PERIOD/EVALUATION ANGLE LOWER BOUND             OPEN",
            "GATE I / SCHANUEL                                          OPEN",
        ),
    )
    require(
        "T4-GAMMA-HOMOTOPY-CORRECTED-PRODUCTION-TRANSFER-AUDIT.md",
        (
            "SIMPLE_SUM_CHAIN_MAP: TRUE",
            "CORRECTED_TRANSFER_EXACT_GRADE_NATURALITY: TRUE",
            "CORRECTED_DEGREE_ZERO_SMITH: ALL_UNITS",
            "CORRECTED_DEGREE_ONE_SMITH: ALL_UNITS",
            "GROWING_PRIMITIVE_DIRECT_SYSTEM: CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-GROWING-RNODE-COMMON-SOURCE-KUMMER-TERMINAL-AUDIT.md",
        (
            "COMMON_SOURCE_COUNT: ONE FOR ALL r",
            "SELF_POLARIZATION_FOR_r_GREATER_1: IMPOSSIBLE",
            "LAMBDA_r_CORRECTED_GAIN: ZERO",
            "INTEGER_VANDERMONDE_MINIMUM: PRODUCT_OF_FACTORIALS",
            "GROWING_r_NET_THETA_GAIN: ZERO",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T2-B6-B8-CENTRAL-DEFECT-STABILIZATION-SAMPLES.md",
        (
            "B6_COMPLETE_CENTRAL_DEFECT: PASS",
            "B7_COMPLETE_CENTRAL_DEFECT: PASS",
            "B8_COMPLETE_CENTRAL_DEFECT: PASS",
            "FIXED_PAIR_0_1_UNIFORM_PRIMITIVITY: FALSE",
            "SAMPLE_UNIFORM_RATIONAL_OR_POLYNOMIAL_PATTERN: NOT_ESTABLISHED",
            "ALL_B_STABILIZATION: NOT_PROVED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-KUMMER-DUAL-BIEXTENSION-END-TERMINAL-AUDIT.md",
        (
            "DUAL_SUM_WEIGHT_RANKS: (r+1,r+1)",
            "ADDED_DUAL_SOURCE_RANK: r",
            "ORIGINAL_AND_DUAL_SUMMANDS: TOTALLY_ISOTROPIC",
            "POSITIVE_LABEL_SENSITIVE_GRAM_FROM_DUALITY: FALSE",
            "CANONICAL_POINCARE_EVALUATION_LOG_SENSITIVE: FALSE",
            "INTEGRAL_END_RESCALING_EQUALS_TENSOR_LEDGER: TRUE",
            "UNFRAMED_CANONICAL_NET_GAIN: ZERO",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-GAMMA-ADJACENT-QUOTIENT-ARITHMETIC-AUDIT.md",
        (
            "ADJACENT_QUOTIENT_CHAIN_RANKS: (6,6)",
            "ADJACENT_QUOTIENT_DIFFERENTIAL_DETERMINANT: 1",
            "ADJACENT_QUOTIENT_SMITH: (1,1,1,1,1,1)",
            "ADJACENT_LAYER_CHAIN_SPLITTING: INTEGRAL",
            "HASSE_JET_PROLONGATION_SMITH: ALL_UNITS",
            "LOCAL_BOCKSTEIN_AT_EVERY_PRIME: ZERO",
            "MINIMUM_POSITIVE_ARITHMETIC_LAYER_CANDIDATE: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-MINIMAL-ARITHMETIC-ENLARGEMENT-AUDIT.md",
        (
            "NONRESONANT_CONE_FREE_HOMOLOGY: ZERO",
            "NONRESONANT_TORSION_TO_COMMONROY_FREE_RETURN: ZERO",
            "NONRESONANT_POST_SATURATION_NET_VALUATION: ZERO",
            "RESONANT_PHI_EQUALS_POWERA_FORMAL_FREE_CANDIDATE: EXISTS",
            "MINIMUM_TWO_LABEL_RESONANT_RANK: 2",
            "WITT_FV_POST_SATURATION_NET: ZERO",
            "SAME_OBJECT_GEOMETRIC_FROBENIUS_SUPPLIER: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-BRANCH-FRAMED-POSITIVE-TERMINAL-AUDIT.md",
        (
            "FIXED_INTEGRAL_GRAM: IDENTITY",
            "FIXED_INTEGRAL_GRAM_LOG_SENSITIVE: FALSE",
            "BRANCH_GRAM_LOG_SENSITIVE: TRUE",
            "BRANCH_RIESZ_MAP_PRESERVES_INTEGRAL_LATTICE: GENERICALLY_FALSE",
            "INTEGER_NODE_CONDITION_LOWER_GROWTH: OMEGA(r^2 log^4 r)",
            "WHITENING_INTEGRAL: FALSE_IN_GENERAL",
            "F_V_RETURN_CHANGED_BY_METRIC: FALSE",
            "UNIFORM_NEAR_TIGHT_FRAME_ON_NATURAL_LABELLED_LATTICE: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T2-28-COORDINATE-PAIR-ALLB-SELECTOR-NOGO.md",
        (
            "B10_KERNEL_DIMENSION: 8",
            "B10_COORDINATE_PAIR_PRIMITIVE_COUNT: 0",
            "CURRENT_28_PAIR_ALLB_SELECTOR: REFUTED",
            "B10_FULL_KERNEL_PRIMITIVE_DIRECTION: CONSTRUCTED",
            "B10_GENERAL_DIRECTION_SMITH: (1,1)",
            "B10_GENERAL_DIRECTION_SOURCE_DENOMINATOR: 1",
            "PERMANENT_EVEN_NO_GO: FALSE",
            "QUASIPOLYNOMIAL_SMITH_PATTERN: NOT_PROVED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-KUMMER36-FROBENIUS-CONE-AUDIT.md",
        (
            "CONE_F_MINUS_P_FREE_H1_RANK: 2",
            "CONE_F_MINUS_P_P_PRIMARY_TORSION: ZERO",
            "COMMON_SOURCE_RESONANT_CLASS: ABSENT",
            "FULL_RANK3_PRIMITIVE_RETURN: IMPOSSIBLE",
            "PERIOD_OBSTRUCTION_BRANCH_INVARIANT: TRUE",
            "ONE_MOTIVE_SOURCE_ID_TORUS_P_ENDOMORPHISM: FALSE",
            "FV_POST_SATURATION_NET: ZERO",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WALSH-FRAME-AVERAGING-TERMINAL-AUDIT.md",
        (
            "OUTPUT_SIGNATURE_AVERAGING_IMPROVES_GRAM: FALSE",
            "P_L_AVERAGED_GRAM: diag(1,(t^2+R^2/r)I_r)",
            "LINEAR_LOG_LABELS_AFTER_UNBIASED_AVERAGE: LOST",
            "FULL_COORDINATE_AVERAGE: EXACT_TIGHT",
            "BIASED_LINEAR_LABEL_STRENGTH: 1/(M+1)",
            "SAME_LABELLED_OBJECT_AUTOMORPHISM_FAMILY: FALSE_GENERICALLY",
            "RADIAL_ANALYTIC_PRECONDITIONER: EXISTS",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-KUMMER36-PHIN-TATE-TWIST-AUDIT.md",
        (
            "WEIGHT_PRESERVING_EQUAL_TORIC_FORM: lambda*diag(1,p,p)",
            "NONZERO_MONODROMY_WITH_SCALAR_FROBENIUS: IMPOSSIBLE",
            "TOTAL_COMPLEX_FREE_RANKS: (1,1,0)",
            "NORMALIZATION_COMPARISON_INDEX: p^3",
            "FULL_RANK3_COMMONROY_RETURN: IMPOSSIBLE",
            "F_V_TATE_TWIST_POST_RETURN_NET: ZERO",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-RANDOM-NONUNIFORM-FRAME-LOWER-BOUND-AUDIT.md",
        (
            "GENERAL_LINEAR_RECOVERY_LOWER_BOUND: Omega(sqrt(r))",
            "GENERAL_OMEGA_r_LINEAR_RECOVERY_CLAIM: FALSE",
            "FULL_RANK_COVARIANCE_SUPPORT_LOWER_BOUND: r",
            "HADAMARD_SHARP_RECOVERY: sqrt(r)",
            "HADAMARD_SHARP_FAMILY_SIZE: r",
            "STRICT_GENERIC_SAME_OWNER_RANDOM_FAMILY: TRIVIAL",
            "RANDOM_NEAR_TIGHT_ARITHMETIC_TERMINAL: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T2-CONTROLLED-INTEGER-SHEAR-SELECTOR-AUDIT.md",
        (
            "CONTROLLED_SHEAR_ALPHABET_SIZE: 364",
            "B14_CONTROLLED_SHEAR_PRIMITIVE_COUNT: 0",
            "CONTROLLED_SHEAR_ALLB_SELECTOR: REFUTED",
            "B12_UNIQUE_CONTROLLED_SHEAR_SMITH: (1,1)",
            "B14_DENSE_HEIGHT1_SMITH: (1,1)",
            "B14_DENSE_HEIGHT1_SOURCE_DENOMINATOR: 1",
            "B14_FULL_KERNEL_OBSTRUCTION: FALSE",
            "HERMITE_BEZOUT_ALLB_TERMINATION: NOT_PROVED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-ORBIT-STACK-CHARACTER-DESCENT-AUDIT.md",
        (
            "MINIMAL_WALSH_ORBIT_STACK_RANK: r(r+1)",
            "WALSH_CHARACTER_PROJECTOR_DENOMINATOR: r",
            "WALSH_FOURIER_COKERNEL_EXPONENT: r",
            "HADAMARD_LINEAR_RECOVERY_NORM: sqrt(r)",
            "HADAMARD_RECOVERY_PRESERVED_INTEGRALLY_WITHOUT_INDEX: FALSE",
            "GENUINE_GALOIS_DESCENT_DATUM_PRESENT: FALSE_GENERICALLY",
            "F_V_RETURN_CHANGED_BY_FOURIER: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-DEPTH2-UNIPOTENT-KUMMER-HEISENBERG-AUDIT.md",
        (
            "DEPTH2_LINEAR_MODEL_NILPOTENCE: N^3=0_AND_N^2_NONZERO",
            "TORIC_RESONANCE_FREE_RANKS: (1,1,0)",
            "DEPTH2_RESONANCE_FREE_RANKS: (0,1,1)",
            "MIXED_DEPTH2_RESONANT_FREE_CLASS: ABSENT",
            "LINEAR_CHAIN_IS_STRICT_HEISENBERG_SUPPLIER: FALSE",
            "F_V_DEPTH2_POST_RETURN_NET: ZERO",
            "GENUINE_NONCOMMUTATIVE_GEOMETRIC_SUPPLIER: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T2-HERMITE-BEZOUT-UNIFORM-SELECTOR-CONDITIONAL.md",
        (
            "SATURATED_LINEAR_DETERMINANTAL_IDEAL: Z",
            "CONDITIONAL_DECOMPOSABLE_SELECTOR_SMITH: (1,1)",
            "CONDITIONAL_SELECTOR_HEIGHT: B^O(1)",
            "CONDITIONAL_SOURCE_DENOMINATOR: B^O(1)",
            "EXACT_FULL_KERNEL_OBSTRUCTION_WHEN_P_SURVIVES: FALSE",
            "EARLIEST_MISSING_LEMMA: ALL_B_CENTRAL_TRANSVERSALITY",
            "HERMITE_BEZOUT_UNIFORM_TERMINATION: CONDITIONAL_PROVED",
            "UNCONDITIONAL_ALLB_SELECTOR: NOT_PROVED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-GALOIS-PERIOD-LOG-DESCENT-AUDIT.md",
        (
            "GENUINE_ALGEBRAIC_DESCENT_REQUIRES_1_OVER_d: FALSE",
            "TRACE_DUAL_LATTICE: INVERSE_DIFFERENT",
            "RAMIFIED_LOCAL_RECOVERY_COST: DIFFERENT_EXPONENT",
            "LOG_BRANCH_TRANSPORT_COCYCLE: INTEGER_2PII_COCYCLE",
            "CYCLIC_CUBIC_GROUP_ORDER_DENOMINATOR: AVOIDED",
            "GROWING_DEGREE_FULL_DISCRIMINANT_LOG_COST: OMEGA(d)",
            "F_V_RETURN_CHANGED: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-TWO-MONODROMY-HEISENBERG-POSITIVE-CANDIDATE-AUDIT.md",
        (
            "TWO_MONODROMY_RELATION: [N3,N6]=C",
            "ORDINARY_TWO_KOSZUL_COMPLEX: CURVED_NOT_A_COMPLEX",
            "HEISENBERG_CE_COHOMOLOGY: (Z,Z^3,Z^4+Z/2,Z^2)",
            "P4_MIXED_CLASS: kappa=qXY+vXZ",
            "P4_MIXED_CLASS_PRIMITIVE: TRUE",
            "P4_MIXED_CLASS_BOUNDARY: FALSE",
            "P4_MAPPING_FIBER_FREE_RANKS: (0,0,3,3,0)",
            "DIVIDED_POWER_INDEX_TWO: ISOLATED",
            "F_V_TWO_MONODROMY_POST_RETURN_NET: ZERO",
            "GEOMETRIC_PATH_TORSOR_SUPPLIER: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-HEISENBERG-GALOIS-TERMINAL-AUDIT.md",
        (
            "HEISENBERG_FLAT_BASE_CHANGE_PRIMITIVE: TRUE",
            "CENTRAL_MULTIPLICATION_KERNEL_RANK: d^2-d",
            "CENTRAL_TERMINAL_LABEL_PRESERVING: FALSE",
            "EQUIVARIANT_SPLIT_COEFFICIENTS: TRACE_GRAM_INVERSE",
            "SPECIFIED_COMPONENT_RETURN_LATTICE: INVERSE_DIFFERENT",
            "ORDERED_ANTISYMMETRIC_INDEX: 2",
            "F_V_HEISENBERG_TERMINAL_NET: ZERO",
            "POSITIVE_CLOSED_TERMINAL: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-P1-ONE-THIRD-HEISENBERG-GEOMETRIZATION-AUDIT.md",
        (
            "P1_PATH_OBJECT: P1_MINUS_0_1_INFINITY",
            "P1_PATH_ENDPOINT: 1/3",
            "LOG36_ALPHABET_CHANGE_DETERMINANT: 1",
            "LOG36_FIRST_PERIODS: (log3,log6)",
            "S_UNIT_COBRACKET_DETERMINANT: 1",
            "BETTI_DERHAM_HEISENBERG_SUPPLIER: CONSTRUCTED",
            "WEIGHT2_PRIMITIVE_EXT_RANK: 0",
            "WEIGHT2_LOG_BRACKET_KILLED_BY_EXT_ZERO: FALSE",
            "GOOD_PRIME_GRADED_FROBENIUS: (1,p,p,p^2)",
            "EXACT_INTEGRAL_CRYSTALLINE_SMITH_RETURN: PROVED_FOR_P_GE_5",
            "BAD_PRIME_2_3_LOG_SEMISTABLE_LATTICE: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-HEISENBERG-TRIANGULAR-FROBENIUS-SMITH-LEMMA.md",
        (
            "HEISENBERG_FROBENIUS_NORMAL_FORM: LEFT_TRANSLATION*GRADED_DILATION*RIGHT_TRANSLATION",
            "INTEGRAL_TRIANGULAR_FROBENIUS_SNF: (1,p,p,p^2)",
            "CENTRAL_LINEAR_MIXING_DIVISIBILITY: p",
            "EXPLICIT_DILOG_VALUE_REQUIRED_FOR_SNF: FALSE",
            "CORRECTION_PATH_INTEGRALITY_REQUIRED: TRUE",
            "RATIONAL_CRYSTALLINE_PATH_SUFFICIENT: FALSE",
            "ORDERED_BCH_GLOBAL_INDEX: 2",
            "F_V_NET_GAIN_CHANGED: FALSE",
            "ACTUAL_Z_ONE_THIRD_CORRECTION_INTEGRALITY: PROVED_FOR_P_GE_5",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-P1-JOINT-LABEL-KAPPA-TERMINAL-AUDIT.md",
        (
            "JOINT_TERMINAL_CHANNELS: (x,y,kappa)",
            "JOINT_TERMINAL_SMITH: (1,1,1)",
            "JOINT_TERMINAL_SINGULAR_VALUES: (1,1,sqrt(2))",
            "JOINT_TERMINAL_SATURATED: TRUE",
            "ORDERED_Q_POST_RETURN_BOUND: 1",
            "ORDERED_Q_STRICT_GAIN: FALSE",
            "FULL_BCH_INDEX: 2",
            "THREE_GALOIS_CHANNEL_DIFFERENT_INDEX: |D_K|^3",
            "STRICT_POST_RETURN_INEQUALITY: NOT_OBTAINED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T2-CENTRAL-TRANSVERSALITY-2ADIC-FRONTIER.md",
        (
            "FINITE_ODD_NUMERATOR_WINDOW: B=5..80",
            "B500_FIXED_MINOR_NUMERATOR: ODD",
            "ORDER10_DEGREE8_ORE_SEARCH: NO_CANDIDATE",
            "TWO_ADIC_ALLB_UNIT: NOT_PROVED",
            "ALLB_CENTRAL_TRANSVERSALITY: OPEN",
            "EXACT_COUNTEREXAMPLE: NOT_FOUND",
            "UNCONDITIONAL_HERMITE_BEZOUT_SELECTOR: NOT_PROVED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-P1-GOOD-PRIME-INTEGRAL-SMITH-CLOSURE.md",
        (
            "INTEGRAL_PATH_THEOREM: CHATZISTAMATIOU_THEOREM_4_3",
            "COLEMAN_PATH_IDENTIFICATION: CHATZISTAMATIOU_PROPOSITION_4_5",
            "DIVISOR_FINITE_ETALE_FOR_P_GE_5: TRUE",
            "ENDPOINT_ONE_THIRD_GOOD_FOR_P_GE_5: TRUE",
            "ORDERED_DEPTH2_CORRECTION_PATH: INTEGRAL_FOR_P_GE_5",
            "ACTUAL_GOOD_PRIME_FROBENIUS_SNF: (1,p,p,p^2)",
            "EXPLICIT_PADIC_DILOG_EVALUATION_NEEDED: FALSE",
            "GOOD_PRIME_SUPPLIER_GATE: CLOSED",
            "BAD_PRIME_2_3_GLOBAL_LATTICE: OPEN",
            "STRICT_POST_RETURN_GAIN: NOT_OBTAINED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-P5-DEPTH2-CRYSTALLINE-FROBENIUS-PATH-AUDIT.md",
        (
            "P5_ENDPOINT_COLEMAN_MODULUS: 5^10",
            "P5_F5_VALUATION: 1",
            "P5_H5_VALUATION: 2",
            "P5_ORDERED_BCH_LOCALLY_ISOMORPHIC: TRUE",
            "P5_EXPLICIT_FROBENIUS_SNF: (1,5,5,25)",
            "INTEGRAL_PATH_THEOREM_DEPTH_RESTRICTION: NONE",
            "ALL_GOOD_PRIME_FROBENIUS_SNF: (1,p,p,p^2)",
            "BAD_PRIME_2_3_LATTICE: OPEN",
            "POST_RETURN_POSITIVE_GAIN: NOT_OBTAINED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-P1-SAME-OWNER-STRICT-TERMINAL-NOGO.md",
        (
            "P4_CE_FREE_BASIS: (pure_x,kappa,pure_y)",
            "SECOND_INDEPENDENT_MIXED_DIRECTION_MOD_PURE: FALSE",
            "BEST_CASE_CE_SUPPORT_NORMALIZED_BETA: 1",
            "DEPTH3_COUNT_CONTRACTION_SMITH: (1,3)",
            "DEPTH3_STACKED_NORMALIZED_BETA_SQUARED: 13/37",
            "ONE_FROBENIUS_DIFFERENCE_LABEL_RANK: 1",
            "M_SAME_OWNER_COPIES_NORMALIZED_BETA: 1",
            "SAME_OWNER_LINEAR_STACKING_BETA_GT_ONE: IMPOSSIBLE",
            "WITH_BCH_OR_NONTRIVIAL_DIFFERENT: STRICT_LOSS",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "SCHANUEL-NONLINEAR-TERMINAL-DESIGN-GATE.md",
        (
            "LOCAL_HEISENBERG_SUPPLIER_GOOD_PRIMES: CLOSED",
            "SAME_OWNER_LINEAR_TERMINAL_BETA_GT_ONE: IMPOSSIBLE",
            "NEXT_TERMINAL_CLASS: NONLINEAR_OR_NEW_OWNER",
            "MOTIVIC_COBRACKET_IMPLIES_PERIOD_INDEPENDENCE: FALSE_WITHOUT_NEW_THEOREM",
            "NONLINEAR_CERTIFICATE_STRICT_GAIN: NOT_CONSTRUCTED",
            "SCHANUEL_PROOF_PHASE_READY: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T2-FRACTION-FREE-MULTILEVEL-2ADIC-STATE.md",
        (
            "AMBIENT_FRACTION_FREE_RECURSION: PROVED",
            "SIX_MINOR_B_PLUS_2_CLOSURE: REFUTED",
            "SIX_MINOR_B_PLUS_4_CLOSURE: REFUTED",
            "B5_MINIMAL_CONSECUTIVE_PACKET_COUNT: 5",
            "FIXED_LEVEL_ZERO_CERTIFICATE: REFUTED",
            "FINITE_DEPTH_WINDOW_B5_TO_B80: MAXIMUM 6",
            "RESIDUE_FIVE_UNIT_ALLB: NOT_PROVED",
            "TWO_ADIC_CENTRAL_UNIT_ALLB: NOT_PROVED",
            "ALLB_CENTRAL_TRANSVERSALITY: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WEIGHT2-REGULATOR-NOGO-WEIGHT3-PIVOT.md",
        (
            "SYMBOL_ONE_THIRD_BLOCH_BOUNDARY_DETERMINANT: 1",
            "SYMBOL_ONE_THIRD_IS_GLOBAL_K3_CLASS: FALSE",
            "K3_Q_INDECOMPOSABLE_RATIONAL_RANK: 0",
            "WEIGHT2_PRIMITIVE_EXT_OVER_Z_ONE_SIXTH: 0",
            "BLOCH_WIGNER_ONE_THIRD: 0",
            "WEIGHT2_BOREL_REGULATOR_STRICT_TERMINAL: IMPOSSIBLE_IN_THIS_OWNER",
            "FIRST_POSITIVE_BOREL_RANK_WEIGHT_OVER_Q: 3",
            "K5_Q_RATIONAL_RANK: 1",
            "WEIGHT3_NONLINEAR_TERMINAL: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WEIGHT3-COFREE-DOUBLE-TRILOG-PACKET.md",
        (
            "DOUBLE_TRILOG_ITERATED_COBRACKET_DETERMINANT: -1",
            "DOUBLE_TRILOG_LABEL_SMITH: (1,1)",
            "DOUBLE_TRILOG_SAME_OWNER_BETA_SQUARED: (3-sqrt(5))/2",
            "DEGREE3_FREE_LIE_TWO_LABEL_DIMENSION: 2",
            "K5_Q_PRIMITIVE_DIMENSION: 1",
            "KRS_MOTIVIC_REALISATION_ISOMORPHISM_USED: TRUE",
            "COMPLEX_PERIOD_MAP_INJECTIVITY_PROVED: FALSE",
            "DOUBLE_TRILOG_STANDARD_STRICT_TERMINAL: FAILED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-P1-DEPTH3-GOOD-PRIME-SMITH-PACKET.md",
        (
            "DEPTH3_ORDERED_WORD_PACKET_RANK: 15",
            "DEPTH3_WEIGHT_MULTIPLICITIES: (1,2,4,8)",
            "DEPTH3_GOOD_PRIME_FROBENIUS_SNF: (1,p[2],p^2[4],p^3[8])",
            "DOUBLE_TRILOG_GOOD_PRIME_INTEGRAL_CARRIER: CLOSED",
            "DEPTH3_POST_RETURN_STRICT_GAIN: NOT_OBTAINED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WEIGHT3-ONE-THIRD-COPRODUCT-OWNER-AUDIT.md",
        (
            "SINGLE_LI3_COBRACKET_NEW_LEG_RANK: 1",
            "S3_ORBIT_COBRACKET_LABEL_RANK: 2",
            "S3_ORBIT_SAME_OWNER_BETA_SQUARED: 3/7",
            "DIRECT_SYMBOL_CUBIC_HESSIAN: INDEFINITE",
            "K5_PRIMITIVE_COBRACKET_TO_LOG_LABELS: 0",
            "SAME_OWNER_STRICT_TERMINAL_NOGO_BROKEN: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-K5-GLOBAL-REGULATOR-OWNER-AUDIT.md",
        (
            "K5_IS_NEW_GRADED_EXT_OWNER: TRUE",
            "K5_IS_TWO_LOG_CONTROL_OWNER: FALSE_IN_STANDARD_PRIMITIVE_REALIZATION",
            "ONE_THIRD_TRILOG_IS_CLOSED_K5_CLASS: FALSE",
            "DIRECT_SUM_TWO_LOG_GAIN: 1",
            "SCALAR_TENSOR_SUPPORT_NORMALIZED_GAIN: 1",
            "REAL_PADIC_STRICT_SURPLUS: NOT_CONSTRUCTED",
            "K5_STANDARD_REGULATOR_PASSES_NONLINEAR_GATE: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T2-TWOLIFT64-WEIGHTED-Z2-FRONTIER.md",
        (
            "CONSTRAINT64_SATURATED_MOD2_BASIS: PROVED",
            "TWOLIFT64_TO_GRAPH_MOD32_REDUCTION: PROVED",
            "LOCAL_RAW_TRANSFER_CARRY_UNBOUNDED: PROVED",
            "GRAPHCARRY64: NOT_PROVED",
            "TWOLIFT64: NOT_PROVED",
            "SUBSEQUENCE_CENTRAL_TRANSVERSALITY: NOT_PROVED",
            "ALLB_CENTRAL_TRANSVERSALITY: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WEIGHT3-REAL-REGULATOR-POLARIZATION-AUDIT.md",
        (
            "ACTUAL_Z_DERIVATIVE_DIMENSION: 1",
            "FORMAL_CUBIC_HESSIAN_ONE_THIRD: INDEFINITE",
            "FORMAL_CUBIC_HESSIAN_TWO_THIRDS: INDEFINITE",
            "ANY_NONZERO_REAL_LINEAR_COMBINATION: INDEFINITE",
            "GRASSMANNIAN_SPECIAL_STRATUM_NEW_PRIMITIVE: FALSE",
            "DEPTH1_HODGE_CORRELATOR_NEW_FUNCTION: FALSE",
            "INDEPENDENT_POSITIVE_NORMALIZATION: NOT_CONSTRUCTED",
            "RANK_TWO_ARITHMETIC_POLARIZATION_SUPPLIER_LEMMA: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WEIGHT3-HEIGHT-PAIRING-AUDIT.md",
        (
            "FORMAL_SIGN_REVERSED_TWO_LABEL_HESSIAN: POSITIVE_DEFINITE",
            "GENUINE_POINTWISE_GEOMETRIC_TANGENT_RANK: 1",
            "FORMAL_STACK_SUPPORT_NORMALIZED_BETA: 0.0458967148105781",
            "TAME_SYMBOL_AT_2: 1",
            "TAME_SYMBOL_AT_3: 1",
            "ARAKELOV_ALL_PLACE_LOCAL_DECOMPOSITION: NOT_CONSTRUCTED_IN_CITED_SOURCE",
            "CLASSICAL_BIEXTENSION_WEIGHT3_TATE_TYPED: FALSE",
            "WEIGHT3_POSITIVE_HEIGHT_STRICT_TERMINAL: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WEIGHT3-SELFDUAL-HIGHER-BIEXTENSION-PARITY-AUDIT.md",
        (
            "SELFDUAL_SINGLE_MIDDLE_WEIGHT: -3",
            "NONZERO_PURE_HODGE_TATE_ODD_WEIGHT: IMPOSSIBLE",
            "SELFDUAL_HODGE_TATE_GENERALIZED_BIEXTENSION: IMPOSSIBLE_NONTRIVIALLY",
            "MINIMAL_SELFDUAL_HODGE_TATE_WEIGHT_SET: (0,-2,-4,-6)",
            "MINIMAL_TWO_LABEL_PALINDROMIC_RANKS: (1,2,2,1)",
            "HIGHER_CYCLE_N1_PAIRING_TYPE: ALTERNATING",
            "ALTERNATING_PAIRING_POSITIVE_DEFINITE: FALSE",
            "FOUR_STEP_HIGHER_HEIGHT_POSITIVITY_THEOREM: NOT_SUPPLIED",
            "RANK_TWO_ARITHMETIC_POLARIZATION_SUPPLIER_LEMMA: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WEIGHT3-HIGHER-CYCLE-BIEXTENSION-TYPED-AUDIT.md",
        (
            "DIRECT_Q3_VALUED_SELF_PAIRING_LABEL_RANK: 0",
            "DIRECT_Q3_VALUED_SELF_PAIRING_LAMBDA_MIN: 0",
            "CLASSICAL_WEIGHT_MINUS_ONE_TATE_MIDDLE: DOES_NOT_EXIST",
            "HIGHER_CHOW_ZERO_REGULATOR_LABEL_RANK_OVER_Q: 0",
            "HIGHER_CHOW_ZERO_REGULATOR_K5_RANK_OVER_Q: 0",
            "GOOD_PRIME_PATH_RETURN: KNOWN_BUT_NOT_HEIGHT_COMPATIBLE",
            "BAD_PRIME_HEIGHT_RETURN: NOT_CONSTRUCTED",
            "RANK_TWO_ARITHMETIC_POLARIZATION: NOT_SUPPLIED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WEIGHT3-ARTIN-GORENSTEIN-LEFSCHETZ-AUDIT.md",
        (
            "APOLAR_HILBERT_VECTOR: (1,2,2,1)",
            "APOLAR_A1_A2_PAIRING_RANK: 2",
            "LOG_POINT_LEFSCHETZ_MATRIX: diag(log(2),log(3))",
            "LOG_POINT_LEFSCHETZ_POSITIVE_DEFINITE: TRUE",
            "LOG_POINT_SAME_OWNER_BETA: log(2)/log(3)",
            "LOG_POINT_SAME_OWNER_BETA_LT_ONE: TRUE",
            "FIXED_TIGHT_LEFSCHETZ_BETA: 1",
            "INDEPENDENT_ARITHMETIC_OWNER: NOT_CONSTRUCTED",
            "STRICT_TERMINAL_SURPLUS: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WEIGHT3-TORIC-KUMMER-P1XP2-AUDIT.md",
        (
            "TORIC_COHOMOLOGY_HILBERT_VECTOR: (1,2,2,1)",
            "KUMMER_LABEL_ATTACHMENT_RANK: 2",
            "DEGREE_TWO_ATTACHED_RANK: 2",
            "RAW_LEFSCHETZ_FORM_SIGNATURE: (1,1)",
            "PRIMITIVE_AMPLE_LEFSCHETZ_SMITH: (1,B^2)",
            "HODGE_METRIC: diag(B^2/(2A),A)",
            "HODGE_METRIC_POSITIVE_DEFINITE: TRUE",
            "HODGE_VOLUME_TO_RETURN_RATIO: 1/(sqrt(2)*B)",
            "HODGE_VOLUME_TO_RETURN_RATIO_LT_ONE: TRUE",
            "UNIMODULAR_RETURN_MIN_EIGENVALUE_LE_HALF: TRUE",
            "TORIC_KUMMER_STRICT_TERMINAL: FALSE_IN_NATURAL_LEFSCHETZ_LEDGER",
            "ADELIC_RATIONAL_TRANSLATION_GLOBAL_ROOF: ZERO_BY_PRODUCT_FORMULA",
            "ADELIC_RATIONAL_TRANSLATION_LABEL_HESSIAN: ZERO",
            "CHOSEN_NONCONSTANT_TORIC_METRICS_CAN_GIVE_SPD: TRUE",
            "CHOSEN_METRIC_SPD_CANONICAL_FROM_KUMMER_LABELS: FALSE",
            "FINITE_PLACE_COSTS_EXPLICIT: (log(2),log(3))",
            "DELIGNE_PAIRING_REMOVES_PRINCIPAL_NULL_SPACE: FALSE",
            "POSITIVE_FUBINI_STUDY_HEIGHT_LABEL_DEPENDENT: FALSE_FOR_FULL_TORIC_X",
            "ARITHMETIC_HODGE_INDEX_BYPASSES_SMITH_IN_SAME_TYPED_LEDGER: FALSE",
            "CANONICAL_TORIC_ADELIC_STRICT_TERMINAL: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WEIGHT3-THIRD-SUNIT-Q2-DUAL-OWNER-AUDIT.md",
        (
            "FREE_LIE_RANKS_DEGREES_1_2_3: (3,3,8)",
            "AUXILIARY_Q2_SUBLATTICE_SMITH: (1,1)",
            "AUXILIARY_DEGREE3_BRACKET_SMITH: (1,1,1,1)",
            "CE_WEIGHT2_CUP_CLASSES: EXACT",
            "BAR_TOR_DEGREE_GE_2: ZERO",
            "K3_Z_INVERT_30_RATIONAL_RANK: 0",
            "AUXILIARY_QUOTIENT_Q2_RANK: 0",
            "SAME_OWNER_BETA_STRICTLY_GREATER_THAN_ONE: FALSE",
            "THIRD_SUNIT_FORMAL_RANK_REPAIR: PASS",
            "THIRD_SUNIT_ARITHMETIC_POLARIZATION_SUPPLIER: FAIL",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-GENERIC-GRASSMANNIAN-TRILOG-OWNER-NOGO.md",
        (
            "GENERIC_SIX_POINT_CONFIGURATIONS: TRUE",
            "GENERIC_PACKET_FORMAL_LABEL_RANK: 2",
            "GENERIC_PACKET_SATURATED_SMITH: (1,8)",
            "ITERATED_BOUNDARY_ADDED_PRIMES_CANCEL: TRUE",
            "GENERIC_PACKET_OWNER: OLD_DECOMPOSABLE_D3",
            "INDEPENDENT_WEIGHT3_OWNER: FALSE",
            "ANY_NONZERO_PACKET_HESSIAN_COMBINATION: INDEFINITE",
            "GRAM_LAMBDA_MIN: 18-2*sqrt(65)",
            "GRAM_SUPPORT_COST_SQUARED: 18+2*sqrt(65)",
            "LAMBDA_MIN_GREATER_THAN_C3_SQUARED: FALSE",
            "GENERIC_GRASSMANNIAN_STRICT_TERMINAL: FAILED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T2-GRAPHCARRY64-CARRY-LOSS-AUDIT.md",
        (
            "GRAPH_MOD32_32STEP_CLOSED: REFUTED",
            "GRAPHCARRY_TARGET_MOD32_32STEP_CLOSED: REFUTED",
            "STRICT_GR4_SMITH_CONTRACTION_ON_LEGAL_BLOCK: REFUTED",
            "CARRY_QUOTIENT64: NOT_PROVED",
            "GRAPHCARRY64: NOT_PROVED",
            "TWOLIFT64: NOT_PROVED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-RANK2-POLARIZATION-DISCRIMINANT-GATE.md",
        (
            "RANK_TWO_PULLBACK_DETERMINANT: I^2*D",
            "RANK_TWO_LAMBDA_MIN_UPPER_BOUND: I*sqrt(D)",
            "UNIMODULAR_OWNER_LAMBDA_MIN_UPPER_BOUND: I",
            "UNIMODULAR_OWNER_INDEX_CHARGED_STRICT_SURPLUS: IMPOSSIBLE",
            "UNIMODULAR_OWNER_AND_COMPARISON_LAMBDA_MIN_LE_ONE: TRUE",
            "NONUNIMODULAR_ESCAPE_REQUIRES_DISCRIMINANT_REBATE: TRUE",
            "DISCRIMINANT_REBATE_CONSTRUCTED: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WEIGHT3-LORENTZIAN-MATROID-POLARIZATION-AUDIT.md",
        (
            "MINIMAL_LORENTZIAN_CUBIC: X*Y*(X+Y)",
            "APOLAR_HILBERT_VECTOR: (1,2,2,1)",
            "RAW_HESSIAN_SIGNATURE: (1,1)",
            "DEGREE_ONE_PRIMITIVE_RANK: 1",
            "PRIMITIVE_RANK_TWO_IN_MINIMAL_MODEL: FALSE",
            "LEFSCHETZ_RETURN_SMITH: (1,a^2+a*b+b^2)",
            "HODGE_METRIC_DETERMINANT: a^2+a*b+b^2",
            "SUPPORT_NORMALIZED_VOLUME_GAIN: 1/sqrt(a^2+a*b+b^2)",
            "POSITIVE_INTEGRAL_AMPLE_GAIN_LE_ONE_OVER_SQRT3: TRUE",
            "U34_GROUPING_COVOLUME: 2",
            "MATROID_CHOW_INDEPENDENT_ARITHMETIC_OWNER: NOT_CONSTRUCTED",
            "STRICT_TERMINAL_SURPLUS: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-LOG2-LOG3-PRODUCT-STATUS-AUDIT.md",
        (
            "LOG2_OVER_LOG3_IRRATIONAL: TRUE",
            "LOG2_OVER_LOG3_TRANSCENDENTAL: TRUE",
            "SIX_EXPONENTIALS_APPLIES_TO_ROWS_LOG2_LOG3: TRUE",
            "RATIONAL_PRODUCT_MAKES_EXP_PRODUCT_TRANSCENDENTAL: TRUE",
            "SIX_EXPONENTIALS_CONTRADICTION_FROM_RATIONAL_PRODUCT: FALSE",
            "LOG2_TIMES_LOG3_IRRATIONALITY_KNOWN: FALSE",
            "LOG2_TIMES_LOG3_IRRATIONALITY_AVAILABLE_AS_INPUT: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-SEMIABELIAN-ELLIPTIC-KUMMER-HEIGHT-BRIDGE-AUDIT.md",
        (
            "FUNCTORIAL_ALGEBRAIC_GM_TO_ELLIPTIC_BRIDGE: IMPOSSIBLE_NONTRIVIALLY",
            "GENUS0_GENERALIZED_JACOBIAN_LOG_OWNER: YES",
            "GENUS0_GENERALIZED_JACOBIAN_NERON_TATE_RANK: 0",
            "TATE_UNIFORMIZATION_LOG_BRIDGE: LOCAL_ANALYTIC_MOD_PERIOD",
            "SINGLE_TATE_PLACE_TROPICAL_GRAM_RANK: 1",
            "GLOBAL_CANONICAL_RANK2_SPD_KUMMER_OWNER: NOT_SUPPLIED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WEIGHT3-PADIC-SYNTOMIC-HEIGHT-AUDIT.md",
        (
            "NEKOVAR_PAIRING_TYPE: H1_F(V)_X_H1_F(V_DUAL(1))",
            "TATE_DUAL_OF_QP1: QP0",
            "TATE_DUAL_OF_QP2: QP_MINUS1",
            "WEIGHT3_MOTIVIC_DUAL_OF_Q1: Q2",
            "DIRECT_GRADEWISE_POITOU_TATE_MATCH: FALSE",
            "FULL_M_TWIST_REPAIR: V=M(-1)_IF_M_EQ_M_DUAL(3)",
            "FULL_GLOBAL_SELFDUAL_REPRESENTATION: NOT_CONSTRUCTED",
            "ALTERNATING_COEFFICIENT_POLARIZATION: NOT_CONSTRUCTED",
            "GOOD_PRIME_KUMMER_LOCALIZATION_RANK: 1",
            "KUMMER_ONLY_LOCAL_GRAM_DETERMINANT: 0",
            "GLOBAL_LINEAR_IDELIC_LOG_ON_RATIONAL_LABELS: ZERO_BY_RECIPROCITY",
            "QP_VALUED_HEIGHT_SUPPLIES_REAL_SPD_ORDER: FALSE",
            "SATURATED_LIE_LATTICE_AT_P_2_3: OPEN",
            "PADIC_RANK_TWO_POLARIZATION_SUPPLIER: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T2-CARRYQUOTIENT64-NONLINEAR-VALUATION-AUDIT.md",
        (
            "FINAL32_EXCEPTIONAL_QMINUS_COUNTER: PROVED",
            "FINAL32_EXCEPTIONAL_COUNTER_UNBOUNDED: PROVED",
            "FIRST_CARRY_SELECTED_RESPONSE_AFFINE: REFUTED",
            "LINEAR_FIRST_CARRY_QUOTIENT_WITH_LINEAR_READOUT: REFUTED",
            "NONLINEAR_CARRY64: NOT_PROVED",
            "CARRY_QUOTIENT64: NOT_PROVED",
            "GRAPHCARRY64: NOT_PROVED",
            "TWOLIFT64: NOT_PROVED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-WEIGHT3-MAHLER-RONKIN-OWNER-AUDIT.md",
        (
            "ARCHIMEDEAN_RANK_TWO_METRIC: YES",
            "FINITE_AT_SYMMETRIC_ZETA3_POINT: NO",
            "INDEPENDENT_RANK_TWO_MOTIVIC_OWNER: NOT_SUPPLIED",
            "INTEGRAL_FIXED_FIELD_JET: NOT_SUPPLIED",
            "THETA_ROY_ATTACHMENT: NOT_SUPPLIED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-CDT-LOG2-LOG3-ADAPTATION-AUDIT.md",
        (
            "DIRECT_APERY_PARAMETERS: (3,2)",
            "DIRECT_PERIOD_ENCODING: EXACT",
            "DIRECT_NEAR_DIAGONAL_CONDITION: FALSE",
            "DIRECT_DENOMINATOR_EXPONENT: 4",
            "CDT_17_FUNCTION_TAU: 1032659/242760",
            "R4_LOCAL_EXPONENTS: (0,0,1,2)",
            "R4_MONODROMY_TYPE: NONTRIVIAL_UNIPOTENT_LOGARITHMIC",
            "FINITE_EVEN_RAMIFICATION_KILLS_R4_MONODROMY: FALSE",
            "HIGH_ROOT_PRINCIPAL_NEAR_DIAGONAL_CONDITION: TRUE",
            "HIGH_ROOT_STANDARD_RATIONAL_TRACE_TEMPLATE: FAILED",
            "NEW_PLACE_ASYMMETRIC_OR_CHARGE_CANCELLING_LOCAL_SYSTEM: OPEN",
            "LOG2_LOG3_IRRATIONALITY_PROVED: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )

    require(
        "T4-GLOBAL-BRIDGE-ANNIHILATOR-CRITERION-AUDIT.md",
        (
            "BASIS_FREE_ANNIHILATOR_CRITERION: PROVED",
            "MAXIMAL_CYCLIC_STRUCTURE_IN_15_FAMILIES: VERIFIED",
            "HALFRANK_MAXIMAL_CYCLIC_IMAGE_LEMMA: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-FIRST-SIX-TOTAL-TARGET-TO-ROY-HALO-AUDIT.md",
        (
            "LITERAL LABELLED IDENTIFICATION                         FALSE",
            "MINIMAL CUBIC SAME-OBJECT WITNESS                       (X1-3)^3",
            "ACTUAL SAME-OBJECT DROC                                  OPEN",
            "SCHANUEL PROVED                                          FALSE",
        ),
    )
    require(
        "T4-R2-ANCHORED-JET-DETERMINANT-MODEL-METRIC-AUDIT.md",
        (
            "AVAILABLE_MARGIN_EXPONENT                             2/15",
            "ANCHORED_GREEN_DEFECT_LEMMA_PROVED                    CONDITIONAL_EXACT",
            "ACTUAL_ROY_DIVISOR_SEPARATION                          OPEN",
            "SCHANUEL_PROVED                                        FALSE",
        ),
    )
    require(
        "T4-HALFRANK-DELTA-CYCLIC-MODULE-MAXIMAL-IMAGE-AUDIT.md",
        (
            "RAW_N_IS_DELTA_STABLE: FALSE",
            "SMALLEST_SCANNED_STABILITY_FAILURE: (11,9,45,3)",
            "CYCLIC_OPERATOR_MODULE_AFTER_CLOSURE_IN_16_FAMILIES: VERIFIED",
            "DELTA_SATURATED_HALFRANK_MAXIMAL_CYCLIC_IMAGE_LEMMA: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-ACTUAL-R2-B3-DIRECT-TARGET-RELATIVE-DROC-AUDIT.md",
        (
            "DIRECT B3 TARGET MOD-3 CONDITION q=0..4               PASSES",
            "ORIGINAL SOURCE-SHEAR DETERMINANT                      -55",
            "MINIMAL COEFFICIENT REPAIR                             h-e_(0,2)",
            "FULL-RANK BIVARIATE R2 PROVIDER ON ACTUAL SOURCE       NOT_CONSTRUCTED",
            "SCHANUEL_PROVED                                        FALSE",
        ),
    )
    require(
        "T4-IWASAWA-GLOBAL-BRIDGE-CONTROL-AUDIT.md",
        (
            "MU_LAMBDA_FORCE_TERMINAL_ADDITIVE_CYCLICITY: FALSE",
            "RANK_ONE_FINITE_ERROR_CONTROL_LEMMA: PROVED",
            "T4_CONTROL_THEOREM: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-ACTUAL-SOURCE-BIVARIATE-IWASAWA-R2-PROVIDER-AUDIT.md",
        (
            "MINIMAL EMBEDDING DIMENSION FOR RANK6                  2",
            "ORDINARY B3 FACTORIAL OWNER                            4",
            "ACTUAL FULL-RANK BIVARIATE R2 PROVIDER                 NOT_CONSTRUCTED",
            "SCHANUEL_PROVED                                        FALSE",
        ),
    )
    require(
        "SCHANUEL-IWASAWA-TOWER-ACTUALROY-DIVISOR-SEPARATION-AUDIT.md",
        (
            "CLASSICAL_IWASAWA_ROUTE_STRUCTURAL_NOGO                 PROVED",
            "FRAMED_IWASAWA_GREEN_RECIPROCITY                       OPEN",
            "ACTUAL_ROY_JET_DIVISOR_SEPARATION                       OPEN",
            "SCHANUEL_PROVED                                        FALSE",
        ),
    )
    require(
        "SCHANUEL-MARKED-BIPLACE-IWASAWA-SMITH-FRAMEWORK-AUDIT.md",
        (
            "MARKED_FINITE_ERROR_CONTROL_LEMMA: PROVED",
            "BIVARIATE_AUGMENTATION_RANK6_MODEL: PROVED",
            "BIPLACE_EXPLICIT_RECIPROCITY: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "MBIST-MARKED-HIGHER-FITTING-SMITH-SPECIALIZATION-THEOREM.md",
        (
            "MARKED_HIGHER_FITTING_SMITH_THEOREM       PROVED",
            "TOR_CONTROL_FORMULA                       PROVED",
            "FITT0_ONLY_CRITERION                      FALSE",
            "UNIFORM_MBIST_M1_TO_M5                    OPEN",
            "SCHANUEL_PROVED                           FALSE",
        ),
    )
    require(
        "T4-FIXED-B-Q-TOWER-CONTROL-AUDIT.md",
        (
            "FIXED_T_NATURAL_MAP_GBAR_QPLUS1_TO_GBAR_Q: PROVED",
            "FIXED_T_SURJECTIVE_CONTROL: FALSE",
            "MOVING_HALFRANK_TRUNCATION_PRESERVES_P: FALSE",
            "IWASAWA_STYLE_Q_TOWER_AVAILABLE: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-FIXED-Q-NODE-TOWER-DELETION-CONTROL-AUDIT.md",
        (
            "RIGHT_DELETION_ON_REPAIRED_W_QUOTIENT: ZERO",
            "LEFT_TRANSLATED_DELETION_ON_REPAIRED_W_QUOTIENT: ZERO",
            "PASCAL_TAIL_GIVES_SURJECTIVE_TOWER_CONTROL: FALSE",
            "ARBITRARY_NONCANONICAL_TOWER_MAPS: NOT_RULED_OUT",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-PPOWER-RESIDUAL-IWASAWA-VARIABLE-AUDIT.md",
        (
            "PPOWER_REDUCTION_TOWER_IS_EVENTUALLY_CONSTANT: TRUE",
            "ONE_SIDED_RELATION_SCALING_IS_A_GENUINE_TOWER: TRUE",
            "ONE_SIDED_SCALING_PRESERVES_MAXIMAL_CYCLIC_MARKED_IMAGE: FALSE",
            "CANONICAL_RANK_ONE_TERMINAL_SUBLATTICE: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "MBIST-MARKED-PRO-SMITH-ENVELOPE.md",
        (
            "MARKED_PRO_CYCLIC_IMAGE_EXISTS                 PROVED",
            "STRICT_NONTRIVIAL_INVERSE_LIMIT                PROVED",
            "CANONICAL_RETRACTION_FROM_SMITH_DATA           FALSE",
            "DETERMINANT_ONLY_FUNCTORIAL_MARKING             IMPOSSIBLE",
            "SCHANUEL_PROVED                                 FALSE",
        ),
    )
    require(
        "T4-FIXED-Q-PREQUOTIENT-TRANSFER-OBSTRUCTION-AUDIT.md",
        (
            "ARBITRARY_INTEGRAL_PREQUOTIENT_CONGRUENCE: DERIVED",
            "NEXT_TO_CURRENT_MARKED_SURJECTION_IN_FIRST_FAMILY: IMPOSSIBLE",
            "NONINTEGRAL_DENOMINATOR_TRANSFER: NOT_CONSTRUCTED",
            "EDGE_TO_EDGE_ENLARGED_CORRESPONDENCE: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-FIXED-Q-ENLARGED-EDGE-CORRESPONDENCE-AUDIT.md",
        (
            "THREE_LEVEL_EDGE_EXACT_SEQUENCE: PROVED",
            "CURRENT_TERMINAL_CHARACTER_LIFTS_TO_TWO_EDGE_MEMORY: PROVED",
            "LITERAL_ADJACENT_EDGE_TRANSFER_PROPAGATES_TERMINAL_CLASS: FALSE",
            "FIXED_ANCHOR_LONG_MEMORY_TOWER: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-PDENOMINATOR-TRANSFER-HEIGHT-BUDGET-AUDIT.md",
        (
            "FIRST_OBSTRUCTION_FORCES_V2_DENOMINATOR: TRUE",
            "ONE_FIXED_P_DENOMINATOR_EATS_2_OVER_15_MARGIN: FALSE",
            "FINAL_CONSUMER_DENOMINATOR_CONTROLS_HEIGHT: TRUE",
            "RATIONAL_PREQUOTIENT_TERMINAL_TRANSFER: NOT_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "MBIST-ENDPOINT-EDGE-MAPPING-CONE-CONTROL.md",
        (
            "CONNECTING_CLASS_IDENTIFICATION                    PROVED",
            "NATURAL_ADJACENT_EDGE_TRANSITION                    ZERO",
            "MAPPING_CONE_ALONE_SUPPLIES_AN_M1                   FALSE",
            "NEW_EDGE_CORRESPONDENCE_EDGE_C1_TO_C5               OPEN",
            "SCHANUEL_PROVED                                     FALSE",
        ),
    )
    require(
        "T4-FIXED-ANCHOR-LONG-MEMORY-STABILIZATION-AUDIT.md",
        (
            "FIXED_Q_T_HASSE_NODE_LATTICE_EVENTUALLY_STABLE: PROVED",
            "FIRST_FAMILY_EXACT_STABLE_NODE: k=8",
            "FIXED_ANCHOR_MEMORY_HAS_UNBOUNDED_GROWTH: FALSE",
            "STRICT_TERMINAL_LIFT_FOR_ALL_k>=8_IN_FIRST_FAMILY: PROVED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "SCHANUEL-RATIONAL-EDGE-MEMORY-BIPLACE-TOWER-SYNTHESIS.md",
        (
            "RATIONAL_EDGE_MEMORY_BIPLACE_TOWER_SPECIFIED          TRUE",
            "FINITE_MARKED_SMITH_CRITERION                         PROVED",
            "RATIONAL_EDGE_CORRESPONDENCE_RE1_RE5                  OPEN",
            "FRAMED_GREEN_RECIPROCITY_RE8                          OPEN",
            "SCHANUEL_PROVED                                       FALSE",
        ),
    )
    require(
        "REMBT-PARAMETER-SCHEDULE-DENOMINATOR-BUDGET-AUDIT.md",
        (
            "REMBT_ACTIVE_SCHEDULE_HALFRANK: FEASIBLE",
            "FULL_MAHLER_DETERMINANT_EXPONENT: 27/10",
            "FACTORIAL_OR_LCM_EXCEEDS_52_OVER_15: FALSE",
            "SMALL_PRIME_SATURATION_OWNER_SUBCRITICAL: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "REMBT-VARYING-QT-DIVIDED-POWER-MAHLER-EDGE-AUDIT.md",
        (
            "DIVIDED_POWER_DIAGONAL_RAW_CHAIN_MAP             PROVED",
            "DERIVATIVE_DELTA_SATURATION_COMPATIBILITY        PROVED",
            "ACTIVE_HALFRANK_DIAGONAL_POSITIVE_PAIR_BOUNDED    NONE_FOUND",
            "REMBT_RE1                                         PARTIAL_CHAIN_MAP",
            "SCHANUEL_PROVED                                   FALSE",
        ),
    )
    require(
        "T4-VARYING-QT-RATIONAL-EDGE-CORRESPONDENCE-AUDIT.md",
        (
            "FINITE_RE1_CHAIN_CORRESPONDENCE: PROVED",
            "FINITE_RE2_STRICT_MARKED_CYCLES: PROVED",
            "FINITE_RE3_MARKED_TOR_CONTROL_AT_p2: PROVED",
            "FINITE_RE4_FULL_MARKED_FITTING_SHIFT_AT_p2: PROVED",
            "FINITE_RE5_PRIMITIVE_DENOMINATOR: 192",
            "UNIFORM_RE1_RE5_TOWER: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "REMBT-MARKED-RANK-ONE-CHAIN-LIFT-CRITERION.md",
        (
            "RANK_ONE_CHAIN_LIFT_FORMULA: PROVED",
            "RELATION_CONTENT_ABSORPTION_IFF: PROVED",
            "FINITE_PAIR_TARGET_DENOMINATOR: 2",
            "FINITE_PAIR_SOURCE_RELATION_CONTENT: 2",
            "UNIFORM_RELATION_CONTENT_TOWER: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "REMBT-DIAGONAL-POSITIVE-PAIR-TERMINAL-MAP-AUDIT.md",
        (
            "GAP_FOUR_POSITIVE_RESIDUALS_IMPLY_STRICT_TRANSPORT: FALSE",
            "GAP_FOUR_DERIVATIVE_MAP: ZERO",
            "ADJACENT_ACTIVE_PAIR: (14,7,46,2) to (15,7,47,2)",
            "ADJACENT_DERIVATIVE_MAP: ISOMORPHISM",
            "ADJACENT_TERMINAL_UNIT_MULTIPLIER_MOD_2: 1",
            "ADJACENT_TOR_AND_CYCLIC_FITTING_TRANSPORT: TRUE",
            "REMBT_RE2_UNIFORM_STRICT_MARK: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "BHARGAVA-CHABERT-FINITE-HASSE-ALPHA-ETA-AUDIT.md",
        (
            "REMOVED_ORDERING_TO_HASSE_INCLUSION:                 PROVED",
            "HASSE_TO_ORDINARY_DERIVATIVE_INCLUSION:              PROVED",
            "HASSE_ALPHA_DETERMINANTAL_DIVISOR_FORMULA:            PROVED",
            "HALFRANK_POSITIVE_DIAGONAL_PAIR_EXISTS:               PROVED",
            "PAIR_20_21_DERIVATIVE_TERMINAL_MAP:                   ZERO",
            "PAIR_20_21_RE2_STRICT_TRANSPORT:                      FALSE",
            "POSITIVE_DIAGONAL_PAIRS_OCCUR_INFINITELY_OFTEN:       OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "REMBT-CYCLIC-DERIVATIVE-STRICT-TOR-CRITERION.md",
        (
            "CYCLIC_DERIVATIVE_MARK_SCALAR_FORMULA: PROVED",
            "CYCLIC_DERIVATIVE_TOR_SCALAR_FORMULA: PROVED",
            "STRICT_MARK_AND_TOR_IFF_EQUAL_LENGTH_UNIT_SCALAR: PROVED",
            "ADJACENT_Z16_EDGE_SATISFIES_CRITERION: TRUE",
            "INFINITE_CONCATENATED_UNIT_DERIVATIVE_CHAIN: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "REMBT-CONFLUENT-SCALE-TRANSLATION-SPECTRAL-BRIDGE.md",
        (
            "SCALE_TRANSLATION_MINIMAL_POLYNOMIAL: PROVED",
            "CONFLUENT_W_DEGREE_PROJECTORS: PROVED",
            "PURE_Z_DERIVATIVE_BY_BLOCK_LOGARITHM: PROVED",
            "ONE_PROJECTOR_FULL_ROY_DENOMINATOR_EXPONENT: 12/5",
            "THETA_CONFLUENT_MULTIPLICITY_SUPPLIER: OPEN",
            "REMBT_RE6_ACTUAL_BIVARIATE_ATTACHMENT: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-ACTUAL-ROY-EDGE-SAME-OBJECT-ATTACHMENT-AUDIT.md",
        (
            "DERIVATIVE_EDGE_Z16_STRICT_TRANSPORT: PROVED_FINITE",
            "COMMONROY_ENDPOINT_CAN_OWN_Z16_MARK: FALSE",
            "CRC_WMTT_COKERNEL_CAN_OWN_Z16_MARK: FALSE",
            "COORDINATE_PRODUCTION_COKERNEL_CAN_OWN_Z16_MARK: FALSE",
            "HNF_TO_ACTUAL_ROY_LABELLED_ALPHA_MAP: NOT_EMITTED",
            "ACTUAL_TWO_VARIABLE_ROY_EVALUATION_COMMUTING_SQUARE: NOT_CONSTRUCTED",
            "FAILURE_REASON_IS_ONLY_DIMENSION_OR_SMITH_MISMATCH: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "SCHANUEL-MARKED-ORBIT-HOMOTOPY-PULLBACK.md",
        (
            "MARKED_ORBIT_HOMOTOPY_PULLBACK_DEFINED: TRUE",
            "COMMON_MARK_LIFT_IFF_ORBIT_IMAGES_AGREE: PROVED",
            "MOHP_DETERMINANT_LINE_FORMULA: PROVED",
            "Z16_Z4_OVER_Z2_COUPLED_PULLBACK_RETAINS_ORDER16: TRUE",
            "ACTUAL_HASSE_TO_ORBIT_MAP_f: OPEN",
            "ACTUAL_ROY_TO_ORBIT_MAP_g: OPEN",
            "NONZERO_COMMON_ANALYTIC_MARK: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "REMBT-CONFLUENT-SCALE-TRANSLATION-LITERATURE-CONSISTENCY-AUDIT.md",
        (
            "MINIMAL_POLYNOMIAL_AND_PRIMARY_DECOMPOSITION:         CLASSICAL_CORRECT",
            "ONE_PROJECTOR_POLYNOMIAL_DENOMINATOR_O_AB2:           PROVED_WITH_SCOPE",
            "ONE_PROJECTOR_FULL_ROY_EXPONENT:                      12/5",
            "RESTRICTED_BLOCK_SUFFICIENCY_FOR_FULL_ROY:            OPEN",
            "INTRINSIC_COEFFICIENT_MODULE_PROJECTOR_DENOMINATOR:   ONE",
            "RATIONAL_U_HEIGHT_REPAIR:                             PROVED",
            "ORDINARY_ORBIT_SAMPLE_COUNT:                          (A+1)(B+1)",
            "THETA_CONFLUENT_JET_SUPPLIER_IN_LITERATURE:           NOT_FOUND",
            "CS2_ANALYTIC_SUPPLIER:                                OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "REMBT-ADJACENT-DERIVATIVE-SUCCESS-CHAIN-AUDIT.md",
        (
            "DOUBLE_POSITIVE_RESIDUAL_EDGES: 5",
            "COMPLETE_STRICT_TOR_FITTING_SUCCESSES: 1",
            "UNIQUE_SUCCESS_IN_DECLARED_RANGE: (14,7,46,2)->(15,7,47,2)",
            "LENGTH_AT_LEAST_TWO_COMPLETE_SUCCESS_CHAIN: FALSE",
            "P_NOT_DIVIDE_T_PLUS_ONE_IS_SUFFICIENT: FALSE",
            "INFINITE_SUCCESS_FAMILY: NOT CLAIMED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-FIRST-FINITE-ACTUAL-MOHP-PROTOTYPE-AUDIT.md",
        (
            "FINITE_ACTUAL_MOHP_PROTOTYPE: NOT_CONSTRUCTED",
            "EARLIEST_OBSTRUCTION: POLYNOMIAL_U_COORDINATE_VS_FIXED_INTEGER_STEP",
            "FIXED_STEP_PRODUCTION_COKERNEL: ZERO_FOR_EVERY_INTEGER_STEP",
            "COMMON_MOD2_MARK_IMAGE: ZERO_OR_UNTYPED",
            "EMITTED_PSTAR_CONFLUENT_PACKET_RANK: 4",
            "REQUIRED_PSTAR_CONFLUENT_PACKET_RANK: 6",
            "HNF_TO_ACTUAL_ORBIT_LABELLED_MAP_f: NOT_EMITTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "REMBT-RELATIVE-UNIT-STEP-ORBIT-CALCULUS.md",
        (
            "FORMAL_SCALE_TRANSLATION_OVER_ZUV: PROVED",
            "ROY_NODE_SHIFT_EQUALS_FORMAL_ORBIT_STEP: PROVED",
            "ROY_LOWERING_COMMUTES_WITH_FORMAL_ORBIT_STEP: PROVED",
            "RELATIVE_HASSE_LOG_DIFFERENCE_IDENTITY: PROVED",
            "UNIT_U_SPECIALIZATION_RECOVERS_ORDINARY_HASSE_OBJECT: PROVED",
            "PREEVALUATION_ROY_SOURCE_DICTIONARY: EMITTED",
            "NAIVE_FORMAL_EVALUATION_COKERNEL_NONZERO: FALSE",
            "RELATIVE_ORBIT_EDGE_COMPLEX_WITH_NONZERO_MARK: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-RELATIVE-NODE-ADJUNCTION-ACTUAL-ORBIT-EDGE-AUDIT.md",
        (
            "RELATIVE_NODE_ADJUNCTION_ORBIT_EDGE: CONSTRUCTED",
            "UNIT_STEP_RELATIVE_HOMOLOGY: Z_OVER_2_PLUS_Z_OVER_108",
            "UNIT_STEP_TWO_PRIMARY_HOMOLOGY: Z_OVER_2_PLUS_Z_OVER_4",
            "NONZERO_MOD2_TERMINAL_MARK: TRUE",
            "FINITE_ALGEBRAIC_PRODUCTION_CHAIN_MAP_g: CONSTRUCTED",
            "INTRINSIC_ORDER2_HASSE_CHAIN_MAP_f_rel: CONSTRUCTED",
            "EXISTING_HNF_ORDER2_LABELLED_MAP_f: NOT_EMITTED",
            "K2_ROY_ANALYTIC_OWNER: MISSING",
            "ADMISSIBLE_ANALYTIC_MOHP: NOT_YET_CONSTRUCTED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "REMBT-CS2-ROY-WRONSKIAN-CONORMAL-SUPPLIER-AUDIT.md",
        (
            "RAW_ROY_LJET_CONFLUENT_OBSERVATION_RANK:              FULL_IF_NONRESONANT",
            "RAW_ROY_LJET_HEIGHT_EXPONENT:                         6/5",
            "UNIFORM_ALL_NONZERO_U_RAW_RANK:                       FALSE",
            "FLOW_COMPATIBLE_U_LOG2_RAW_FULL_RANK:                 TRUE",
            "WRONSKIAN_TABLE_LINEAR_DATA_RANK:                     r",
            "CS2_RAW_OBSERVATION_SUPPLIER:                         CONDITIONAL",
            "CS2_LABELLED_GENERALIZED_EIGENJET_SUPPLIER:           OPEN",
            "CS3_SMALLNESS_AFTER_SPECTRAL_EXTRACTION:              OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "REMBT-GLOBAL-EXTERIOR-SPECTRAL-DISCRIMINANT.md",
        (
            "GLOBAL_DISCRIMINANT_POLYNOMIAL_NONZERO:                PROVED",
            "GLOBAL_DISCRIMINANT_CONSTANT_TERM:                     PROVED_EXACTLY",
            "ACTUAL_U_LOG2_NONRESONANT_FOR_ALL_FINITE_A_B:          PROVED",
            "UNIFORM_ALL_NONZERO_ALGEBRAIC_U_NONRESONANCE:          FALSE",
            "GLOBAL_EXTERIOR_FORMAL_HEIGHT_EXPONENT:                3",
            "GLOBAL_EXTERIOR_WITHIN_FINAL_52_OVER_15_ALLOWANCE:     TRUE",
            "QUANTITATIVE_LOWER_BOUND_AT_LOG2:                      PROVED_SUPERCRITICAL_18_OVER_5",
            "HCIZ_FACTORIAL_SAME_OBJECT_CANCELLATION:               OPEN",
            "ACTUAL_RE6_DETERMINANT_LINE_ATTACHMENT:                OPEN",
            "SCHANUEL_PROVED:                                       FALSE",
        ),
    )
    require(
        "REMBT-FIXED-DIAGONAL-P-REGULAR-SMITH-AUDIT.md",
        (
            "DECLARED_FIXED_DIAGONAL_RANGE: 6<=q<=25",
            "EXACT_DETERMINANTAL_DIVISOR_SEQUENCE: VERIFIED",
            "DOUBLE_POSITIVE_EDGES: 3",
            "COMPLETE_UNIT_EDGES: q=14->15 AND q=18->19",
            "LENGTH_AT_LEAST_TWO_SUCCESS_CHAIN: FALSE",
            "NEW_Z_OVER_8_UNIT_EDGE: VERIFIED",
            "FINITE_STATE_2_ADIC_SMITH_TRANSITION: OPEN",
            "P_REGULAR_OR_P_AUTOMATIC_SMITH_SEQUENCE: NOT_PROVED",
            "INFINITE_CONTINUOUS_UNIT_EDGE_FAMILY: NOT_PROVED",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "REMBT-GESD-HCIZ-TRACE-CAP-NOGO.md",
        (
            "HCIZ_IS_HAAR_PROBABILITY_EXPECTATION:                 PROVED",
            "POSITIVE_SCHUR_SUM_TRACE_CAP:                         PROVED",
            "ORIGINAL_WINDOW_MAX_TRACE_POWER:                     3",
            "MAX_ROY_WINDOW_MAX_TRACE_POWER:                      153/50",
            "MAX_ROY_WINDOW_INVERSE_LOG_LOWER_POWER:              18/5",
            "FULL_POSITIVE_SCHUR_CAN_REACH_52_OVER_15:             FALSE",
            "SADDLE_IMPROVEMENT_CAN_CHANGE_18_OVER_5_POWER:        FALSE",
            "HCIZ_FACTORIAL_SAME_OBJECT_CANCELLATION:              OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-HNF-RELATIVE-MARK-ATTACHMENT-AND-K2-OWNER-AUDIT.md",
        (
            "OLD_HNF_TO_RELATIVE_ORBIT_BASED_CHAIN_MAP: CONSTRUCTED",
            "OLD_HNF_MARK_IMAGE: 9*[Z]",
            "OLD_HNF_MARK_IMAGE_ORDER: 2",
            "OLD_HNF_TO_TOY_COEFFICIENT_NATURAL_TRUNCATION: ZERO",
            "FUNCTORIAL_HNF_TO_ROY_LABEL_DICTIONARY: NOT_CONSTRUCTED",
            "K2_FIXED_LABELS_INSIDE_ASYMPTOTIC_ROY_HALO: TRUE",
            "K2_SAME_SELECTED_PN_SMALLNESS: TRUE",
            "K2_FIXED_TOY_PSTAR_SMALLNESS_FROM_ROY: FALSE",
            "UNIT_STEP_FINITE_FIBER_EQUALS_FLOW_COMPATIBLE_ANALYTIC_FIBER: FALSE",
            "UNIFORM_RELATIVE_NODE_EDGE_FOR_SELECTED_PN: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "BI-CONFLUENT-HCIZ-FACTORIAL-OWNER-SPLIT-AUDIT.md",
        (
            "HCIZ_UNIVERSAL_FACTORIAL_IDEAL:                    (F_n)",
            "FINITE_TWO_SIDE_IDEAL_ALREADY_IN_HCIZ_NUMERATOR:   TRUE",
            "EXISTING_DELTA_SATURATED_EDGE_HAS_RANK_N_OWNER:    FALSE",
            "EXACT_F_N_SAME_OBJECT_CANCELLATION:                FALSE_FOR_EXISTING_OBJECTS",
            "NAIVE_CONFLUENT_SHUFFLE_QUOTIENT_INTEGER:           FALSE",
            "SIGNED_SHUFFLE_DIVISOR_CANDIDATE:                   WELL_DEFINED_BUT_UNATTACHED",
            "HCIZ_RESIDUAL_INVERSE_EXPONENT:                    18/5",
            "BI_CONFLUENT_HCIZ_OWNER_SPLIT:                     OPEN",
            "SCHANUEL_PROVED:                                   FALSE",
        ),
    )
    require(
        "REMBT-GLOBAL-SCHUR-DIVIDED-POWER-ENDPOINT-AUDIT.md",
        (
            "GLOBAL_RANK_N_FACTORIAL_ENDPOINT:                    CONSTRUCTED",
            "FACTORIAL_ENDPOINT_COKERNEL_ORDER:                   F_n",
            "LOWEST_SCHUR_CELL_SAME_OBJECT_ATTACHMENT:            PROVED",
            "SIGNED_SHUFFLE_VIRTUAL_PERFECT_COMPLEX:               CONSTRUCTED",
            "MAP_TO_LAMBDA_ZERO_EXPONENTIAL_KERNEL_LINE:           CONSTRUCTED",
            "FORMAL_GESD_HAS_UNIVERSAL_F_N_CONTENT:                FALSE",
            "LOG2_ALGEBRAIC_P_ADIC_SPECIALIZATION:                 UNAVAILABLE",
            "BASED_INTEGRAL_MAP_TO_ACTUAL_FULL_GESD:               OPEN",
            "HCIZ_F_N_SAME_OBJECT_CANCELLATION_IN_FULL_GESD:       NOT_PROVED",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-MULTILEVEL-THETA-VIRTUAL-NODE-CAPACITY-AUDIT.md",
        (
            "THETA_JETS_CAN_INCREASE_LOCAL_RANK:                   TRUE",
            "COMMUTING_THETA_INCREASES_SEMISIMPLE_NODE_SUPPORT:    FALSE",
            "FORMAL_MULTIPLICITY_COUNTED_AS_NEW_NODES:             FORBIDDEN",
            "DENSE_VIRTUAL_NODE_VANDERMONDE_PENALTY_POWER:         18/5",
            "DENSE_VIRTUAL_NODE_LEADING_CONSTANT:                  27/100",
            "HCIZ_27_OVER_100_DEFICIT_REMOVED:                     FALSE",
            "PSTAR_ORBIT_PACKET_SURJECTS_RELATIVE_2_PRIMARY:        FALSE",
            "PSTAR_TWO_DIRECTIONS_GENERATE_RELATIVE_2_PRIMARY:      TRUE",
            "THETA_SMALL_LATTICE_TO_PSTAR_2_PRIMARY_SURJECTION:     OPEN",
            "PSTAR_RELATIVE_QUOTIENT_CAN_OWN_ORDER16_MARK:           FALSE",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "REMBT-SCHUR-REES-TAIL-DEFECT-COMPLEX-AUDIT.md",
        (
            "SCHUR_REES_TRUNCATED_TAIL_COMPLEX:                   CONSTRUCTED",
            "LAMBDA_ZERO_LAYER_OWNER:                             C_F(n)",
            "FULL_TAIL_PERFECT_OVER_Z:                            FALSE",
            "FULL_TAIL_TOTAL_LOCAL_LENGTH_FINITE:                 FALSE",
            "TAIL_DEFECT_O_N_27_OVER_20:                          FALSE_WITHOUT_CUTOFF_OR_NUCLEAR_COMPLETION",
            "CUTOFF_K_SUPERCRITICAL_THRESHOLD:                    K>=N^(27/40+epsilon)",
            "FORMAL_GESD_POLYNOMIAL_IDENTIFIED_WITH_REES_FAMILY:  FALSE",
            "PADIC_LOG2_SAME_OBJECT_USED:                         FALSE",
            "BASED_MAP_TO_ACTUAL_FULL_GESD:                       OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "RUBINSTEIN-RH-265PAGE-WORKING-DRAFT-AUDIT.md",
        (
            "IDENTIFIED_PERSON:                    Michael O. Rubinstein",
            "PDF_PAGES:                            265",
            "MAIN_INEQUALITY_M_PROVED_IN_PAPER:     FALSE",
            "H0_TO_H12_PROVED_OUTRIGHT_IN_PAPER:   NONE",
            "TRADITIONAL_HUMAN_READABLE_PROOF:     INCOMPLETE",
            "SCHANUEL_PROVED_BY_THIS_DOCUMENT:      FALSE",
        ),
    )
    require(
        "RUBINSTEIN-RH-V2-METHODOLOGY-SCHANUEL-AUDIT.md",
        (
            "HEIGHT_TWO_HURWITZ_DIVISIBILITY_PATTERN:              PROVED_IN_LEMNISCATE_MODEL",
            "CURRENT_ROY_OBJECT_HAS_HEIGHT_TWO_FORMAL_GROUP:       NOT_PROVED",
            "THETA_SMALL_FAMILY_SLOPE_FOR_RELATIVE_ORBIT:          OPEN",
            "SAME_MAP_INTEGRAL_METRIC_RANK_IDENTIFICATION:         OPEN",
            "NEW_SCHANUEL_TOOL_TARGET_WINDOW_SUPPLY:               SPECIFIED",
            "DIRECT_SCHANUEL_GATE_CLOSED_BY_RUBINSTEIN_V2:         FALSE",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-SELECTED-PN-RELATIVE-EDGE-CONGRUENCE-ESCAPE-AUDIT.md",
        (
            "SELECTED_RELATIVE_EDGE_RANK_OPEN: PROVED",
            "MOD16_PSTAR_CYLINDER_COMPATIBLE_WITH_ROY_ORIGIN_FILTER: FALSE",
            "FILTERED_MARKED_TEMPLATE_FINITE_T6: PROVED",
            "FILTERED_SEED_MULTIPLICATION_UNIFORM_IN_T: PROVED",
            "UNIFORM_FILTERED_MARKED_MOD16_TEMPLATE_EXISTS: PROVED",
            "CURRENT_ROY_SHORT_BODY_HITS_FILTERED_MARKED_CYLINDER: OPEN",
            "SAME_MAP_INTEGRAL_METRIC_RANK_RELATIVE_EDGE: OPEN",
            "H12_UNIFORM_WINDOW_SELECTED_RELATIVE_EDGE_SUPPLY: OPEN",
            "U1_TO_LOG2_RANK_COMPARISON: PROVED",
            "U1_TO_LOG2_INTEGRAL_SMITH_TRANSPORT: FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "REMBT-THETA-SMALL-FAMILY-SLOPE-AUDIT.md",
        (
            "THETA_SMALL_FAMILY_SLOPE_FINITE_TOOL:                 CONSTRUCTED",
            "Q2_SECOND_OVERLAP_SURJECTIVITY_THEOREM:               PROVED",
            "Q2_AFFINE_SELECTION_LOG_LOSS:                         log(2s)",
            "TOTAL_OR_AVERAGE_RANK_ALONE_SUFFICES:                 FALSE",
            "TRACE_FORMULA_USED:                                   FALSE",
            "SELECTED_PN_MOD16_LIFT_FROM_Q2_ALONE:                 FALSE",
            "ACTUAL_THETA_OVERLAP_INPUT:                           OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-RUBINSTEIN-HEIGHT2-ROY-FORMAL-GROUP-AUDIT.md",
        (
            "RUBINSTEIN_HEIGHT2_LOGARITHM_MECHANISM:              VERIFIED",
            "ROY_TRUE_LOCAL_FORMAL_GROUP:                         G_a_TORSOR_X_G_m",
            "ROY_MULTIPLICATIVE_HEIGHT_AT_ODD_P:                  ONE",
            "RATIONAL_HONDA_HEIGHT2_CONJUGACY:                    CONSTRUCTED",
            "INTEGRAL_HONDA_HEIGHT2_CONJUGACY:                    IMPOSSIBLE",
            "P2_REDUCTION_OBSTRUCTION:                            PROVED",
            "REAL_LOG2_EQUALS_PADIC_LOG2:                         FALSE",
            "DIVIDED_DERIVATIVE_RETAINS_FACTORIAL_GAIN:            FALSE",
            "SAME_OBJECT_HEIGHT2_ROY_REALIZATION:                  FALSE",
            "CURRENT_18_OVER_5_GAP_CLOSED:                         FALSE",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "REMBT-SELECTED-PN-TARGETED-CHARACTER-LARGE-SIEVE-AUDIT.md",
        (
            "ACTUAL_FILTERED_COEFFICIENT_TARGET:                   DEFINED",
            "ACTUAL_THETA_FAMILY_IMAGES_HNW:                       DEFINED",
            "TARGETED_CHARACTER_LARGE_SIEVE_TOOL:                 PROVED",
            "CURRENT_DATA_BOUNDS_TARGETED_CHARACTER_MOMENT:        FALSE",
            "Q2_SURJECTIVITY_ALONE_HITS_FILTERED_MOD16_SEED:       FALSE",
            "TRACE_WORD_OPERATOR_COST:                            2k*r_N*h_Theta(N)",
            "UNIFORM_Z_TO_Z3OVER2_WINDOW_REQUIRED:                 TRUE",
            "CURRENT_H12_STYLE_SUPPLY:                             OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-INHOMOGENEOUS-AFFINE-CONGRUENCE-ROY-SELECTION-AUDIT.md",
        (
            "AFFINE_CYLINDER_EXACT_INVARIANT:                       rho_G",
            "AFFINE_CYLINDER_HIT_IFF_RHO_G_LE_ONE:                 PROVED",
            "VOLUME_ENTROPY_COST_MOD16:                            d*log(16)",
            "POINTWISE_16_POWER_HEIGHT_COST_SUBCRITICAL:           FALSE",
            "ORDINARY_SUCCESSIVE_MINIMA_FORCE_TARGET_COSET:        FALSE",
            "DUAL_RESIDUE_WIDTH_OBSTRUCTION:                       PROVED",
            "SAME_PACKET_SHRUNK_BODY_AFFINE_SELECTION:             PROVED",
            "CURRENT_ROY_MOD16_COSET_DISCREPANCY:                  OPEN",
            "STRONG_H12_EVERY_SCALE_AFFINE_ROY_SELECTION:          OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-FILTERED-SEED-MULTIPLICATION-UNIFORM-SMITH-THEOREM.md",
        (
            "FILTERED_SEED_MULTIPLICATION_UNIFORM_IN_R: PROVED",
            "OLD_BLOCK_PRIMITIVE_ALL_R: PROVED",
            "NEW_BLOCK_SMITH_ALL_R: (1,1,2)",
            "FULL_RELATIVE_ORBIT_SMITH_ALL_R: (1,1,1,1,1,2)",
            "HALF_COLUMN_MARK_NONZERO_ALL_R: PROVED",
            "FILTERED_MARKED_TEMPLATE_ALL_DEPTHS: PROVED",
            "FILTERED_MARKED_MOD16_CYLINDER_ALL_DEPTHS: PROVED",
            "ROY_SMALL_LATTICE_HITS_TEMPLATE_RESIDUE: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "REMBT-MOD16-SCALE-TRANSLATION-CODE-SPECTRAL-AUDIT.md",
        (
            "S1_ACTS_ON_FIXED_ORIGIN_FILTERED_QUOTIENT:            FALSE",
            "MOD2_POSITIVE_W_BLOCK_KILLED_AFTER_ONE_SCALE:         TRUE",
            "MOD16_POSITIVE_W_BLOCK_KILLED_AFTER_FOUR_SCALES:      TRUE",
            "ORBIT_LOWERING_ZMULT_CONSTANT_CHARACTER_GAP:          FALSE",
            "MINIMUM_MISSING_OPERATOR_TYPE:                        W_BLOCK_MIXER",
            "TARGETED_DUAL_BLOCK_DISTANCE_TOOL:                    DEFINED",
            "CURRENT_ORBIT_DUAL_RELATIVE_DISTANCE:                 O(1/t)",
            "UNIFORM_THETA_BLOCK_CODE_DISTANCE:                    OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-SHRUNK-PACKET-MOD16-COVERING-CODE-AUDIT.md",
        (
            "TARGET_LIFT_SCORE_TLS:                                DEFINED",
            "RHO_G_LE_TLS:                                         PROVED",
            "TLS_LE_ONE_IMPLIES_LITERAL_ROY_BODY_HIT:              PROVED",
            "SYSTEMATIC_PACKET_BASELINE:                           (s,epsilon)=(d,1/(8d))",
            "SYSTEMATIC_SHRINK_VOLUME_COST_SUBCRITICAL:            TRUE",
            "DUAL_DISTANCE_FOURIER_TLS_CERTIFICATE:                CONSTRUCTED",
            "ROY_SHRUNK_PACKET_FULL_MOD2_RANK:                     OPEN",
            "WINDOW_UNIFORM_TLS_CERTIFICATE:                       OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-ORIGIN-FILTER-DENSE-BLOCK-CODE-AUDIT.md",
        (
            "ORIGIN_FILTER_IS_MULTIPLICATIVE_IDEAL:                PROVED",
            "POSTPRODUCT_RECTANGULAR_TRUNCATION_PRESERVES_FILTER:  FALSE",
            "TARGET_ALREADY_IN_SMALL_MODULE_NECESSARY:             PROVED",
            "MIXER_CREATES_MISSING_AFFINE_INCIDENCE:               FALSE",
            "BINARY_CODE_TARGETED_BLOCK_AMPLIFIER:                 PROVED",
            "SYSTEMATIC_RATE_ONE_QUARTER_DISTANCE_ONE_TENTH:        PROVED_ASYMPTOTICALLY",
            "DIRECT_MIX_VOLUME_COST_SUBCRITICAL:                   TRUE",
            "CURRENT_ROY_SMALL_SPANNING_PACKET_IN_SHRUNK_BODY:      OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-H12-DIRECT-TARGET-SPAN-COMPILER.md",
        (
            "DIRECT_TARGET_SPAN_COMPILER:                         PROVED",
            "REQUIRED_UNIFORM_SHRINK:                             1/(8s)",
            "BLOCK_CODE_REQUIRED_AFTER_DIRECT_INCIDENCE:          FALSE",
            "HIGH_MOMENT_TRACE_REQUIRED_AFTER_DIRECT_INCIDENCE:   FALSE",
            "ACTUAL_H12_SHRUNK_TARGET_SPAN_SUPPLIER:              OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-SHRUNK-ROY-MOD2-SPAN-TRANSFERENCE-AUDIT.md",
        (
            "FULL_MOD2_COVER_IF_2C_MU_LE_ONE:                     PROVED",
            "FULL_MOD2_SPAN_IF_LAMBDA_D_LE_2_OVER_CD:              PROVED",
            "LAMBDA_D_ONLY_DIMENSION_FACTOR_NECESSARY:             PROVED",
            "FULL_MOD2_SPAN_IMPLIES_TARGET_MOD16_HIT:              FALSE",
            "ARBITRARY_VOLUME_IMPLIES_FULL_MOD2_SPAN:              FALSE",
            "POLYNOMIAL_SHRINK_VOLUME_DEBIT_SUBCRITICAL:           TRUE",
            "CURRENT_ROY_TARGET_G_MOD16_HIT:                       OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-FILTERED-LATTICE-EXPLICIT-MOD16-BASIS-AUDIT.md",
        (
            "FILTERED_KD_RECURSIVE_EXACT_SEQUENCE:                 PROVED",
            "TARGET_ADAPTED_FIXED_RANK_SIX_BLOCK:                  PROVED",
            "TARGET_BLOCK_COEFFICIENT_HEIGHT_UNIFORM:              21",
            "TARGET_QR_IN_EXPLICIT_BLOCK_MOD16:                    PROVED",
            "TARGET_BLOCK_PRIMITIVE_IN_FULL_FILTERED_LATTICE:      PROVED",
            "LEVEL_LOCAL_COMPLEMENT_PRIMORIAL_INDEX:               PROVED",
            "EXPLICIT_BLOCK_IS_CURRENT_ROY_SMALL_OWNER:            NOT_PROVED",
            "CURRENT_SHRUNK_ROY_BODY_HITS_TARGET_CYLINDER:          OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-ACTIVE-BOX-FILTERED-TEMPLATE-CAPACITY-AUDIT.md",
        (
            "ABSTRACT_QR_MARKED_TEMPLATE_ALL_DEPTHS:              PROVED",
            "QR_FITS_ACTIVE_ROY_BOX_AT_DEPTH_TN:                  FALSE",
            "FIXED_W_DEGREE_TWO_CAN_REACH_ACTIVE_DEPTH:           FALSE",
            "CONFLUENT_ORDER_CAPACITY:                            (A+1)(b+1)-1",
            "MINIMUM_ACTIVE_W_DEGREE_EXPONENT:                    3/20",
            "GROWING_W_HERMITE_PADE_CAPACITY_AVAILABLE:           TRUE",
            "GROWING_W_STABLE_RELATIVE_SMITH_MARK:                OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-FILTERED-SEED-ACTUAL-ROY-BODY-FEASIBILITY-AUDIT.md",
        (
            "FILTER_DEPTH_VERSUS_Z_DEGREE_INTERVAL:                 EMPTY",
            "ACTIVE_DEGREE_GAP_EXPONENT:                            3/20",
            "LITERAL_ZR_K3_IS_ACTUAL_ROY_SMALL_OWNER:               FALSE",
            "ACTUAL_ROY_SMALL_PACKET_HITS_TEMPLATE_MOD16:           OPEN",
            "SCHANUEL_PROVED:                                       FALSE",
        ),
    )
    require(
        "T4-ACTUAL-ROY-OBSERVATION-POLAR-POISSON-INCIDENCE-AUDIT.md",
        (
            "TRANSPOSE_L1_EQUALS_POLAR_SUPPORT:                    PROVED",
            "ACTUAL_MATRIX_DUAL_NONINCIDENCE_CERTIFICATE:          PROVED",
            "TARGET_POISSON_INCIDENCE_CRITERION:                   PROVED",
            "CURRENT_K_OVER_8S_MOD16_INCIDENCE:                    OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-HURWITZ-NULL-MASK-BOCKSTEIN-LIFT-AUDIT.md",
        (
            "HURWITZ_NULL_MASK_ALL_ORIGIN_JETS_MOD16: PROVED",
            "RELATIVE_SMITH_MARK_FOR_FIXED_MASK: PROVED",
            "BOCKSTEIN_LIFT_CRITERION: PROVED",
            "MULTIPLICATIVE_MASK_ACTIVE_BUDGET: INSUFFICIENT",
            "CONGRUENCE_CONSTRAINED_HERMITE_PADE_ACTIVE_LIFT: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "RUBINSTEIN-RH-V2-THETA-MULTIPLICITY-TRANSFER-AUDIT.md",
        (
            "It is not literal geometric multiplicity",
            "T-S1 Same owner",
            "T-S8 Supply",
            "The first serious bottleneck is not optimizing the number of theta levels",
            "No claim of a proof of RH or Schanuel's conjecture is made here",
        ),
    )
    require(
        "T4-SINGLELEVEL-CONGRUENCE-HERMITE-PADE-ROY-INCIDENCE-AUDIT.md",
        (
            "BOCKSTEIN_FIRST_GATE:                                 EXACT",
            "SINGLELEVEL_INCIDENCE_CONSTANT_KAPPA16:               DEFINED",
            "KAPPA16_LE_1_OVER_C_IFF_ACTUAL_HIT:                  PROVED",
            "ACTIVE_KAPPA16_LE_1_OVER_8S:                          OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-RESIDUE-ADAPTED-CONGRUENCE-HERMITE-PADE-TEMPLATE-AUDIT.md",
        (
            "RESIDUE_ADAPTED_EXACT_TEMPLATE:                    DEFINED BY (0.1)",
            "EXACT_ORDER_PLUS_SHORT_HEIGHT_IMPLIES_ROY_HALO:    PROVED",
            "HOMOGENEOUS_EXACT_KERNEL_SIEGEL_EXPONENT:          9/10",
            "MARKED_AFFINE_SIEGEL_BOUND:                        OPEN",
            "SCHANUEL_PROVED:                                   FALSE",
        ),
    )
    require(
        "T4-EXPONENTIAL-JET-2PRIMARY-BOCKSTEIN-RECURRENCE.md",
        (
            "FINITE_DIFFERENCE_STIRLING_NORMAL_FORM: PROVED",
            "JET_BY_JET_KERNEL_FIBRE_RECURRENCE: PROVED",
            "BOCKSTEIN_OBSTRUCTION_IS_2_PRIMARY: PROVED",
            "HURWITZ_CLASS_ACTIVE_RANGE_UNIFORM_VANISHING: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "LANGLANDS-ARITHMETIC-GEOMETRY-MU-MARK-AUDIT.md",
        (
            "ADELIC_SIEGEL_DIRECTLY_PROVES_MARKED_AFFINE_MINIMUM:  FALSE",
            "ARAKELOV_ALL_QUOTIENT_SLOPES_POTENTIALLY_RELEVANT:    TRUE",
            "MARKED_LAST_MINIMUM_SYNTHESIS_LEMMA:                  PROVED",
            "CURRENT_MU_MARK_BOUND:                                OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "RUBINSTEIN-265P-RH-WORKING-GUIDE-AUDIT.md",
        (
            "RUBINSTEIN_IS_INDEPENDENT_COMPLETE_PROOF: FALSE",
            "RUBINSTEIN_IS_HIGH_VALUE_READING_GUIDE:    TRUE",
            "MAIN_INEQUALITY_M_PROVED_IN_PAPER:          FALSE",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "PRESCRIBED-CONGRUENCE-COSET-INHOMOGENEOUS-SIEGEL-AUDIT.md",
        (
            "OFF_THE_SHELF_ADELIC_SIEGEL_HITS_PRESCRIBED_MOD2_COSET: FALSE",
            "GENERAL_INHOMOGENEOUS_BOUND_HAS_LOG_HEIGHT_LT_N:         FALSE",
            "HOMOGENEOUS_SIEGEL_BOUND_HAS_LOG_HEIGHT_LT_N:           TRUE",
            "AVERAGE_VOLUME_IMPLIES_COVERING:                         FALSE",
            "SCHANUEL_PROVED:                                         FALSE",
        ),
    )
    require(
        "T4-STIRLING-LAYER-SMITH-CONTENT-AND-LAST-MINIMUM-AUDIT.md",
        (
            "STIRLING_LAYER_2PRIMARY_CONTENT_BOUND: PROVED",
            "ACTIVE_V2_MAXIMAL_MINOR_CONTENT_LOWER_BOUND: T^2/(8(B+1))+O(T)",
            "BOMBIERI_VAALER_BAD_CODIMENSION_EXPONENT: 17/10",
            "RANK_ONE_PADE_LAST_MINIMUM_COUNTEREXAMPLE: PROVED",
            "ACTIVE_LAMBDA_D_LE_1_OVER_8CD: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-EXPLICIT-EXPONENTIAL-PERFECT-SYSTEM-PARITY-AUDIT.md",
        (
            "MAHLER_RATIONAL_PROFILE_PERFECTNESS:              PROVED",
            "DIRECT_PROFILE_LOG_HEIGHT_POWER:                  27/10",
            "FULL_KERNEL_HOMOGENEOUS_LOG_HEIGHT_POWER:         9/10",
            "EXPLICIT_CIRCUIT_LATTICE_ODD_SATURATION:          OPEN",
            "SCHANUEL_PROVED:                                  FALSE",
        ),
    )
    require(
        "T4-BOST-SLOPE-ACTUAL-JET-KERNEL-AUDIT.md",
        (
            "BOST_FILTERED_SLOPE_APPLIES_TO_JET_FILTRATION:       TRUE",
            "BOST_RECOVERS_HOMOGENEOUS_HEIGHT_POWER:             9/10",
            "BOST_AVERAGE_SLOPE_IMPLIES_LAST_MINIMUM:             FALSE",
            "ALL_QUOTIENT_SAME_MAP_EVALUATION_FAMILY:             OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "CONDENSED-SOLID-ANALYTIC-RINGS-SCHANUEL-GATE-AUDIT.md",
        (
            "CONDENSED_DERIVED_LIMIT_ORGANIZES_BOCKSTEIN_TOWER: TRUE",
            "LIM1_VANISHING_IMPLIES_MARKED_LIFT_EXISTS:         FALSE",
            "CLOSED_IMAGE_GIVES_ALL_QUOTIENT_SLOPE:              FALSE",
            "CONDENSED_SOLID_SUPPLIES_NEW_EFFECTIVE_HEIGHT_GAIN: FALSE",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-VALUATED-MATROID-HEREDITARY-PLUECKER-SLOPE-NOGO.md",
        (
            "VALUATED_MATROID_EXCHANGE_TO_ALL_QUOTIENT: FALSE",
            "ARITHMETIC_MATROID_AXIOMS_TO_ALL_QUOTIENT: FALSE",
            "LORENTZIAN_ULC_TO_ALL_QUOTIENT: FALSE",
            "MODULAR_REWEIGHTING_COUNTEREXAMPLE: PROVED",
            "HEREDITARY_FORCED_BASIS_MARGIN_DEFINED: PROVED",
            "ACTIVE_METRIZED_HEREDITARY_SLOPE: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-2SATURATED-EXPONENTIAL-PROFILE-PACKET-AUDIT.md",
        (
            "ODD_COORDINATE_MINOR_SATURATION_CRITERION:          PROVED",
            "RAW_JET_MOD2_RANK_AT_ACTIVE_PARAMETERS:             4",
            "RAW_PROFILE_CIRCUIT_PARITY_PACKET:                  IMPOSSIBLE",
            "DIAMONDS_DETERMINE_PRIMITIVE_CIRCUIT_PARITY:        FALSE",
            "ACTIVE_PRIMITIVE_PARITY_STAIRCASE:                  OPEN",
            "ACTIVE_2SATURATED_SHORT_PACKET:                     OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-MINIMUM-2ADIC-BASIS-FUNDAMENTAL-CIRCUIT-PACKET.md",
        (
            "FUNDAMENTAL_CIRCUIT_PACKET_ODD_SATURATION:          PROVED",
            "HEREDITARY_2SATURATED_FRAME_EXISTENCE:              PROVED",
            "PRIMITIVE_SUPPORT_EXCHANGE_REQUIRED_FOR_EXISTENCE:  FALSE",
            "ROY_METRIZED_MINIMUM_BASIS:                         OPEN",
            "ACTIVE_MARKED_SHORT_PACKET:                         OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-ACTUAL-JET-ROY-GAUGE-HEREDITARY-TAU-COUNTEREXAMPLE.md",
        (
            "ACTUAL_JET_RESTRICTION_CRITICAL_TAU:               PROVED",
            "ACTIVE_TAU_LOWER_POWER:                            27/20",
            "UNIFORM_SUBCRITICAL_HEREDITARY_TAU:                FALSE",
            "NARROW_ADAPTED_QUOTIENT_CHAIN_TAU:                 OPEN",
            "SCHANUEL_PROVED:                                   FALSE",
        ),
    )
    require(
        "STEPANOV-EXPONENTIAL-CHEBYSHEV-SCHANUEL-AUDIT.md",
        (
            "REAL_EXPONENTIAL_CHEBYSHEV_ZERO_BOUND:               PROVED",
            "NAIVE_STEPANOV_MULTIPLICITY_SURPLUS_IN_CHAR_ZERO:    NONE",
            "THETA_SIMULATED_MULTIPLICITY_IS_GEOMETRIC:           FALSE",
            "ARITHMETIC_STEPANOV_COMPRESSION:                     OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-PRIMITIVE-SUPPORT-EXCHANGE-BOCKSTEIN-CLOSURE-AUDIT.md",
        (
            "ADJACENT_PRIMITIVE_SUPPORT_EXCHANGE_STAIRCASE:      FALSE",
            "FINITE_PROFILE_MOD2_SPAN_IN_COUNTEREXAMPLE:         3_OF_4",
            "BOCKSTEIN_CLOSURE_EQUALS_2SATURATION:               PROVED",
            "ONE_STEP_GLOBAL_HALF_SUM_REPAIRS_EXAMPLE:           PROVED",
            "ACTIVE_UNIFORM_2SATURATION_DEPTH:                   OPEN",
            "HEREDITARY_ALL_HN_BOCKSTEIN_PACKET:                 OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-BOST-HN-EXTERIOR-STEPANOV-SEMISTABILITY-AUDIT.md",
        (
            "TAIL_JET_MAP_DETECTS_ALL_RATIONAL_DIRECTIONS: PROVED",
            "STANDARD_TAIL_HEIGHT_AVAILABLE_BOUND: N^(9/5+o(1))",
            "TOTAL_POSITIVITY_IMPLIES_NEAR_SEMISTABILITY: FALSE",
            "STEPANOV_PROVIDES_ALL_HN_QUOTIENT_DETECTION: FALSE",
            "LOCAL_PACKET_HN_TRANSPORT: DEFINED",
            "CONSECUTIVE_LOCAL_KERNELS_GENERATE_F_OVER_Q: PROVED",
            "INTEGRAL_LOCAL_COKERNEL_IS_SMITH_TORSION: PROVED",
            "LOCAL_TRANSFER_GROUP_CONTENT_RATIO: PROVED",
            "MINIMAL_LOCAL_WINDOW_BV_HEIGHT_POWER: 3/2",
            "MESOSCOPIC_WINDOW_BV_HEIGHT_POWER_AT_BETA_11_20: 19/20",
            "SLIDING_WINDOW_MIN_SLOPE_TRANSFER: PROVED",
            "RESIDUE_SERRE_DUAL_KERNEL_MODEL: PROVED",
            "HN_DUAL_PROJECTION_REFORMULATION: PROVED",
            "SOBOLEV_CHRISTOFFEL_PROJECTOR_MODEL: PROVED",
            "RANK_ONE_EXACT_SEMISTABILITY: FALSE",
            "CAUCHY_BINET_RANK_ONE_DEFECT_POWER: 27/10",
            "INTEGRAL_2SATURATED_PACKET_GENERATION: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-ADAPTED-HN-FLAG-MINIMUM-BASIS-CIRCUIT-AUDIT.md",
        (
            "MINIMUM_BASIS_PACKET_PRESERVES_MOD16:               PROVED",
            "FUNDAMENTAL_PACKET_BOUNDED_RATIONAL_INVERSE:        PROVED",
            "SHORT_MINIMUM_BASIS_FLAG_SUFFICIENT:                PROVED",
            "MINIMUM_2ADIC_BASIS_ALONE_CONTROLS_HEIGHT:          FALSE",
            "CONSECUTIVE_BALANCED_TOP_POTENTIAL_SUBCRITICAL:     PROVED",
            "CONSECUTIVE_BALANCED_COEFFICIENT_SHORT:             FALSE",
            "ACTIVE_FULL_PRIMITIVE_CIRCUIT_CONTENT_BOUND:        OPEN",
            "ACTIVE_ADELIC_EQUILIBRIUM_PROFILE:                  OPEN",
            "ACTIVE_ADAPTED_HN_FLAG:                             OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-THETA-SMOOTHED-ADELIC-EQUILIBRIUM-PROFILE.md",
        (
            "INTERVAL_LOG_EQUILIBRIUM_IS_ARCSINE:                PROVED",
            "SINGLE_LAYER_EQUILIBRIUM_ENDPOINT_POWER:            21/20",
            "THETA_SMOOTHING_CRITICAL_POWER:                     1/20",
            "INTERLACED_INTEGRAL_EQUILIBRIUM_LAYERS:             OPEN",
            "INTEGER_ARCSINE_LOW_ORDER_LOAD_LAYERS:               PROVED",
            "LOW_ORDER_LAYERS_LIE_IN_ACTIVE_ORDER_T_KERNEL:       FALSE",
            "THETA_PREFIX_COMPOSITION_TO_ORDER_T:                 OPEN",
            "SAME_MAP_ADDITIVE_VALUATION_RETURN:                 OPEN",
            "THETA_SMOOTHED_ADELIC_EQUILIBRIUM:                 NOT_PROVED",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-THETA-PREFIX-STEPANOV-MULTIPLICATION-NOGO.md",
        (
            "PRODUCT_ADDS_EXACT_EXPONENTIAL_ORDERS:              PROVED",
            "PRODUCT_ADDS_BIDEGREE_BUDGETS:                      PROVED",
            "LINEAR_SUPERPOSITION_ADDS_ORDERS_UNIFORMLY:          FALSE",
            "POWER_SUBSTITUTION_COMPRESSES_ORDER_VS_DEGREE_CHAR0: FALSE",
            "EXP_GRAPH_GROUP_ENDOMORPHISM_AMPLIFIES_ORDER:        FALSE",
            "NAIVE_THETA_PREFIX_MULTIPLICATION_COMPRESSES_HEIGHT: FALSE",
            "FROBENIUS_LIKE_THETA_ENDOMORPHISM:                  OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-THETA-PREFIX-COMPOSITION-SAME-MAP-AUDIT.md",
        (
            "ORDINARY_L_PREFIX_COMPOSITION_TO_JT:                EXACT",
            "PREFIX_COMPOSITION_RANK_COMPRESSION:                NONE",
            "LAST_PREFIX_INTEGRAL_HEIGHT_POWER:                  27/20",
            "PRODUCT_LAYER_ORDER_ADDITIVITY:                     PROVED",
            "ARCSINE_PRODUCT_STRICT_EXPONENT_WINDOW:             EMPTY",
            "ARITHMETIC_STEPANOV_COMPRESSION_FOR_ACTUAL_JT:      OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "HARMONIC-AUTOMORPHIC-SCHANUEL-AUDIT.md",
        (
            "FOURIER_MOMENT_JET_IDENTIFICATION:                  PROVED",
            "PARSEVAL_COEFFICIENT_METRIC_IDENTIFICATION:         PROVED",
            "BLACKBOX_TURAN_NAZAROV_SUPPLIES_O_N_HN_DEFECT:      FALSE",
            "HARMONIC_MESOSCOPIC_NEAR_SEMISTABILITY:             OPEN",
            "AUTOMORPHIC_REALIZATION_OF_ACTUAL_JET_PACKET:       OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-SU2-DIAGONAL-BINOMIAL-RESIDUE-AUDIT.md",
        (
            "DIAGONAL TENSOR REALIZATION OF binom(n,j)^m:        PROVED",
            "PRIMITIVITY OF THE DIAGONAL COORDINATE LATTICE:    PROVED",
            "REALIZATION AS A DIAGONAL sl_2 SUBMODULE:           FALSE",
            "SU(2) METRIC = ROY COEFFICIENT METRIC:              FALSE",
            "CLASSICAL KRAWTCHOUK/HAHN CLOSURE FOR GROWING m:    FALSE",
            "BOUNDARY CANCELLATION / PRIMITIVE VOLUME LOWER BOUND: OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-STATIONARY-TRANSFER-2PRIMARY-IWASAWA-MARKER-AUDIT.md",
        (
            "PARAMETER_FREE_SUBLINEAR_TRANSFER_EXPONENT: FALSE",
            "ONE_NODE_DELTA2: T-1-s_2(T-1)",
            "FINITE_DIFFERENCE_LOG_TOEPLITZ_RECURSION: PROVED",
            "BOCKSTEIN_DEPTH_EQUALS_DELTA2: PROVED",
            "POST_CLOSURE_MOD16_MARKER_TRANSPORT: PROVED",
            "MESOSCOPIC_DELTA2_LOGD_O_N: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-STATIONARY-TRANSFER-REDUNDANCY-THRESHOLD-AUDIT.md",
        (
            "FULL_RANK_IMPLIES_LOGARITHMIC_DELTA2: FALSE",
            "FIXED_ODD_M_SQUARE_FAMILY_LINEAR_DELTA2: PROVED",
            "ADDITIVE_BOUNDARY_ODDNESS_THROUGH_T40: VERIFIED_EVIDENCE_ONLY",
            "THREEFOLD_REDUNDANCY_ODDNESS_THROUGH_T40_M12: VERIFIED_EVIDENCE_ONLY",
            "THREEFOLD_REDUNDANCY_ODDNESS_THEOREM: OPEN",
            "ACTIVE_MESOSCOPIC_DELTA2_LOGD_O_N: OPEN",
            "SCHANUEL_PROVED: FALSE",
        ),
    )
    require(
        "T4-SOBOLEV-GRAM-BIVARIATE-SYMBOL.md",
        (
            "BIVARIATE_SOBOLEV_GRAM_SYMBOL:                      PROVED",
            "DERIVATIVE_NODE_FACTOR_SEPARATION:                  PROVED",
            "ACTIVE_GRAM_IS_T_BY_T_COEFFICIENT_SECTION:          PROVED",
            "EXACT_BOUNDARY_NUMERATORS_RETAINED:                 PROVED",
            "DOUBLE_DISPLACEMENT_RANK_AT_MOST_FOUR:              PROVED",
            "FINITE_SECTION_CHRISTOFFEL_INVERSE_ASYMPTOTICS:     OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-SOBOLEV-BOUNDARY-BLOCK-SYMBOL-AUDIT.md",
        (
            "FULL PRINCIPAL-PART TOEPLITZ SYMBOL:                EXACT",
            "SAME-ROY-METRIC SOBOLEV GRAM:                       EXACT",
            "BLOCK CHRISTOFFEL PROJECTOR:                        EXACT",
            "ADJACENT-NODE FRACTION-FREE RELATION:               EXACT",
            "MINIMAL EXACT LAYERWISE LINEAR STATE DIMENSION:     >=m",
            "FIXED-SIZE RH WITH UNIFORMLY BOUNDED JUMP COMPLEXITY: NOT PROVIDED",
            "BOUNDARY MATRIX IN GL_m(Z) UNIFORMLY:                FALSE",
            "PRIMITIVE EXTERIOR-VOLUME LOWER BOUND:               OPEN",
            "SCHANUEL_PROVED:                                     FALSE",
        ),
    )
    require(
        "T4-FRACTION-FREE-EXTERIOR-RECURRENCE-AUDIT.md",
        (
            "ALL_RANK_SCHUR_COMPLEMENT_IDENTITY:                 PROVED",
            "UNIVERSAL_PRIMITIVE_EXTERIOR_BOUND:                 1/covol(L)",
            "HIGH_RANK_GAMMA_GREATER_THAN_17_OVER_10:            CLOSED",
            "ADJACENT_TRANSFER_PRESERVES_PRIMITIVITY:            FALSE",
            "CLOSED_LOCAL_BLOCK_RECURRENCE_FOR_M_j:              IMPOSSIBLE_FOR_d>m",
            "RANK_FOUR_SURVIVES_EXTERIOR_POWER_UNIFORMLY:         FALSE",
            "LOW_AND_MEDIUM_RANK_NEAR_SEMISTABILITY:              OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-GIT-OPERATOR-CAPACITY-EXTERIOR-INEQUALITY-AUDIT.md",
        (
            "QUIVER_CAPACITY_POSITIVITY_EQUALS_SEMISTABILITY:    PROVED_IN_LITERATURE",
            "FULL_JET_GENERIC_CAPACITY_LOSS_POWER:               27/10",
            "GENERIC_CAPACITY_CLOSES_GAMMA_GREATER_THAN_17/10:  YES",
            "GENERIC_CAPACITY_CLOSES_LOW_MEDIUM_RANKS:           NO",
            "STRUCTURED_FILTERED_JET_CAPACITY_FACTORIZATION:     OPEN",
            "MISSING_EXTERIOR_INEQUALITY:                        OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "FRONTIER-ARITHMETIC-GEOMETRY-SCHANUEL-GATE-AUDIT.md",
        (
            "PRIMITIVE_EXTERIOR_TARGET_TYPED_FOR_Q_LE_QN:        PROVED",
            "ADELIC_SLOPE_DICTIONARY_FOR_LITERAL_LATTICE:        DIRECT",
            "AVERAGE_DEGREE_IMPLIES_MINIMUM_QUOTIENT_SLOPE:      FALSE",
            "FULL_DUAL_THETA_IMPLIES_ALL_PRIMITIVE_EXTERIORS:    PROVED",
            "RANK_ONE_NEAR_SEMISTABILITY_IMPLIES_ALL_EXTERIORS:  PROVED",
            "SECTIONAL_CAPACITY_CONTROLS_BOTTOM_QN_SLOPES:       FALSE",
            "OKOUNKOV_WEAK_LIMIT_EXCLUDES_VANISHING_BAD_TAIL:    FALSE",
            "UNIFORM_QUOTIENT_THETA_BOUND:                       REDUCED_TO_FULL_DUAL",
            "CAPACITY_TAIL_ARITHMETIC_DISCREPANCY:               BYPASSED_BY_FULL_DUAL_THETA",
            "JET_LOCAL_CLT_MINOR_ARC_BOUND:                      OPEN",
            "PRIMITIVE_EXTERIOR_INEQUALITY_P:                    REDUCED_TO_RANK_ONE",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-UNIFORM-QUOTIENT-THETA-LOCAL-CLT-AUDIT.md",
        (
            "FULL_DUAL_THETA_BOUND_IMPLIES_ALL_QUOTIENT_BOUNDS:      PROVED",
            "RANK_ONE_NEAR_SEMISTABILITY_IMPLIES_ALL_EXTERIORS:      PROVED",
            "JET_THETA_TO_DISCRETE_GAUSSIAN_LOCAL_CLT:               EXACT",
            "JET_LOCAL_CLT_MINOR_ARC_BOUND:                          OPEN",
            "PRIMITIVE_EXTERIOR_INEQUALITY_P:                        REDUCED_TO_RANK_ONE",
            "SCHANUEL_PROVED:                                        FALSE",
        ),
    )
    require(
        "T4-CAPACITY-TAIL-TRANSFER-C2-C3-AUDIT.md",
        (
            "REAL_DPP_TOTAL_MASS_IDENTITY:                       PROVED",
            "DPP_EXISTENCE_IMPLIES_EVERY_PRIMITIVE_Y:            FALSE",
            "FULL_DUAL_THETA_DOMINATES_ALL_QUOTIENT_THETAS:      PROVED",
            "STRUCTURED_FOURIER_MINOR_ARC_ESTIMATE:               OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-LITERAL-JET-WRAPPED-ENERGY-INVERSE-AUDIT.md",
        (
            "EXACT_WRAPPED_INVERSE_BELOW_LAMBDA1_SQUARED:        PROVED",
            "WRAPPED_INVERSE_AT_ACTIVE_SIGMA_SCALE:              EQUIVALENT_TO_RANK_ONE_NEAR_SEMISTABILITY",
            "ACTIVE_WRAPPED_ENERGY_INVERSE_THEOREM:              OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )
    require(
        "T4-SMITH-FOURIER-MAJOR-MINOR-ARC-AUDIT.md",
        (
            "TRUE_PERIOD_LATTICE_EQUALS_H_DUAL:                   PROVED",
            "SECONDARY_CENTERS_INDEXED_BY_L_DUAL_MOD_L:           PROVED",
            "SMITH_FACTOR_CONTROLS_SECONDARY_FLOORS:              FALSE",
            "ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                  OPEN",
            "SCHANUEL_PROVED:                                      FALSE",
        ),
    )
    require(
        "T4-DIRECT-RANKONE-DIOPHANTINE-BARRIER-AUDIT.md",
        (
            "DIRECT_DIOPHANTINE_ENERGY_IDENTITY:                 PROVED",
            "RATIONAL_KERNEL_BASIS_NORM_CRITERION:               PROVED",
            "FALLING_FACTORIAL_CLEARING_IS_SUBCRITICAL:          FALSE",
            "ACTIVE_RANK_ONE_NEAR_SEMISTABILITY:                 OPEN",
            "SCHANUEL_PROVED:                                    FALSE",
        ),
    )

    singlelevel_incidence_check.main()
    jet_bockstein_recurrence_check.main()
    langlands_arithmetic_geometry_check.main()
    stirling_last_minimum_check.main()
    bost_slope_jet_check.main()
    condensed_solid_check.main()
    valuated_matroid_slope_check.main()
    profile_packet_check.main()
    minimum_basis_packet_check.main()
    actual_jet_tau_check.main()
    stepanov_chebyshev_check.main()
    profile_bockstein_closure_check.main()
    bost_hn_stepanov_check.main()
    adapted_hn_flag_check.main()
    theta_equilibrium_check.main()
    theta_prefix_nogo_check.main()
    theta_prefix_composition_check.main()
    harmonic_automorphic_check.main()
    su2_boundary_check.main()
    stationary_2primary_check.main()
    redundancy_threshold_check.main()
    sobolev_symbol_check.main()
    sobolev_boundary_check.main()
    exterior_recurrence_check.main()
    operator_capacity_check.main()
    frontier_geometry_check.main()
    quotient_theta_check.main()
    capacity_tail_check.main()
    wrapped_inverse_check.main()
    smith_arcs_check.main()
    rankone_barrier_check.main()
    local_packet_span_check.main()
    redundant_frame_check.main()
    forney_code_check.main()
    matrix_channel_check.main()
    minimal_forney_covolume_check.main()
    missing_inequality_classification_check.main()
    special_breaker_nogo_check.main()
    multiwindow_observability_check.main()
    threefold_diagonal_check.main()
    transverse_breaker_check.main()
    canonical_shell_check.main()
    second_bockstein_fan_check.main()
    spencer_normal_coupler_check.main()
    shell_dual_escape_check.main()
    higher_bockstein_fan_check.main()
    spencer_active_height_check.main()
    frontier_tool_routing_check.main()
    external_escape_check.main()
    spencer_unit_gain_check.main()
    h3_staircase_check.main()
    matrix_spencer_primorial_check.main()
    h3_newton_log_check.main()
    matrix_spencer_content_check.main()
    raw_jet_primorial_check.main()
    ordinary_threshold_check.main()
    h3_seed_shift_check.main()
    alternative_owner_check.main()
    exponential_seed_content_check.main()
    primorial_hierarchy_check.main()
    codimensional_consumer_check.main()
    all_s_content_check.main()
    multilevel_wronskian_check.main()
    small_prime_confluent_check.main()
    full_frontier_check.main()
    marked_incidence_check.main()
    staircase_covolume_check.main()
    p2_residue_lift_check.main()
    variable_bockstein_check.main()
    dyadic_sobolev_check.main()
    fitting_bockstein_check.main()
    half_quadratic_primitive_check.main()
    dyadic_q2_false_check.main()
    finite_height_crt_check.main()
    linear_multiauxiliary_check.main()
    cutoff_free_primorial_check.main()
    endpoint_height_barrier_check.main()

    for q in (2, 3):
        for B in range(1, 8):
            assert determinant(B, q) == product_candidate(B, q)

    ledger = (ROOT / "SCHANUEL-PARALLEL-RESEARCH-GATE-LEDGER-2026-11-26.md").read_text(
        encoding="utf-8"
    )
    assert "CONJECTURED PRODUCT" in ledger
    assert "CRC-1 / Gate I / Schanuel" in ledger
    assert "not yet sufficient to claim Schanuel" in ledger
    assert "CertifiedStableSampling" in ledger
    assert "ord_(q=1) K_B(q)=B(B^2-1)/3" in ledger
    assert "Q_n/P_n=r_n W_n^(-1)e_last" in ledger
    assert "Q_n/P_n=polynomial+c_n(lambda I-A_n)^(-1)b_n" in ledger
    assert "det L_n=2^(-n)det(V)^3 det(C)^2 det(E)" in ledger
    assert "row surplus `7/50`" in ledger
    assert "MatrixHermiteMZ(y_*)" in ledger
    assert "t0+t1-s0=13/25" in ledger
    assert "s0<u<(1+t0+t1)/2<t0+t1" in ledger
    assert "r+2h+w+d=0" in ledger
    assert "defect `3epsilon/4`" in ledger
    assert "exp((h+t)(z+m y_*))" in ledger
    assert "exceeds `u` by `7epsilon/8`" in ledger
    assert "matrix-valued Christoffel" in ledger
    assert "v_43(det D_13)=e=1" in ledger
    assert "det F_3=-2d^3 !=0 (mod p)" in ledger
    assert "kernel-to-cokernel effective map" in ledger
    assert "rank Phi_8=7" in ledger
    assert "termination of the successive filtered Schur maps" in ledger
    assert "`TwoPrimaryPrimitiveContent` equality" in ledger
    assert "`BinaryDoubleHasseStrictness(n)`" in ledger
    assert "minimum `117`" in ledger and "order `119`" in ledger
    assert "`ExpandedBoundaryClosure(e)`" in ledger
    assert "twenty-state window does not close" in ledger
    assert "All 84" in ledger
    assert "first complete stable-looking residue cycle" in ledger
    assert "independent held-out cycle `r=15,16,17,18`" in ledger
    assert "coefficient-bearing four-step finite-width transfer identity" in ledger
    assert "`m_57,m_58>0`" in ledger
    assert "G_B=det(P_B P_B^T)=sum_(i<j) p_ij(B)^2" in ledger
    assert "positive real zero" in ledger
    assert "exceeding `u` by `5epsilon/8`" in ledger
    assert "sigma_min(U_d(M))<=M^(-(d-1))" in ledger
    assert "`rho_Q=0`" in ledger
    assert "sech^2(a(theta+2pi m))" in ledger
    assert "highest confluent divided-difference functional" in ledger
    assert "full Roy lattice is impossible on every ray inheriting Roy smallness" in ledger
    assert "E_(p,N):Lambda_Roy,N" in ledger
    assert "minimal target `Z --3--> Z` is an all-window theorem" in ledger
    assert "REA_N=min_(E!=0)" in ledger
    assert "finite-cutoff target is `REA_N=o(N^u)`" in ledger
    assert "based map or chain comparison between their lattices" in ledger
    assert "primitive norm at least" in ledger
    assert "exceeding `u` by" in ledger and "`13epsilon/8`" in ledger
    assert "`AdelicResidualLift`" in ledger
    assert "`AnchoredAdelicComparison`" in ledger
    assert "ordinary scalar relation-conditioned rank defect" in ledger
    assert "positive **metric/exterior defect**" in ledger
    assert "complete principal-Borel cellular target is impossible" in ledger
    assert "hidden-lowering" in ledger and "actual-image rank 18" in ledger
    assert "based multilevel lowering complex" in ledger
    assert "graded image ranks `5+8+5`" in ledger
    assert "integral split-kernel interface `SKI`" in ledger
    assert "`log|aD|=o(N^u)`" in ledger
    assert "a=gcd c(ker_Z B)=cont_(r+1)(M)/cont_r(B)" in ledger
    assert "no `18 -> 17` constant-line rank jump" in ledger
    assert "`(Lambda^3 M_*)J=Lambda^2 B_0`" in ledger
    assert "This prototype is not the selected production Roy polynomial" in ledger
    assert "raw ratio `sqrt(1+L^2)`" in ledger
    assert "first literal packet has residual defect zero" in ledger
    assert "ACTUAL-IMAGE INTEGRAL FIRST ARROW" in ledger
    assert "CONTROLLED SIMULTANEOUS ADJACENT LOWERING/SKI" in ledger
    assert "COMMON BULK + SUBCRITICAL PRIMITIVE RETURN" in ledger
    assert "ACTUAL ROY-BOX EXTERIOR/BOREL CHAIN MAP               MISSING FIRST" not in ledger
    assert "HypsAlt common-witness gate" in ledger
    assert "CommonRoyHypsAltLite" in ledger
    assert "COMMONROY ONE-SELECTION CLOSED THRESHOLD LEDGER" in ledger
    assert "Kummer 1-motive label-provider gate" in ledger
    assert "KummerBiextensionLabelPacket" in ledger
    assert "LABELLED KUMMER -> ACTUAL COMMONROY RETURN" in ledger
    assert "RESTRICTED RANK-TEN KUMMER/WALSH LABEL MAP" in ledger
    assert "UNIVERSAL FIXED TEN-MODE KUMMER REALIZATION" in ledger
    assert "A2 internal parity transfer: excess-three refutation" in ledger
    assert "M_2 x_2=q x_2 mod q^4" in ledger
    assert "NEXT PRECISION WITH Gamma=4 EXTERNAL EDGES" in ledger
    assert "Finite CommonRoyHypsAltLite assembly" in ledger
    assert "L1 LABELLED KUMMER/LOGARITHM RETURN" in ledger
    assert "L4 POSITIVE MULTIPLICITY AFTER ALL COSTS" in ledger
    assert "Part VII common assembly prerequisites" in ledger
    assert "CommonRoyResidualWindow" in ledger
    assert "union/intersection before choice" in ledger
    assert "Adaptive Kummer rank and integral lowering boundaries" in ledger
    assert "RANK-ONLY ADAPTIVE COMMONROY WINDOW" in ledger
    assert "DG=GT" in ledger and "DP=PD" in ledger
    assert "Finitely generated field Kummer/height boundary" in ledger
    assert "SELECTED LOGARITHM BRANCH FROM (K,P) ALONE" in ledger
    assert "A2 precision-four all-order coefficient closure" in ledger
    assert "119-STATE PRECISION-FOUR CLOSURE" in ledger
    assert "MINIMAL COEFFICIENT-CLOSED FAMILY" in ledger
    assert "ExpandedBoundaryClosure(4) TRANSITION CLAUSE" in ledger
    assert "PBH FROM THE 133-STATE OPERATOR" in ledger
    assert "T_2x=qx" in ledger
    assert "first returned `H_22` is zero" in ledger
    assert "Descended-lowering multilevel boundary" in ledger
    assert "CURRENT S SUPPLIES MULTILEVEL L4" in ledger
    assert "Branch-framed mixed Hodge boundary" in ledger
    assert "BranchFramedReturnedCertificate" in ledger
    assert "COMPLETE PRINCIPAL-BOREL FIRST ARROW" in ledger
    assert "ACTUAL-IMAGE INTEGRAL FIRST ARROW" in ledger
    assert "Overlattice and complement-metric repair boundary" in ledger
    assert "CURRENT FINITE COMMON-WITNESS METRIC FIELD" in ledger
    assert "Branch-framed Gram consumer sufficiency boundary" in ledger
    assert "BranchFramedCommonRoySeparation" in ledger
    assert "T4 all-window split-kernel and projected common bulk" in ledger
    assert "POINTWISE ALL-WINDOW q>=0 SKI" in ledger
    assert "AFREC EXTERIOR SAME-OBJECT IDENTIFICATION" in ledger
    assert "Selected-Roy/AFREC to T4 same-object boundary" in ledger
    assert "All 22 labelled row deletions retain rank 18" in ledger
    assert "T2/T4 weighted SKI pullback boundary" in ledger
    assert "WeightedSKIAssembly" in ledger
    assert "Linear-prime filtered triangular lowering boundary" in ledger
    assert "[e] in K/K_0" in ledger
    assert "Growing weighted assembly and raw terminal energy" in ledger
    assert "LinearizedExteriorWeightedSKIAssembly" in ledger
    assert "reciprocal height is `O(1)`" in ledger
    assert "A2 precision-six valuation drift" in ledger
    assert "x_(14+4j)^(6)=q^j x_14^(6)" in ledger
    assert "Divided-square Pluecker linearization" in ledger
    assert "Gamma^2 F" in ledger
    assert "Raw-to-actual terminal spectral transfer" in ledger
    assert "9/(2 kappa_N) <= mu_act,N <= 198 kappa_N" in ledger
    assert "Actual finite post-frame Gamma^2 packet" in ledger
    assert "diag(||p_B||^2,I_9)" in ledger
    assert "Weyl--Spencer filtered totalization boundary" in ledger
    assert "lcm(1,...,K+1)" in ledger
    assert "Stochastic derandomization boundary" in ledger
    assert "ExactRationalFrameDerandomization" in ledger
    assert "OddMinimalPathProvider" in ledger
    assert "Multilevel theta simulated-multiplicity theorem" in ledger
    assert "max(G_(p,N)-v_p(c_(p,N)),0) log p" in ledger
    assert "global valuation `9`" in ledger
    assert "Linear-prime simulated-multiplicity packet no-go" in ledger
    assert "arithmetically trivial `0=0`" in ledger
    assert "T4 graded simulated-multiplicity packet and evaluation collapse" in ledger
    assert "[3,3^2,...,3^(q+1)]" in ledger
    assert "A2 first-Bockstein leading-form packet" in ledger
    assert "`5,14,14,18`" in ledger
    assert "T4 multinode Vandermonde return boundary" in ledger
    assert "adj(V)(3V)=3 det(V)I" in ledger
    assert "`rho<3/20`" in ledger
    assert "binary leading coefficient is one for every return" in ledger
    assert "T4 higher-rank consumer inventory" in ledger
    assert "GradedAlternatingRoyConsumer" in ledger
    assert "RH integral prefix return versus T4 interpolation" in ledger
    assert "Z_(v,b) K^[b]=p^P_v(b) K^[b] y_v" in ledger
    assert "T4IntegralPrefixReturnProvider" in ledger
    assert "T4 Newton/divided-power return no-go" in ledger
    assert "H_r=product_(s<r)s!" in ledger
    assert "A2 rational all-n first-Bockstein certificate" in ledger
    assert "ord_q^Q H_n=mu_n=n(n-1)(n-2)/2+n+7" in ledger
    assert "A2 binary remaining-residue all-order certificate" in ledger
    assert "TwoPrimaryPrimitiveContent` is proved for every `n>=3" in ledger
    assert "T4 unramified unit-node provider" in ledger
    assert "v_3(det(3V_tau))=r" in ledger
    assert "UUN conjugate smallness and selected weighted Gram" in ledger
    assert "F(U)=U-3" in ledger
    assert "T4 production-Hasse integral prefix exchange" in ledger
    assert "D_h Phi_q=sum_(i=0)^h J_(h-i) Phi_q A_i M_m^(h-i)" in ledger
    assert "Production-Hasse analytic attachment boundary" in ledger
    assert "partial_U(V-U^2)=-6" in ledger
    assert "T4 to post-frame Gamma-square seven-layer boundary" in ledger
    assert "layer ranks `(4,9,9,13,5,4,1)`" in ledger
    assert "Dual graph-conormal production-Hasse cocycles" in ledger
    assert "H_k=(e_k,-e_kM_f)" in ledger
    assert "FirstInfinitesimalConormalReturn" in ledger
    assert "ActualEndpointGraphConormalArrow` is therefore false" in ledger
    assert "Independent Roy-small columns versus endpoint survival" in ledger
    assert "N^(9/5)-O(N^(17/10+o(1)))" in ledger
    assert "TotalizedRestrictedRoySurvival" in ledger
    assert "Theta/jet-lifted endpoint rank threshold" in ledger
    assert "ActualThetaJetEndpointRank" in ledger
    assert "`rho>1/2`" in ledger
    assert "Principal infinitesimal thickening rank versus return" in ledger
    assert "HigherInfinitesimalConormalReturn" in ledger
    assert "t0+min(t1,rho)=9/5>17/10" in ledger
    assert "operator-Vandermonde block" in ledger
    assert "TotalizedRestrictedRoySurvival" in ledger
    assert "Moving principal Hasse thickening return" in ledger
    assert "MovingInfinitesimalHasseReturn" in ledger
    assert "Synchronized theta parameter backup" in ledger
    assert "narrowest analytic margin is `1/120`" in ledger
    assert "All-cutoff post-frame Pluecker span and fixed-defect obstruction" in ledger
    assert "CONDITIONAL_ON_J_s" in ledger
    assert "J_s:Z p_(5+s)^prim -> r_s(F_T2(B_*))" in ledger
    assert "Moving T2 adjacent-residual type and height boundary" in ledger
    assert "12/5>u=27/20" in ledger
    assert "fails as typed" in ledger
    assert "Literal q_T4 first-jet totalization obstruction" in ledger
    assert "IMPOSSIBLE_FOR_R_AT_LEAST_3" in ledger
    assert "Same-object cross-cutoff rank-two obstruction" in ledger
    assert "RankTwoDefectCorrectionRealization" in ledger
    assert "Monic moving Roy-Hasse flag" in ledger
    assert "TotalizedMonicMovingRoyFlag" in ledger
    assert "Principal anisotropic thickening content budget" in ledger
    assert "2rho=33/25<u=27/20" in ledger
    assert "margin `3/100`" in ledger
    assert "`x/m+m^2` yields only a `2/3`-type balance" in ledger
    assert "linear transition height" in ledger
    assert "`P^TQ=tau I`" in ledger
    assert "canonical duality is not the high-rank consumer" in ledger
    assert "`Z^6 --D_Q--> Z^6`" in ledger
    assert "every local Bockstein" in ledger
    assert "geometric resonant rank-two fiber" in ledger
    assert "strict product-formula advantage" in ledger
    assert "`Omega(r^2 log^4 r)`" in ledger
    assert "frame-change heights paid" in ledger
    assert "controlled integral shear/Grassmannian selection theorem" in ledger
    assert "period defect is branch invariant" in ledger
    assert "Radial preconditioning remains available" in ledger
    assert "differ by index `p^3`" in ledger
    assert "exact `r`-channel Hadamard family" in ledger
    assert "All 364 coordinate and elementary one-shear planes" in ledger
    assert "support and Plucker decomposability" in ledger
    assert "projector and inverse have denominator `r`" in ledger
    assert "two-label polylog supplier" in ledger
    assert "only remaining hypothesis is all-`B` central" in ledger
    assert "inverse different instead" in ledger
    assert "Heisenberg Chevalley--Eilenberg complex" in ledger
    assert "kappa=q X*Y*+v X*Z*" in ledger
    assert "first arithmetic toy model here" in ledger
    assert "Heisenberg-Galois terminal rank loss" in ledger
    assert "kernel has rank `d^2-d`" in ledger
    assert "denominators 5 and 7" in ledger
    assert "Punctured-line geometrization" in ledger
    assert "wedge determinant one" in ledger
    assert "Coleman path with log/dilog corrections" in ledger
    assert "Triangular Frobenius Smith stability" in ledger
    assert "exact Smith profile" in ledger
    assert "hypothesis is sharp" in ledger
    assert "Joint label-kappa terminal" in ledger
    assert "different covolume `|D_K|^3`" in ledger
    assert "T2 two-adic central-unit frontier" in ledger
    assert "cannot be used circularly" in ledger
    assert "Good-prime integral path and Smith closure" in ledger
    assert "Smith factors `(1,p,p,p^2)`" in ledger
    assert "p-adic dilogarithm values are unnecessary" in ledger
    assert "Same-owner strict terminal no-go" in ledger
    assert "normalized square `13/37`" in ledger
    assert "depth-preserving linear same-owner stacks" in ledger
    assert "Nonlinear terminal design boundary" in ledger
    assert "Motivic cobracket nonvanishing is not" in ledger
    assert "No nonlinear certificate currently" in ledger
    assert "Fraction-free multilevel T2 state" in ledger
    assert "five consecutive" in ledger and "linear observability" in ledger
    assert "Weight-two regulator boundary" in ledger
    assert "first positive Borel rank" in ledger
    assert "Exact weight-three owner inventory" in ledger
    assert "a unimodular\npair" in ledger
    assert "Weight-three standard-terminal no-go" in ledger
    assert "`3/7<1`" in ledger
    assert "independently normalized positive height" in ledger
    assert "TwoLift64 graph-carry reduction" in ledger
    assert "two congruences modulo 32" in ledger
    assert "fixed-modulus state without a carry counter is impossible" in ledger
    assert "Real-regulator and height-pairing no-go" in ledger
    assert "Every nonzero real linear combination" in ledger
    assert "`0.0458967148...<1`" in ledger
    assert "lambda_min(c^T q3 c)>C3^2" in ledger
    assert "Minimal six-term circuit attachment" in ledger
    assert "comparison matrix `I_2`" in ledger
    assert "Certified six-term coefficient curvature" in ledger
    assert "rational series truncations with explicit tails" in ledger
    assert "Higher-normal-function replacement boundary" in ledger
    assert "extension kernel\n`H^2(V)(3)` of weight `-4`" in ledger
    assert "CDT character and intermediate-trace no-go" in ledger
    assert "Rational characters have full nonzero support" in ledger
    assert "Actual-orbit nonlinear carry and projected precision" in ledger
    assert "nonzero quadratic carry ANF term" in ledger
    assert "`ProjectedCarry128`" in ledger
    assert "`nu(17)=12`" in ledger
    assert "Direct Mahler height slope gate" in ledger
    assert "`H/16 <= M <= 6H`" in ledger
    assert "normalized slopes are identical" in ledger
    assert "Euler divided-power jet repair" in ledger
    assert "Growing radical fields are therefore unnecessary" in ledger
    assert "integral Gauss--Manin and boundary return" in ledger
    assert "Jensen boundary weight-drop lint" in ledger
    assert "`m3(P)=m2(Q)` exactly" in ledger
    assert "tame residue of the coordinate symbol" in ledger
    assert "Twist-dual and Levi-form boundary" in ledger
    assert "zero Levi form" in ledger
    assert "Interior-tempered six-term replacement" in ledger
    assert "optimal index seven" in ledger
    assert "`3*11*13*1249*16844371`" in ledger
    assert "Interior toric Hodge owner" in ledger
    assert "`h*=(1,2,2,2)`" in ledger
    assert "ProjectedCarry128 ambient no-go" in ledger
    assert "complete graph modulo 128 does not" in ledger
    assert "rank four and costs two 2-adic bits" in ledger
    assert "Interior Gauss--Manin integral return" in ledger
    assert "transverse ordinary toric nodes" in ledger
    assert "termwise `Z[1/2]`" in ledger
    assert "zero vanishing-cycle pairing" in ledger
    assert "Coordinate-symbol auxiliary-node cancellation" in ledger
    assert "`partial_E{X,Y,Z}=0` integrally" in ledger
    assert "full Gauss--Manin vanishing monodromy is still nonzero" in ledger
    assert "second\nindependent motivic class has not been supplied" in ledger
    assert "Log-syntomic integral-return specification" in ledger
    assert "Hyodo--Kato `(phi,N)` module" in ledger
    assert "all-place integral return is\nstill open" in ledger
    assert "`A=8` target and sign optimization" in ledger
    assert "factor about `10425`" in ledger
    assert "`sqrt(det H)/7=4.30321e-4<1`" in ledger
    assert "optimized discriminant is\n`3^2*97180927`" in ledger
    assert "separate `A=8` local semistable and symbol audit" in ledger
    assert "Elementary second-motivic-class no-go" in ledger
    assert "integer determinant multiple of\n`{X,Y,Z}`" in ledger
    assert "injectively by contraction with the four facet normals" in ledger
    assert "full motivic group has not been computed" in ledger
    assert "Optimized-fiber node and symbol audit" in ledger
    assert "discriminant intersection multiplicity two" in ledger
    assert "`partial_E{X,Y,Z}=0` on every exceptional divisor" in ledger
    assert "integral\nHyodo--Kato/syntomic realization" in ledger
    assert "Doran--Kerr transfer boundary" in ledger
    assert "nonpalindromic\n`h*=(1,2,2,2)`" in ledger
    assert "produces only the coordinate class already present" in ledger
    assert "Prime-three strict semistable local model" in ledger
    assert "`uv+alpha*w^2+9*epsilon=0`" in ledger
    assert "double contact has `T0^2=1` and local `N=0`" in ledger
    assert "global integral return remains open" in ledger
    assert "Term-ratio GKZ/polylog no-go" in ledger
    assert "All 435 exact\npairwise incidence tests" in ledger
    assert "30-dimensional `B3` image" in ledger
    assert "full motivic group\nremain open" in ledger
    assert "Actual cap-orbit projected-carry audit" in ledger
    assert "Smith spreads `324,534,751`" in ledger
    assert "graph\ndifference has full rank four" in ledger
    assert "`ActualOrbitProjectedCarry128` and `GraphCarry64` remain open" in ledger
    assert "Optimized Mahler Levi separation" in ledger
    assert "full\nreal Hessian is `diag(H,-H)`" in ledger
    assert "different all-place object" in ledger
    assert "Prime-three integral weight-spectral block" in ledger
    assert "syntomic\nmatrix is the unit `[10]`" in ledger
    assert "inclusion is `[3]` with cokernel `F_3`" in ledger
    assert "full prismatic Nygaard matrix" in ledger
    assert "Coordinate-symbol mod-three differential obstruction" in ledger
    assert "zero in\n`K_3^M/3`" in ledger
    assert "a Bockstein can be invisible to\n`dlog`" in ledger
    assert "Actual moving-flag lift obstruction" in ledger
    assert "four modulo-32 lifts differ" in ledger
    assert "first inverse-direction\nclosure also remains full rank four" in ledger
    assert "Coordinate-symbol Nygaard saturation" in ledger
    assert "triple cup product directly in `N^{>=3}`" in ledger
    assert "mod-nine lift" in ledger
    assert "not global primitivity" in ledger
    assert "Boolean partial-sum Bloch no-go" in ledger
    assert "`2195+505=2700`" in ledger
    assert "increase the order of vanishing along an existing\ndirection" in ledger
    assert "Coordinate normal-function rank two" in ledger
    assert "matrix is `diag(8,3)`, with determinant 24" in ledger
    assert "second unrelated fiber class is not logically required" in ledger
    assert "integral\nself-dual height" in ledger
    assert "Rank-two top symmetric theta layer" in ledger
    assert "Smith factors `(1,168,...,168^h)`" in ledger
    assert "below `27/20` by `3/100`" in ledger
    assert "Relative blow-up second-class no-go" in ledger
    assert "`X=8/81,8/27`" in ledger
    assert "mixed blow-up cycle with nonzero\npushforward" in ledger
    assert "Degree-seven quotient and full H2 owner" in ledger
    assert "`pg=2,q=0,c2=36,K^2=0,h11=30,b2=34`" in ledger
    assert "graded ranks `(1,34,34,1)`" in ledger
    assert "Elliptic K2 factor of the coordinate class" in ledger
    assert "fibers `I_21+IV*+7I_1`" in ledger
    assert "`eta cup {t}=147{x,y,z}`" in ledger
    assert "explicit elliptic `K2` owner" in ledger
    assert "Elliptic Eisenstein modular owner" in ledger
    assert "universal level-three Tate form" in ledger
    assert "regulator component `27D_E(P)`" in ledger
    assert "zero Neron--Tate height" in ledger
    assert "positive biextension height" in ledger
    assert "Non-Boolean GKZ box no-go" in ledger
    assert "normalized 30-letter complex" in ledger
    assert "signed 84-letter\nhull has five formal survivors" in ledger
    assert "all eight horizontal residue fields\nare totally real" in ledger
    assert "no second actual class or regulator direction" in ledger
    assert "Elliptic K2 self-dual realization type" in ledger
    assert "extension by `H^1(E)(2)`" in ledger
    assert "graded ranks are\n`(1,2,1)`" in ledger
    assert "classical weight-minus-one curvature\nformula does not apply directly" in ledger
    assert "Eta vertical-boundary split" in ledger
    assert "boundary has winding `+/-7`" in ledger
    assert "odd level-three Eisenstein boundary is injective" in ledger
    assert "admissible logarithmic normal function" in ledger
    assert "seven simple `I_1` fibers the boundary is zero" in ledger
    assert "zero boundary over `Z[1/2]`" in ledger
    assert "Eisenstein height Gram no-go" in ledger
    assert "coefficient Gram of rank at most one" in ledger
    assert "first\nheight in the 2026 higher-cycle construction is identically zero" in ledger
    assert "new all-place height" in ledger
    assert "Hodge--Deligne integrated-Gram boundary" in ledger
    assert "fixed `O(1)` on the\nmarked `t`-line" in ledger
    assert "Hodge-line self-pairing instead\nhas zero curvature square" in ledger
    assert "algebraic Hodge line is the fixed `O_P1(3)`" in ledger
    assert "naive\n`P2` coefficient compactification gives `O_P2(1)`" in ledger
    assert "canonical resolved degree open" in ledger
    assert "only linear in logarithmic coefficient height" in ledger
    assert "I21 coordinate/base correction no-go" in ledger
    assert "exact solution\n`kappa=s eta+beta`" in ledger
    assert "nonzero\nrank-two cup derivative unless `s=0`" in ledger
    assert "zero component-coordinate winding" in ledger
    assert "genuine higher-level torsion" in ledger
    assert "Same-eta top symmetric theta owner" in ledger
    assert "top derivative `h! Sym^h(D)`" in ledger
    assert "actual eta normal function produces the audited top matrix" in ledger
    assert "natural lattice is `TSym^h`" in ledger
    assert "index `product_i binom(h,i)`" in ledger
    assert "logarithm `h^2/2+O(h log h)`" in ledger
    assert "not powers of `eta`" in ledger
    assert "literal Common--Roy attachment" in ledger
    assert "Universal level-three cuspidal correction no-go" in ledger
    assert "weight-three valence budget is one" in ledger
    assert "full `K2` on the original `t`-surface remains open" in ledger
    assert "TSym perfect-dual consumer and scalar-rank boundary" in ledger
    assert "comparison index is one" in ledger
    assert "I21 logarithmic-height no-go" in ledger
    assert "graph\nnumbers `7/3`" in ledger and "`14/3`" in ledger
    assert "zero `2x2`\ncoefficient Hessian" in ledger
    assert "TSym-to-production Hasse vector bridge" in ledger
    assert "unimodular with inverse given by translation by\n`-3`" in ledger
    assert "rank `h+1` and unchanged Smith" in ledger
    assert "Reduced-relation Hasse totalization no-go" in ledger
    assert "left kernel is\nexactly the primitive constant row" in ledger
    assert "rational free `H_0` rank two" in ledger
    assert "depth-growing nonreduced/Rees endpoint" in ledger
    assert "descended free\nrank `min(nu,h+1)`" in ledger
    assert "exactly when `nu>=h+1`" in ledger
    assert "Same-polynomial Roy Wronskian" in ledger
    assert "`(product j!)q(z0)^(h+1)`" in ledger
    assert "rank-one scalar endpoint has zero" in ledger
    assert "Degree-seven trace-zero boundary no-go" in ledger
    assert "trivial deck group and `S_7`" in ledger
    assert "`delta=-eta+beta_par`" in ledger
    assert "Synchronized depth on the unchanged Roy tuple" in ledger
    assert "Taking `rho=t1=3/5`" in ledger
    assert "below `27/20` by `3/20`" in ledger
    assert "Synchronized corrected raw-to-Rees augmentation" in ledger
    assert "primitive rank-`H` integral" in ledger
    assert "strict same-polynomial adjacent naturality" in ledger
    assert "canonical reverse truncation `Q_(H+1)->Q_H`" in ledger
    assert "Parabolic K2 mixed-correction no-go" in ledger
    assert "parabolic Hodge numbers are `(2,2,2)`" in ledger
    assert "full rational K2 exact-boundary cancellation is impossible" in ledger
    assert "weight-minus-three all-place height" in ledger
    assert "Wronskian determinant-line descent no-go" in ledger
    assert "Wronskian orientation scales by `c^r`" in ledger
    assert "Common--Roy adjacent generator `a_N` scales by `c`" in ledger
    assert "`delta_r/delta_(r-1)=(r-1)!q(z0)`" in ledger
    assert "based relative determinant-line comparison" in ledger
    assert "Reduced actual four-face comparison no-go" in ledger
    assert "free\n`H_0` rank two independently of `H`" in ledger
    assert "Labelled relative-Rees returned cylinder" in ledger
    assert "`z->(-R_Hz,z)`" in ledger
    assert "forbidden exponent `9/5`" in ledger
    assert "Primitive cofactor Bezout no-go" in ledger
    assert "exceeding `27/20` by `17/20`" in ledger
    assert "Rank-r Cauchy--Binet Hasse selector" in ledger
    assert "`C P_ker(B) C^T`" in ledger
    assert "TSym Hodge and Tate determinant consumer" in ledger
    assert "`Z(3h(h+1)/2)`" in ledger
    assert "Kato weight-three height and exact I21 norm" in ledger
    assert "`21*7^2=1029`" in ledger
    assert "Pointwise adelic determinant reduction" in ledger
    assert "same\nnonzero rational section" in ledger
    assert "Rank-one covolume boundary" in ledger
    assert "preferred route keeps\nthe full rank-`h+1` exterior" in ledger
    assert "Actual rank-r relative-Rees Schur--Hasse bridge" in ledger
    assert "`B=D^T=[-R^T,I]`" in ledger
    assert "`C=[L,LR]`" in ledger
    assert "C P_ker(B) C^T=I_H+(LR)(LR)^T>=I_H" in ledger
    assert "explicit integer chart whose determinant equals this Gram" in ledger
    assert "divided-row integral comparison proposed at this stage is false" in ledger
    assert "coefficient of `f^a`" in ledger
    assert "Ordinary Roy lift and the factorial boundary" in ledger
    assert "universal comparison matrix\nis `diag(1/a!)`" in ledger
    assert "Noncharacteristic local relation chart" in ledger
    assert "`Df_1(xi)=lambda!=0`" in ledger
    assert "`lambda^(H(H-1)/2)`" in ledger
    assert "Same-column Roy--Rees collar Wronskian" in ledger
    assert "=det G_Rees det W" in ledger
    assert "residual coefficient base, not automatically an\ninteger" in ledger
    assert "RH multilevel theta transfer boundary" in ledger
    assert "not literal zero\nmultiplicity of one function" in ledger
    assert "Production/etale normal intertwiner no-go" in ledger
    assert "`P=Z-Z_0` and `P=W-W_0`" in ledger
    assert "`ArithmeticOrbitFactorization`" in ledger
    assert "Orbit-jet TSym replacement" in ledger
    assert "`X^(h-a)Y^a -> e_a`" in ledger
    assert "`TSym^h(C)^T` and Smith list `(1,168,...,168^h)`" in ledger
    assert "Roy/Rees versus TSym Tate determinant type" in ledger
    assert "`A_N=Z[V][Delta_N^-1]`" in ledger
    assert "determinant weight `hH`" in ledger
    assert "Coefficient-base Wronskian to Tate adelic no-go" in ledger
    assert "`log_3(3)=0`" in ledger
    assert "`ord_3(3)=1`" in ledger
    assert "Explicit mixed Kummer owner for the collar period" in ledger
    assert "`U_A=direct_sum_(j<=A)M(3)^(tensor j)`" in ledger
    assert "Kummer pure-Tate orientation no-go" in ledger
    assert "`v_L wedge v_L=0`" in ledger
    assert "p=3 semistable Kummer and growth-cost boundary" in ledger
    assert "exponent `9/5`, exceeding `27/20`" in ledger
    assert "`N_3N_t^2(u tensor e_0)=147 v tensor a`" in ledger
    assert "Symmetric Kummer pure-Tate closure no-go" in ledger
    assert "`Q[tau,tau^-1,L]^Ga=Q[tau,tau^-1]`" in ledger
    assert "Mixed Kummer matrix-coefficient adelic lower-bound boundary" in ledger
    assert "`FramedKummerRoyCoefficientInequality`" in ledger
    assert "uniform two-log form contains the target algebraic independence" in ledger
    assert "Roy-jet rational coefficient extraction no-go" in ledger
    assert "`J_K[k;(r,j)]=3^j(k)_rj^(k-r)`" in ledger
    assert "sharp depth\n`(A+1)(B+1)-1`" in ledger
    assert "height have exponent `9/5`" in ledger
    assert "Complete Kummer orbit derivative determinant boundary" in ledger
    assert "`d(B+1)+deg T_(d,B)`" in ledger
    assert "Log-three polynomial transcendence-measure boundary" in ledger
    assert "cost is `21/5` while the negative scale is `39/20`" in ledger
    assert "Two-direction theta rational-closure target" in ledger
    assert "`MultilevelThetaTransverseJetSupplier`" in ledger
    assert "Euler exponent `1/10`, versus the required\n`3/5`" in ledger
    assert "BHKKS ell-two counting special-case boundary" in ledger
    assert "`k=1<sqrt(5)-1`" in ledger
    assert "disc exponent `12/5`, above\nthe full node exponent `33/25`" in ledger
    assert "Euler-packet supplier exhaustion" in ledger
    assert "`EulerThetaVectorSupplier`" in ledger
    assert "Sparse W-mode block-exterior no-go" in ledger
    assert "loss `17/10`" in ledger
    assert "`c+h<1/10`" in ledger
    assert "Multiderivation Euler divided-power supplier boundary" in ledger
    assert "`D^k binom(E,b)` still has rank `(K+1)(H+1)`" in ledger
    assert "Euler-theta vector Minkowski no-go" in ledger
    assert "only `v<11/10`, short of `27/20` by `1/4`" in ledger
    assert "effective-rank exponent below `1/10`" in ledger
    assert "OpenAI tensor Euclidean supplier boundary" in ledger
    assert "invariant under nonzero local scalar" in ledger
    assert "`W(S)log_2(B+1)` shared-label law" in ledger
    assert "Fixed-relation quotient observability boundary" in ledger
    assert "rank\n`Theta_G(A(B+1))`" in ledger
    assert "first `K` tangent jets vanish but whose Euler\nvalue is one" in ledger
    assert "Complex-time D-flow Euler recovery boundary" in ledger
    assert "`i(theta+2 pi l)`" in ledger
    assert "confluent order `(A+1)(B+1)`" in ledger
    assert "Fixed-relation second-derivation boundary" in ledger
    assert "acts as `lambda D`" in ledger
    assert "difference is `lambda E`" in ledger
    assert "Random Gaussian Euler-rank boundary" in ledger
    assert "Gaussian width squared `Theta(B)`" in ledger
    assert "`kappa<1/10`" in ledger and "`kappa>1/2`" in ledger
    assert "Periodic D-flow full-parameter no-go" in ledger
    assert "`r+h+w+a+q=0`" in ledger and "`r+h+w+c=0`" in ledger
    assert "uniformly forces `s1<t0`" in ledger
    assert "Complex-time radius--rank--height uncertainty" in ledger
    assert "`pi A+O(1)`" in ledger
    assert "`A(B+1)<=3mK+4B rho`" in ledger
    assert "Arithmetic period-cell observability candidate" in ledger
    assert "one-log value over `Q(zeta_M)`" in ledger
    assert "`ArithmeticPeriodCellObservability`" in ledger
    assert "Kummer period-cell prefix-observability boundary" in ledger
    assert "`tau^(A(A+1)/2) product k!`" in ledger
    assert "full\nexterior cost has exponent `12/5`" in ledger
    assert "Integer branch-lattice near-kernel" in ledger
    assert "negative exponent `77/50`" in ledger
    assert "above `k!pi^k`" in ledger
    assert "Two-period and one-log measure boundary" in ledger
    assert "fixed central measure costs exponent `18/5`" in ledger
    assert "cyclotomic-norm reduction costs `27/5`" in ledger
    assert "Actual Roy short-space Fourier branch escape" in ledger
    assert "above `k!pi^k`" in ledger
    assert "`FALSE_AS_STATED`" in ledger
    assert "costs at least\n`N^u-o(N^u)`" in ledger
    assert "Cyclotomic vector one-log adelic-slope boundary" in ledger
    assert "vector ceiling only\n`11/10<27/20`" in ledger
    assert "normalized weight `2/d`" in ledger
    assert "Multiauxiliary phase cyclotomic-norm contradiction" in ledger
    assert "`delta+c>u`" in ledger and "`delta+c<u`" in ledger
    assert "Phase-cell Hankel and DFT analytic boundary" in ledger
    assert "phase-count exponent\nat least `57/50`" in ledger
    assert "`Omega(AB log(A/r))`" in ledger
    assert "`ArithmeticRestrictedPhaseCellFrame`" in ledger
    assert "Origin Hermite--Pade period-return boundary" in ledger
    assert "every `rho<3/4`" in ledger
    assert "Exact specialization Smith index" in ledger
    assert "|c-1|^T Delta_(A,B-1,T)/Delta_(A,B,T)" in ledger
    assert "Highest-Smith same-vector obstruction" in ledger
    assert "Smith factors are `(6,1680)`" in ledger
    assert "maximal Smith factors `8,8192`" in ledger
    assert "content remains exactly `2` for every odd `c`" in ledger
    assert "`SimultaneousPeriodicSmithTransversality`" in ledger
    assert "Growing-level top-Smith rank-one boundary" in ledger
    assert "`4` versus top factor `1536`" in ledger
    assert "common-kernel rank at least" in ledger
    assert "leave rank `15`" in ledger
    assert "contain `67/2` and `-115/8`" in ledger
    assert "Top-Smith short-body escape barrier" in ledger
    assert "all real Roy grid levels miss by `26/25`" in ledger
    assert "escape minimum is `d/2`" in ledger
    assert "`TopSmithShortBodyEscape`" in ledger
    assert "CommonRoy multilevel period-return frame boundary" in ledger
    assert "return index has the loss sign" in ledger
    assert "pays that index back" in ledger
    assert "`Theta((A+1)B^3)`" in ledger
    assert "condition number above `2500`" in ledger
    assert "`CommonRoyThetaTowerFrame` remains unconstructed" in ledger
    assert "Smith-quotient Poisson counting boundary" in ledger
    assert "`u+2s1=267/100<270/100=2u`" in ledger
    assert "fails by log exponent `3/100`" in ledger
    assert "`SmithFourierTransversality`" in ledger
    assert "`SmithGaussianEscape`" in ledger
    assert "Top-Smith dual-transference polar boundary" in ledger
    assert "quantity is `delta_quot` over `Gamma*\\Lambda*`" in ledger
    assert "`QuotientConormalSubcriticality`" in ledger
    assert "Period-return metric and operator-scaling boundary" in ledger
    assert "`(1,1/100000,1/292)`" in ledger
    assert "condition number below `40`" in ledger
    assert "`LabelCompatiblePeriodScaling`" in ledger
    assert "Metric--Poisson quotient invariance" in ledger
    assert "Fourier and covolume\nJacobians cancel" in ledger
    assert "`LabelCompatibleQuotientConormalFrame`" in ledger
    assert "conormal cost `N^u-o(N^u)`" in ledger
    assert "Origin period packet versus geometric Smith levels" in ledger
    assert "single owner `R_1(K)`" in ledger
    assert "replacing `s1` by `3/4`" in ledger
    assert "`ImaginaryRealReturnCorrelation`" in ledger
    assert "Multilevel top-Smith Fourier-cancellation boundary" in ledger
    assert "separately declared as `g_c mod m_c`" in ledger
    assert "squared cosine above `99/100`" in ledger
    assert "rank-15 exact kernel" in ledger
    assert "`SignedActualBodySmithFourierCancellation`" in ledger
    assert "Label-compatible power-weight scaling boundary" in ledger
    assert "`lambda_(3^n)=3^(-2n(B-1))`" in ledger
    assert "projective height exponent is `63/50<27/20`" in ledger
    assert "`(A+1)(B-1)log 3 floor(L^2/4)`" in ledger
    assert "`ProjectivePowerWeightedFrame`" in ledger
    assert "`OncePaidPowerWeightDeterminantLine`" in ledger
    assert "Stable return Smith-spectrum concentration" in ledger
    assert "`D_max>=2^(T-A floor(log_2(T-1)))=2^(T-o(T))`" in ledger
    assert "product of all non-top\nfactors is at most `2^(A floor(log_2(T-1)))`" in ledger
    assert "`StableTopConormalCompression`" in ledger
    assert "Stable top-conormal short-body survival boundary" in ledger
    assert "family `P=(W-3)Q`" in ledger
    assert "ideal\ncodimension has exponent only `6/5<17/10`" in ledger
    assert "`StableTopConormalShortBodySurvival`" in ledger
    assert "`PrimitiveSourceResidueSurvival`" in ledger
    assert "Growing-level conormal-compression boundary" in ledger
    assert "`log m_n=Tn log3-o(Tn)`" in ledger
    assert "exponent `A/(A+1)->1`" in ledger
    assert "ratio height `exp(o(Tn/A))`" in ledger
    assert "`GrowingAdelicLogApproximation`" in ledger
    assert "obstruction is now proved directly" in ledger
    assert "log H(P/Q)>=(1/2-o(1))Tn log3" in ledger
    assert "Stable top-conormal affine-slice boundary" in ledger
    assert "`AffineConormalRoySelection(N)`" in ledger
    assert "active exponents are `11/5<27/10`" in ledger
    assert "Projective power-weighted growing-frame reduction" in ledger
    assert "`TwoLevelHNFProjectorCoercivity`" in ledger
    assert "`UniformPowerWeightedUpper`" in ledger
    assert "`beta_B=max(1,B-1)`" in ledger
    assert "exact `1+c^2` direction" in ledger
    assert "The separate\n`UniformPowerWeightedUpper` is now proved" in ledger
    assert "`TwoNodeConfluentChristoffelRatio`" in ledger
    assert "direct top-factor Bezout" in ledger

    # Execute the two new exact bounded checkers inside the master regression.
    pade_check.check_contact_and_denominators()
    pade_check.check_consecutive_nonvanishing()
    pade_check.check_actual_growing_rows_against_pade()
    pade_check.check_active_exponent_ledger()
    affine_A, affine_B, affine_T, affine_kernel = affine_check.exact_source_read()
    affine_check.ideal_codimension(affine_A, affine_B, affine_T, affine_kernel)
    affine_check.farkas_polar_identity()
    affine_check.active_ledger()
    affine_check.report_contract()
    christoffel_check.check_hnf_convention_and_path_bound()
    christoffel_check.check_operator_bound()
    christoffel_check.check_christoffel_ratio()
    christoffel_check.check_hermite_vandermonde_interpretation()
    christoffel_check.check_coprime_bezout_cost()
    christoffel_check.check_report_contract()
    residue_check.check_kernel_and_leading_orders()
    residue_check.check_projector_and_return_gram_invariance()
    residue_check.check_report_contract()
    recurrence_check.check_residue_basis_and_exact_pairing()
    recurrence_check.check_fraction_free_projector_recurrence()
    recurrence_check.check_hnf_transition_and_normalized_recurrence()
    recurrence_check.check_no_literal_top_factor_divisibility()
    recurrence_check.check_scalar_christoffel_ratio_recurrence()
    recurrence_check.check_naive_total_positivity_fails()
    recurrence_check.check_determinant_telescope_and_denominator_data()
    recurrence_check.check_hnf_transition_norm_and_common_content_factor()
    recurrence_check.check_finite_hermite_characteristic_increment()
    recurrence_check.check_report_contract()
    origin_content_check.check_prefix_compatible_newton_basis()
    origin_content_check.check_large_prime_formula_and_compact_scan()
    origin_content_check.check_selected_valuation_formula_directly()
    origin_content_check.check_report_contract()
    smallprime_content_check.check_finite_difference_endpoint_block()
    smallprime_content_check.check_padic_taylor_boundary_filtration()
    smallprime_content_check.check_characteristic_increment_scan()
    smallprime_content_check.check_half_rank_prefix_scan()
    smallprime_content_check.check_stability_does_not_extend_indefinitely()
    smallprime_content_check.check_false_initial_derivative_load_formula()
    smallprime_content_check.check_threshold_counterexample()
    smallprime_content_check.check_report_contract()
    smallprime_counterexample_check.check_product_polynomial_certificate()
    smallprime_counterexample_check.check_exact_smith_and_increment()
    smallprime_counterexample_check.check_report_contract()
    fullreturn_check.check_exact_small_model()
    fullreturn_check.check_common_return_kernel_dimension()
    fullreturn_check.check_active_exponents()
    fullreturn_check.check_report_contract()
    derivative_check.check_retained_divisibility()
    derivative_check.check_rows_are_genuine_and_full_in_samples()
    derivative_check.check_single_boundary_defect()
    derivative_check.check_generic_determinant_coefficient()
    derivative_check.check_determinant_descent()
    derivative_check.check_level_degree_and_grid_budget()
    derivative_check.check_active_exponents()
    derivative_check.check_report_contract()
    prime_product_check.check_exact_stirling_coefficients()
    prime_product_check.check_factorial_clearing_and_primitivization()
    prime_product_check.check_primitive_height_and_balancing()
    prime_product_check.check_active_ledger()
    prime_product_check.check_report_contract()
    exterior_check.check_factorial_clearing()
    exterior_check.check_exact_quotient_packet()
    exterior_check.check_boundary_split_and_dimension()
    exterior_check.check_exact_theta_boundary_recurrence()
    exterior_check.check_full_packet_content_counterexample()
    exterior_check.check_report_contract()
    cross_h_check.check_cross_h_rank_obstruction()
    cross_h_check.check_partial_cancellation_rank_inequality()
    cross_h_check.check_report_contract()
    boundary_covolume_check.check_same_minor_and_gram_identity()
    boundary_covolume_check.check_exact_normalized_lattice_data()
    boundary_covolume_check.check_source_unimodular_invariance()
    boundary_covolume_check.check_tautological_inverse_metric_cancellation()
    boundary_covolume_check.check_report_contract()
    pade_theta_check.check_symmetric_power_determinant()
    pade_theta_check.check_moment_height_identity()
    pade_theta_check.check_active_ledger()
    pade_theta_check.check_report_contract()
    anisotropic_interface_check.check_essential_boundary_quotient_rank()
    anisotropic_interface_check.check_single_fibre_capacity_boundary()
    anisotropic_interface_check.check_report_contract()
    boundary_quotient_check.check_intrinsic_adelic_quotient()
    boundary_quotient_check.check_eisenstein_pisot_candidate()
    boundary_quotient_check.check_report_contract()
    pisot_bridge_check.check_polynomial_and_roots()
    pisot_bridge_check.check_local_smith_and_exterior_content()
    pisot_bridge_check.check_compound_determinant_and_normalized_mixed_growth()
    pisot_bridge_check.check_actual_block_diagonal_packet()
    pisot_bridge_check.check_nonmaximal_power_basis_example()
    pisot_bridge_check.check_report_contract()
    random_exterior_check.check_quotient_basis_invariance()
    random_exterior_check.check_scaling_separation()
    random_exterior_check.check_volume_lorentzian_conflict()
    random_exterior_check.check_conditional_same_minor_lemma()
    random_exterior_check.check_restricted_invertibility_direction()
    random_exterior_check.check_report_contract()
    boundary_kernel_check.check_covariance_moment_and_fixed_frame()
    boundary_kernel_check.check_coordinate_invariances_and_scaling()
    boundary_kernel_check.check_christoffel_and_observation_nogo()
    boundary_kernel_check.check_ambient_compression_bound()
    boundary_kernel_check.check_actual_derivative_conormal_owner()
    boundary_kernel_check.check_zero_mass_conditioning_cancellation()
    boundary_kernel_check.check_report_contract()
    rivoal_boundary_check.check_ordinary_log_remainders()
    rivoal_boundary_check.check_moment_rank_dichotomy()
    rivoal_boundary_check.check_actual_boundary_and_same_object_failure()
    rivoal_boundary_check.check_report_contract()
    hasse_residual_check.check_column_conversion()
    hasse_residual_check.check_characteristic_error_bound()
    hasse_residual_check.check_hasse_counterexample()
    hasse_residual_check.check_false_hasse_initial_load_formula()
    hasse_residual_check.check_null_ideal_threshold_certificate()
    hasse_residual_check.check_shallow_residue_tree_stability()
    hasse_residual_check.check_selected_residue_certificates()
    hasse_residual_check.check_large_prime_hasse_units()
    hasse_residual_check.check_active_scale_exponents()
    hasse_residual_check.check_report_contract()
    hasse_layers_check.check_smith_layer_identity()
    hasse_layers_check.check_adjacent_layer_count()
    hasse_layers_check.check_saturation_is_essential()
    hasse_layers_check.check_initial_load_failure()
    hasse_layers_check.check_known_residuals_without_promoting_the_conjecture()
    hasse_layers_check.check_report_contract()
    hasse_lcm_bridge_check.check_truncated_log_identity()
    hasse_lcm_bridge_check.check_lcm_depth()
    hasse_lcm_bridge_check.check_johnson_recursion_and_formula()
    hasse_lcm_bridge_check.check_finite_window_escape()
    hasse_lcm_bridge_check.check_removed_ordering_owner_mismatch()
    hasse_lcm_bridge_check.check_all_derivatives_clearing_is_too_large()
    hasse_lcm_bridge_check.check_report_contract()
    transverse_return_check.check_occupancy_proof()
    transverse_return_check.check_representative_and_scalar_independence()
    transverse_return_check.check_principal_line_formula()
    transverse_return_check.check_whole_grade_kernel()
    transverse_return_check.check_factorial_boundary()
    transverse_return_check.check_report_contract()
    endpoint_quotient_check.check_floor_log_counterexample()
    endpoint_quotient_check.check_ceil_log_counterexample()
    endpoint_quotient_check.check_exact_sequence_lengths()
    endpoint_quotient_check.check_removed_ordering_mismatch()
    endpoint_quotient_check.check_report_contract()
    integral_conormal_check.check_principal_integral_readout()
    integral_conormal_check.check_regular_codimension_two_symmetric_power()
    integral_conormal_check.check_finite_principal_flag_factorization()
    integral_conormal_check.check_ambient_divided_operator_counterexample()
    integral_conormal_check.check_positive_characteristic_nonuniqueness()
    integral_conormal_check.check_transverse_scalar_localization_cost()
    integral_conormal_check.check_report_contract()
    multiaxis_return_check.check_grassmann_rank_bound()
    multiaxis_return_check.check_symmetric_rank_formula()
    multiaxis_return_check.check_multihasse_identity()
    multiaxis_return_check.check_axis_independence()
    multiaxis_return_check.check_report_contract()
    multiaxis_roy_check.check_chain_rule()
    multiaxis_roy_check.check_fixed_order_rank_one()
    multiaxis_roy_check.check_axis_mixed_vanishing()
    multiaxis_roy_check.check_report_contract()
    roy_conormal_factor_check.check_graded_identity()
    roy_conormal_factor_check.check_transverse_diagonal()
    roy_conormal_factor_check.check_constant_principal_flag_factorization()
    roy_conormal_factor_check.check_differential_coefficient_formula()
    roy_conormal_factor_check.check_theta_ambient_multiplier_sequence()
    roy_conormal_factor_check.check_minimal_primitive_obstruction()
    roy_conormal_factor_check.check_independent_owners()
    roy_conormal_factor_check.check_report_contract()
    cyclic_kernel_check.check_residual_ideal_length_formula()
    cyclic_kernel_check.check_halfrank_factorial_evidence()
    cyclic_kernel_check.check_halfrank_factorial_counterexample()
    cyclic_kernel_check.check_without_halfrank_counterexample()
    cyclic_kernel_check.check_report_contract()
    log_toeplitz_check.check_unimodular_changes_and_normal_form()
    log_toeplitz_check.check_full_minor_factor_and_endpoint_cancellation()
    log_toeplitz_check.check_high_jet_zero_range()
    log_toeplitz_check.check_critical_first_tail_formula()
    log_toeplitz_check.check_half_rank_factorial_annihilator_counterexample()
    log_toeplitz_check.check_report_contract()
    roy_totalized_check.check_symmetric_determinant_power()
    roy_totalized_check.check_prefix_owner_and_principal_case()
    roy_totalized_check.check_same_labelled_window_kronecker_owner()
    roy_totalized_check.check_scalar_roy_rank_obstructions()
    roy_totalized_check.check_minor_inversion_is_unavoidable()
    roy_totalized_check.check_report_contract()
    critical_alpha_check.check_mixed_difference_scalar_identity()
    critical_alpha_check.check_two_node_proof_identity()
    critical_alpha_check.check_large_prime_rank_range()
    critical_alpha_check.check_critical_dvr_evidence()
    critical_alpha_check.check_first_tail_minimum_samples()
    critical_alpha_check.check_report_contract()
    multivariate_roy_provider_check.check_prefix_counts_and_ordinary_minor()
    multivariate_roy_provider_check.check_full_box_rank_and_linearity()
    multivariate_roy_provider_check.check_integral_ordinary_operator_and_height_factor()
    multivariate_roy_provider_check.check_same_labelled_exterior_owner()
    multivariate_roy_provider_check.check_tensor_products_are_not_linear_coordinates()
    multivariate_roy_provider_check.check_dimension_and_dirichlet_budget()
    multivariate_roy_provider_check.check_report_contract()
    log_toeplitz_recurrence_check.check_stirling_pascal_tail_recurrence()
    log_toeplitz_recurrence_check.check_consecutive_pascal_windows_are_unimodular()
    log_toeplitz_recurrence_check.check_theta_cascade()
    log_toeplitz_recurrence_check.check_independent_scale_charge_is_false()
    log_toeplitz_recurrence_check.check_critical_layer_consistency()
    log_toeplitz_recurrence_check.check_report_contract()
    critical_missing_corner_check.check_integer_bezout_certificate()
    critical_missing_corner_check.check_operator_induction_exactly()
    critical_missing_corner_check.check_dvr_consequences()
    critical_missing_corner_check.check_general_difference_recurrence()
    critical_missing_corner_check.check_report_contract()
    r2_polydisc_check.check_current_exponents()
    r2_polydisc_check.check_finite_taylor_box_instance()
    r2_polydisc_check.check_tensor_owner()
    r2_polydisc_check.check_kawashima_denominator_budget()
    r2_polydisc_check.check_report_contract()
    boundary_smith_state_check.check_antidifference_matrix_and_boundary_coordinates()
    boundary_smith_state_check.check_boundary_propagation_identity()
    boundary_smith_state_check.check_defect_and_gain_recurrences()
    boundary_smith_state_check.check_fixed_tail_minimal_dimension()
    boundary_smith_state_check.check_balanced_pade_anchor()
    boundary_smith_state_check.check_relation_kernel_projection_rank()
    boundary_smith_state_check.check_full_boundary_state_one_lcm_is_false_inside_halfrank()
    boundary_smith_state_check.check_boundary_state_vertical_edge_identity()
    boundary_smith_state_check.check_halfrank_extremal_records()
    boundary_smith_state_check.check_halfrank_6363_scan()
    boundary_smith_state_check.check_unrestricted_single_lcm_counterexample()
    boundary_smith_state_check.check_complete_window_zero_boundary_is_false()
    boundary_smith_state_check.check_report_contract()
    r2_interpolation_nogo_check.check_affine_cube_bound_exhaustively()
    r2_interpolation_nogo_check.check_partition_floor_formula()
    r2_interpolation_nogo_check.check_hadamard_and_inverse_lower_bound()
    r2_interpolation_nogo_check.check_current_asymptotic_cost()
    r2_interpolation_nogo_check.check_report_contract()
    r2_fixed_b3_nogo_check.check_exact_six_row_annihilation()
    r2_fixed_b3_nogo_check.check_same_lattice_and_rank()
    r2_fixed_b3_nogo_check.check_full_b3_map_is_nondegenerate()
    r2_fixed_b3_nogo_check.check_budget_and_height()
    r2_fixed_b3_nogo_check.check_report_contract()
    r2_quotient_covering_check.check_rank_formulas_and_fibre_count()
    r2_quotient_covering_check.check_active_entropy_exponents()
    r2_quotient_covering_check.check_finite_separated_quotient_model()
    r2_quotient_covering_check.check_maximum_fibre_threshold()
    r2_quotient_covering_check.check_report_contract()
    r2_chain_augmentation_check.check_chain_and_owner()
    r2_chain_augmentation_check.check_general_conormal_determinant()
    r2_chain_augmentation_check.check_full_and_adjacent_archimedean_factors()
    r2_chain_augmentation_check.check_irrational_kernel_obstruction()
    r2_chain_augmentation_check.check_normalized_augmentation_forces_owner()
    r2_chain_augmentation_check.check_report_contract()
    r2_parameter_reoptimization_check.check_tuple_margins()
    r2_parameter_reoptimization_check.check_exact_simplex_optimum()
    r2_parameter_reoptimization_check.check_dual_certificate()
    r2_parameter_reoptimization_check.check_scope_boundaries()
    r2_parameter_reoptimization_check.check_report_contract()
    r2_normalized_ski_check.check_normalized_evaluation_compatible_ski()
    r2_normalized_ski_check.check_report_contract()
    r2_adaptive_six_check.check_exponents()
    r2_adaptive_six_check.check_balanced_fibre_inequality()
    r2_adaptive_six_check.check_binary_countermodel()
    r2_adaptive_six_check.check_random_projection_diagnostic()
    r2_adaptive_six_check.check_contract()
    r2_adaptive_six_check.check_report_contract()
    r2_graph_cone_nogo_check.check_graph_cone_acyclic_stabilization_nogo()
    r2_graph_cone_nogo_check.check_report_contract()
    r2_adaptive_translation_nogo_check.check_universal_row_factorization()
    r2_adaptive_translation_nogo_check.check_literal_integral_example()
    r2_adaptive_translation_nogo_check.check_exponent_ledger()
    r2_adaptive_translation_nogo_check.check_contract()
    r2_adaptive_translation_nogo_check.check_report_contract()
    r2_large_fibre_rank_check.check_exponents()
    r2_large_fibre_rank_check.check_sharp_rank_five_model()
    r2_large_fibre_rank_check.check_common_kernel_and_full_sampling()
    r2_large_fibre_rank_check.check_positive_rank_lemma()
    r2_large_fibre_rank_check.check_contract()
    r2_large_fibre_rank_check.check_report_contract()
    r2_nonsplit_extension_check.check_nonsplit_returned_conormal_extension()
    r2_nonsplit_extension_check.check_report_contract()
    nonsplit_growth_check.check_nonsplit_extension_growth()
    nonsplit_growth_check.check_report_contract()
    r2_multicolor_nogo_check.check_entropy_exponents()
    r2_multicolor_nogo_check.check_multicolor_countermodel()
    r2_multicolor_nogo_check.check_covering_union_bound()
    r2_multicolor_nogo_check.check_contract()
    r2_multicolor_nogo_check.check_report_contract()
    nonsplit_label_interface_check.check_nonsplit_actual_label_interface()
    nonsplit_label_interface_check.check_report_contract()
    taylor_covering_check.check_exponents()
    taylor_covering_check.check_dual_basis_formula()
    taylor_covering_check.check_rational_character_obstruction()
    taylor_covering_check.check_banaszczyk_threshold()
    taylor_covering_check.check_determinant_inverse_cost()
    taylor_covering_check.check_contract()
    taylor_covering_check.check_report_contract()
    moving_cyclic_layer_check.check_abstract_smith_and_cyclic_layers()
    moving_cyclic_layer_check.check_legendre_and_pointwise_gain_formula()
    moving_cyclic_layer_check.check_local_signed_scale_formula()
    moving_cyclic_layer_check.check_naive_once_positive_counterpatterns()
    moving_cyclic_layer_check.check_vertical_once_positive_scan()
    moving_cyclic_layer_check.check_report_contract()
    roy_metric_stabilization_check.main()
    primary_two_gap_literature_check.check_manifest()
    primary_two_gap_literature_check.check_consecutive_p_ordering()
    primary_two_gap_literature_check.check_determinant_does_not_determine_smith()
    primary_two_gap_literature_check.check_acyclic_metric_anomaly_is_unbounded()
    primary_two_gap_literature_check.check_nonresonance_exponent_mismatch()
    filtered_bockstein_check.main()
    compatible_pordering_check.main()
    pascal_tail_check.main()
    newton_strictness_check.main()
    multibockstein_check.main()
    global_t2_gram_check.main()
    linearized_exterior_check.main()
    conditional_assembly_check.main()
    droc_grammar_check.main()
    absolute_droc_check.main()
    scalar_dependency_check.main()
    scalar_bypass_check.main()
    affine_owner_covering_check.main()
    owner_completion_check.main()
    adaptive_owner_check.main()
    factorial_return_check.main()
    adaptive_row_escape_check.check_sharp_dimension_theorem()
    adaptive_row_escape_check.check_primitive_reduction()
    adaptive_row_escape_check.check_exact_kernel_family()
    adaptive_row_escape_check.check_exponent_ledgers()
    adaptive_row_escape_check.report_contract()
    log_staircase_check.main()
    adaptive_coefficient_halo_check.main()
    relation_adaptive_scalar_check.main()
    staircase_projection_check.main()
    triple_ideal_consumer_check.check_integral_quotient_packet()
    triple_ideal_consumer_check.check_exponents()
    triple_ideal_consumer_check.check_finite_separation_model()
    triple_ideal_consumer_check.report_contract()
    escape_hom_check.main()
    droc_owner_reconciliation_check.main()
    relation_triple_orbit_check.check_sharp_triple_descent()
    relation_triple_orbit_check.check_normal_symbol_minor()
    relation_triple_orbit_check.check_quotient_rank_and_exponents()
    relation_triple_orbit_check.check_transcendental_tangential_value()
    relation_triple_orbit_check.report_contract()
    actual_owner_split_check.main()
    global_antidifference_check.main()
    tangential_trace_check.check_relative_trace_norm_target()
    tangential_trace_check.check_multipoint_kernel()
    tangential_trace_check.check_active_exponents()
    tangential_trace_check.report_contract()
    shared_owner_line_check.check_determinant_homogeneity_and_normalization()
    shared_owner_line_check.check_cauchy_binet_has_multiple_owners()
    shared_owner_line_check.check_rank_codimension_sharpness()
    shared_owner_line_check.check_active_exponent_ledger()
    shared_owner_line_check.report_contract()
    global_bridge_multifamily_check.main()
    relative_droc_check.main()
    relation_determinant_line_check.check_h3_jet_character()
    relation_determinant_line_check.check_ordinary_factorial_coordinate()
    relation_determinant_line_check.check_length_six_chow_norm()
    relation_determinant_line_check.check_metric_freedom_and_rank_budget()
    relation_determinant_line_check.report_contract()
    global_bridge_criterion_check.main()
    first_six_roy_halo_check.main()
    anchored_jet_metric_check.check_h3_character_low_memory()
    anchored_jet_metric_check.check_exponent_and_atom_ledgers()
    anchored_jet_metric_check.check_acyclic_metric_anomaly()
    anchored_jet_metric_check.check_primitive_lattice_does_not_bound_evaluation()
    anchored_jet_metric_check.report_contract()
    delta_cyclic_image_check.main()
    direct_b3_droc_check.main()
    iwasawa_bridge_control_check.main()
    bivariate_iwasawa_provider_check.main()
    iwasawa_divisor_separation_check.main()
    marked_biplace_iwasawa_check.main()
    marked_higher_fitting_smith_check.main()
    fixed_b_q_tower_check.main()
    fixed_q_node_tower_check.main()
    ppower_iwasawa_variable_check.main()
    marked_pro_smith_check.main()
    prequotient_transfer_check.main()
    enlarged_edge_check.main()
    pdenominator_budget_check.main()
    edge_mapping_cone_check.main()
    long_memory_check.main()
    rembt_check.main()
    rembt_parameter_budget_check.main()
    rembt_qt_edge_check.main()
    rembt_finite_correspondence_check.main()
    rembt_rank_one_lift_check.main()
    rembt_diagonal_terminal_check.main()
    bhargava_hasse_check.main()
    rembt_cyclic_tor_check.main()
    rembt_scale_translation_check.main()
    actual_roy_edge_check.main()
    mohp_check.main()
    rembt_scale_literature_check.main()
    rembt_success_chain_check.main()
    actual_mohp_prototype_check.main()
    relative_orbit_check.main()
    relative_node_edge_check.main()
    cs2_supplier_check.main()
    gesd_check.main()
    fixed_diagonal_smith_check.main()
    hciz_trace_cap_check.main()
    hnf_relative_attachment_check.main()
    hciz_owner_split_check.main()
    global_schur_endpoint_check.main()
    theta_virtual_node_check.main()
    schur_rees_tail_check.main()
    rubinstein_rh_check.main()
    selected_pn_edge_check.main()
    theta_family_slope_check.main()
    roy_height2_check.main()
    selected_tls_check.main()
    affine_roy_selection_check.main()
    filtered_seed_uniform_check.main()
    mod16_code_spectral_check.main()
    shrunk_packet_code_check.main()
    origin_filter_block_code_check.main()
    h12_direct_span_check.main()
    shrunk_mod2_span_check.main()
    filtered_lattice_basis_check.main()
    active_template_capacity_check.main()
    actual_seed_feasibility_check.main()
    actual_observation_poisson_check.main()
    hurwitz_bockstein_check.main()
    print(
        {
            "all_parameter_reductions_cross_referenced": True,
            "exact_nogo_results_cross_referenced": True,
            "product_candidate_checked": {"q": [2, 3], "B": [1, 7]},
            "A1_all_B_q2_right_unimodularity": "THEOREM_IN_REPORT",
            "A1_literal_right_inverse_degree_B_plus_1": "THEOREM_IN_REPORT",
            "A1_strided_determinant_height": "THEOREM",
            "A1_strided_archimedean_consumer_ratio": "THEOREM",
            "A1_actual_endpoint_FINITE_OWNER": "OPEN",
            "A1_Lax_trace_reduction": "THEOREM_WITH_OPEN_TRACE_EVALUATION",
            "product_candidate_all_B_proved": False,
            "CRC1_GATE_I_SCHANUEL": "OPEN",
            "GROWING_ADELIC_LOG_APPROXIMATION": "PROVED_OBSTRUCTION",
            "SAME_CHARACTER_CONORMAL_COMPRESSION": "IMPOSSIBLE",
            "AFFINE_CONORMAL_ROY_SELECTION": "OPEN",
            "SHORT_BODY_SURVIVAL": "OPEN",
            "UNIFORM_POWER_WEIGHTED_UPPER": "PROVED_HNF_PATH_BOUND",
            "TWO_NODE_CONFLUENT_CHRISTOFFEL_RATIO": "OPEN",
            "HERMITE_RESIDUE_KERNEL_BASIS": "PROVED",
            "FRACTION_FREE_CHRISTOFFEL_RECURRENCE": "PROVED",
            "LITERAL_TOP_FACTOR_DIVISIBILITY": "FALSE",
            "LARGE_PRIME_ORIGIN_CONTENT_SUBCRITICAL": "PROVED",
            "SMALL_PRIME_ORIGIN_CONTENT_SUBCRITICAL": "OPEN",
            "SMALL_PRIME_HALF_RANK_STABILITY": "FALSE",
            "SMALL_PRIME_ZERO_INCREMENT_HIGH_MULTIPLICITY": "FALSE",
            "SMALL_PRIME_WEIGHTED_ENDPOINT_VARIATION": "OPEN",
            "PADIC_TAYLOR_BOUNDARY_FILTRATION": "PROVED",
            "ORIGIN_CONTENT_INCREMENT_SUBCRITICAL": "OPEN_SMALL_PRIMES_ONLY",
            "MIXED_LEVEL_HNF_TRANSITION_CHRISTOFFEL": "OPEN",
            "ACTIVE_FULL_RETURN_SHORTBODY_SURVIVAL": "PROVED",
            "DERIVATIVE_CONORMAL_DIVISIBILITY": "PROVED",
            "UNIFORM_DERIVATIVE_CONORMAL_KRYLOV_RANK": "PROVED_FOR_SELECTED_LEVELS",
            "DERIVATIVE_TOPCONORMAL_SHORTBODY_SURVIVAL": "PROVED",
            "FIXED_C3_TOPCONORMAL_SHORTBODY_SURVIVAL": "OPEN",
            "SELECTED_MINOR_ROW_MODULUS_FACTORIZATION": "PROVED",
            "FULL_PACKET_SELECTED_PRIME_SMITH_CONTENT": "FALSE",
            "PRIME_DERIVATIVE_CONORMAL_ANALYTIC_BRIDGE": "OPEN",
            "LABEL_COMPATIBLE_QUOTIENT_MINOR_BOUND": "OPEN",
            "BOUNDARY_STATE_THETA_RECURRENCE": "PROVED",
            "COMPLETE_BOUNDARY_CANCELLATION_CLEAN_RANK": "AT_MOST_A",
            "PRIME_DERIVATIVE_ADELIC_PAIRING_BRIDGE": "OPEN",
            "PURE_LATTICE_SUBCRITICAL_INDEX_TRANSFORM": "IMPOSSIBLE",
            "ROY_ANISOTROPIC_BOUNDARY_PAIRING": "OPEN",
            "TAUTOLOGICAL_BETA_INVERSE_METRIC_GAIN": "EXACTLY_CANCELLED",
            "FUNCTORIAL_PADE_THETA_LIFT_SUBCRITICAL": "IMPOSSIBLE",
            "NONFUNCTORIAL_HERMITE_PADE_BOUNDARY_FRAME": "OPEN",
            "ESSENTIAL_BOUNDARY_QUOTIENT_DIMENSION": "AT_LEAST_R_MINUS_A",
            "CURRENT_T2_GRAM_ACTION_ON_BOUNDARY_QUOTIENT": "NOT_TYPED",
            "BOUNDARY_TO_T2_BASED_MAP": "OPEN",
            "INTRINSIC_BOUNDARY_ADELIC_BUNDLE": "CONSTRUCTED",
            "FINITE_BOUNDARY_QUOTIENT_INDEX": "EXACT_TROPICAL_PLUCKER",
            "BOUNDARY_ROY_ANALYTIC_ESTIMATE": "OPEN",
            "EISENSTEIN_PISOT_AUTOMATIC_BRIDGE": "NO_GO_AS_STATED",
            "PISOT_LARGE_PLACE_CANCELLER": "OPEN",
            "CONDITIONAL_SAME_MINOR_SELECTION": "PROVED",
            "UNCONDITIONAL_VOLUME_DPP_BALANCE": "FALSE_IN_GENERAL",
            "ADAPTIVE_BOUNDARY_JOINT_MOMENT_PROVIDER": "OPEN",
            "BOUNDARY_CHRISTOFFEL_COVARIANCE_KERNEL": "EXACT",
            "BOUNDARY_CHRISTOFFEL_JOINT_KERNEL_PROVIDER": "OPEN",
            "RIVOAL_SMALL_OBJECT_EQUALS_ACTUAL_THETA": False,
            "STRICT_BUDGET_FROM_RIVOAL": "NOT_AVAILABLE",
            "ORDINARY_TO_HASSE_ENDPOINT_ERROR": "PROVED",
            "SMALLPRIME_REDUCTION_TO_HASSE_RESIDUAL": "PROVED",
            "HASSE_SHALLOW_RESIDUE_TREE_STABILITY": "PROVED",
            "HASSE_INITIAL_DERIVATIVE_LOAD_FORMULA": False,
            "HASSE_RESIDUAL_LOG_DEPTH_BOUND": "OPEN",
            "HASSE_CHARACTERISTIC_AS_SATURATED_LAYER_DEPTH": "PROVED",
            "HASSE_ENDPOINT_GAIN_AS_LOST_LAYER_COUNT": "PROVED",
            "NAIVE_INTEGRAL_ZERO_POLYNOMIAL_LAYER_MODEL": False,
            "HASSE_SATURATED_LAYER_EXCHANGE_LOG_BOUND": "OPEN",
            "TRUNCATED_LOG_DERIVATION_IDENTITY": "PROVED",
            "ONE_DERIVATIVE_P_DEPTH": "FLOOR_LOG_P_T",
            "FINITE_WINDOW_SATURATED_LOG_BRIDGE": "OPEN",
            "TRANSVERSE_HIGHER_CONORMAL_PRINCIPAL_LINE_RETURN": "PROVED",
            "WHOLE_CONORMAL_GRADE_RETURN": False,
            "INTEGRAL_TRANSVERSE_HASSE_OWNER_BRIDGE": "OPEN",
            "INTEGRAL_LCI_GRADED_CONORMAL_READOUT": "PROVED",
            "CONORMAL_FACTORIAL_IS_NEW_DENOMINATOR": False,
            "TRANSVERSE_SCALAR_CUMULATIVE_OWNER": "OPEN",
            "ROY_AXIS_NORMAL_RANK_LOWER_BOUND": "ELL_MINUS_D",
            "MULTIAXIS_SYMMETRIC_HASSE_RETURN": "PROVED_GENERIC_LCI",
            "SCALAR_ROY_FIXED_NODE_TOTAL_ORDER_RANK": 1,
            "MULTIAXIS_ROY_SYMMETRIC_PROVIDER": "OPEN",
            "CYCLIC_TRUNCATION_KERNEL_BOUND_IN_AUDITED_LITERATURE": "NOT_FOUND",
            "SPLIT_PRINCIPAL_ROY_TO_GRADED_FLAG": "IDENTITY",
            "AMBIENT_ORDINARY_ROWS_EQUAL_GRADED_EXTRACTION": False,
            "ARBITRARY_RELATION_TOTALIZED_BASED_FACTORIZATION": "CONDITIONAL_ON_NEW_PROVIDER",
            "LOCALIZED_MULTIGENERATOR_GRADED_PLACEMENT": "PROVED_IDENTITY",
            "JACOBIAN_PREFIX_OWNER_EXPONENT": "BINOM_H_PLUS_R_MINUS_1_R_PLUS_1",
            "SCALAR_ROY_FULL_SYMMETRIC_PROVIDER": "IMPOSSIBLE_R_GT_1",
            "CRITICAL_ALPHA_TO_MIXED_DIFFERENCE_EQUIVALENCE": "PROVED",
            "CRITICAL_ZERO_GAIN_FOR_P_GREATER_THAN_T": "PROVED",
            "CRITICAL_ZERO_GAIN_FOR_TWO_NODES": "PROVED",
            "GENERAL_CRITICAL_MIXED_DIFFERENCE_INTEGRALITY": "PROVED",
            "GENERAL_CRITICAL_ENDPOINT_GAIN_ZERO": "PROVED",
            "R2_H3_LINEAR_MULTIVARIATE_ROY_PROVIDER": "CONSTRUCTED_ALGEBRAICALLY",
            "R2_H3_ANALYTIC_EVALUATION_RANK": 6,
            "R2_H3_SAME_LABELLED_EXTERIOR_OWNER": "4_TIMES_DELTA_TO_4",
            "R2_POLYDISC_TAYLOR_BOX_HALO": "PROVED",
            "MULTINODE_ROY_HALO_SMALLNESS": "PROVED_ANALYTIC_FIXED_FRAME_OPEN",
            "COEFFICIENT_TO_ANALYTIC_DETERMINANT_LINE_INTERTWINER": "OPEN",
            "COMPLEX_BASED_INTERPOLATION_INVERSE_HEIGHT_O_OF_U": "IMPOSSIBLE",
            "FIXED_B3_WEDGE_FOR_EVERY_TAYLOR_SHORT_SPACE": False,
            "TRIPLE_IDEAL_QUOTIENT_ENTROPY_MARGIN": "NEGATIVE_1_OVER_20",
            "QUOTIENT_COVERING_RADIUS_BOUND": "OPEN",
            "R2_H3_SPLIT_CHAIN_AUGMENTATION_MODEL": "CONSTRUCTED",
            "NORMALIZED_EVALUATION_COMPATIBLE_SKI": "OPEN",
            "GRAPH_CONORMAL_DUAL_COCYCLE_GENERAL_R_H": "PROVED",
            "R2_QUOTIENT_ENTROPY_REOPTIMIZED_TUPLE": "(1,7/15,16/15,8/15,1,17/15)",
            "R2_QUOTIENT_ENTROPY_COMMON_SLACK": "1/15",
            "ADAPTIVE_SIX_QUOTIENT_MINOR": "NONZERO_INTEGER",
            "ACTUAL_B3_TRANSLATION_RESTRICTED_INVERTIBILITY": "OPEN",
            "CONE_ID_CREATES_POSITIVE_ROY_COCYCLE": False,
            "ACTUAL_LABELLED_IDENTITY_RETURN_ARROW": "OPEN",
            "ADAPTIVE_SIX_TO_SOME_TRANSLATED_B3_NODE": False,
            "LARGE_FIBRE_EXISTENTIAL_B3_TRANSVERSALITY": "OPEN",
            "FULL_HIGH_JET_SAMPLING_INJECTIVITY_IMPLIES_LOW_B3_NODE": False,
            "ACTUAL_ARITHMETIC_LARGE_FIBRE_B3_TRANSVERSALITY": "OPEN",
            "NONSPLIT_RETURNED_CONORMAL_EXTENSION": "PROVED_FINITE",
            "GENERAL_SUBCRITICAL_BEZOUT_HEIGHT": "PROVED",
            "GENERAL_SHORT_BEZOUT_HEIGHT": "PROVED_SUBCRITICAL",
            "ACTUAL_LABELLED_FORWARD_CLOSED_REALIZATION": "OPEN",
            "SEVEN_COLOR_COMMON_HIGH_CELL_FROM_CARDINALITY": False,
            "ACTUAL_TAYLOR_KERNEL_COVERING_RADIUS_BOUND": "OPEN",
            "ABSOLUTE_BASED_ELEMENTARY_EXPANSION": "VALID",
            "AMBIENT_RELATIVE_ELEMENTARY_EXPANSION": "INVALID",
            "ACTUAL_T2_WEIGHTED_SAME_OBJECT_METRIC": "OPEN",
            "ACTUAL_TAYLOR_KERNEL_DUAL_MINIMUM_BOUND": "OPEN",
            "COVERING_ALONE_SUPPLIES_FIXED_B3_SAME_OWNER": False,
            "MOD_P_POWER_SMITH_LAYER_FORMULA": "PROVED",
            "VERTICAL_CYCLIC_LAYER_INDICATOR": "PROVED",
            "NAIVE_SIGNED_ONCE_POSITIVE_PER_SCALE": False,
            "NUMERICAL_FILTERED_CARRY_FORMULA": "PROVED",
            "FILTERED_BOCKSTEIN_CATEGORICAL_CONTROL": "OPEN",
            "ROY_ADAPTED_PULLBACK_SPECTRUM": "PROVED",
            "ROY_ADAPTED_METRIC_LITERAL_INVARIANCE": False,
            "ROY_ADAPTED_METRIC_CONDITIONAL_ON_GLOBAL_T2_GRAM": True,
            "FILTERED_BOCKSTEIN_TO_SMITH_CARRY_PRIMARY_BRIDGE": "NOT_FOUND",
            "GLOBAL_WEIGHTED_GRAM_CONDITION_NUMBER_PRIMARY_BOUND": "NOT_FOUND",
            "BHARGAVA_ORDINARY_P_ORDERING_DIRECTLY_CLOSES_CONFLUENT_GAP": False,
            "BGS_ACYCLICITY_DIRECTLY_IMPLIES_SUBCRITICAL_METRIC_COST": False,
            "COMMON_P_MINIMIZING_MINOR": False,
            "PASCAL_TAIL_DELETION_CONTRACTION": "PROVED",
            "UNIQUE_INCOMPLETE_BLOCK_BOCKSTEIN": False,
            "MULTIBOCKSTEIN_ANNIHILATOR_EXPONENT": "MAX_ETA_NOT_SUM",
            "GENERAL_ONE_LCM_ANNIHILATOR": "OPEN",
            "ACTUAL_GLOBAL_T2_GRAM_TYPED": False,
            "RAW_SOURCE_QUADRATIC_LINEARIZATION": False,
            "ABSOLUTE_DROC_ELEMENTARY_INVARIANCE": "PROVED_WITH_PRIMITIVE_OWNER_SPLIT",
            "DROC_COCYCLE_BEZOUT_IMPLIES_SMITH_PRESERVATION": False,
            "DROC_OWNER_SPLIT_DETERMINANTAL_CRITERION": "PROVED",
            "CURRENT_DROC_LABEL_GRAMMAR_COMPILATION": False,
            "SCALAR_DROC_REQUIRES_GLOBAL_GG": False,
            "SCALAR_DROC_REQUIRES_FULL_FC": False,
            "DIRECT_AFFINE_OWNER_UNDER_DROC": False,
            "UNIMODULAR_COMPLETION_CREATES_OWNER_SHORTNESS": False,
            "ADAPTIVE_OWNER_COMPILER_INDEPENDENT_OF_NONVANISHING": False,
            "ADAPTIVE_FACTORIAL_COORDINATE_RETURN_FINITE": "PROVED",
            "FIXED_ROW_ROY_SHORTBODY_ESCAPE": "OPEN",
            "PREDECLARED_PACKET_ESCAPE_THRESHOLD": "RANK_GREATER_THAN_CODIM",
            "R2_TRIPLE_IDEAL_PACKET_ESCAPE_MARGIN": "1_OVER_15_CONDITIONAL",
            "FINITE_WINDOW_LOG_DENOMINATOR_CLEARING": "PROVED",
            "LOG_STAIRCASE_SATURATED_DESCENT": "OPEN",
            "ADAPTIVE_COEFFICIENT_PACKET_EQUALS_ROY_ORBIT_PACKET": False,
            "POST_SELECTION_COEFFICIENT_RECOVERY_SUBCRITICAL": False,
            "PRESELECTION_GRAPH_COCYCLE_PACKET": "PROVED",
            "ACTUAL_OWNER_RANK": 1,
            "HIGH_RANK_ADAPTIVE_OWNER": "OPEN",
            "TRANSLATION_STAIRCASE_RESTORATION": False,
            "UNIVERSAL_MULTIPLIER_CUTOFF_RESTORATION": False,
            "SATURATED_COMMON_PROJECTION": "OPEN",
            "TRIPLE_IDEAL_RANK_37_OVER_15_IS_ANALYTIC_PACKET": False,
            "TRIPLE_IDEAL_ROY_ARITHMETIC_INTERTWINER": "OPEN",
            "NORMALIZED_ALL_WINDOWS_COMMON_PROJECTION": False,
            "LOCAL_CLEARED_LOG_RELATION_CAN_BE_VACUOUS": True,
            "GLOBAL_K_GE_B_LOG_BRIDGE": "OPEN",
            "TRIPLE_IDEAL_B3_DESCENT": "PROVED",
            "TRIPLE_IDEAL_HIGH_ORBIT_JET_DESCENT": False,
            "LOW_PACKET_GRID_RANK_EXPONENT": "16_OVER_15",
            "ARITHMETIC_TANGENTIAL_ROY_FRAME": "OPEN",
            "RELATION_SUBBLOCK_PRIMITIVE_OWNER_SPLIT": "PROVED",
            "FULL_ACTUAL_ENDPOINT_OWNER_SPLIT": False,
            "RELATIVE_DROC_EXTENSION": "OPEN",
            "GLOBAL_ANTIDIFFERENCE_SAMPLE": "PROVED_Q_MINUS_1_STATE",
            "GENERAL_GLOBAL_ANTIDIFFERENCE_BRIDGE": "OPEN",
            "FIXED_NOETHER_RELATIVE_TRACE": "PROVED_FUNCTION_FIELD_VALUED",
            "ORDINARY_CONJUGATE_AMPLIFICATION_WITHIN_BUDGET": False,
            "SHARED_OWNER_DETERMINANT_FORMAL_MARGIN": "2_OVER_15",
            "SHARED_OWNER_DETERMINANT_FRAME": "OPEN",
            "GLOBAL_MOVING_CHARACTERS_IN_15_FAMILIES": "PROVED",
            "GLOBAL_STATE_Q_MINUS_1_GENERATOR_BOUND": False,
            "GENERAL_GLOBAL_MOVING_CHARACTER": "OPEN",
            "RELATIVE_DROC_DIVISIBILITY_CRITERION": "PROVED",
            "ACTUAL_Q0_TO_Q4_RELATIVE_DROC": "PASS",
            "FIRST_SIX_TOTAL_TARGET_TO_ROY_HALO_TYPING": "OPEN",
            "R2_H3_RELATION_FIELD_COMMON_DETERMINANT_LINE": "PROVED",
            "ANCHORED_JET_DETERMINANT_DESCENT": "OPEN",
            "GLOBAL_BRIDGE_ANNIHILATOR_CRITERION": "PROVED",
            "HALFRANK_MAXIMAL_CYCLIC_IMAGE": "OPEN",
            "FIRST_SIX_TOTAL_TARGET_EQUALS_R2_B3": False,
            "FIRST_SIX_CUBIC_KERNEL_WITNESS": "(X1-3)^3",
            "ANCHORED_GREEN_DEFECT_LEMMA": "CONDITIONAL_EXACT",
            "ACTUAL_ROY_JET_DIVISOR_SEPARATION": "OPEN",
            "MINIMUM_ROY_ATOM_MARGIN": "2_OVER_15",
            "RAW_GLOBAL_RELATION_LATTICE_DELTA_STABLE": False,
            "DELTA_STABLE_CLOSURE_16_FAMILIES": "VERIFIED",
            "DELTA_SATURATED_HALFRANK_MAXIMAL_CYCLIC_IMAGE": "OPEN",
            "DIRECT_FOLDED_B3_MOD3_Q0_TO_Q4": "PASS",
            "ORIGINAL_DIRECT_B3_SHEAR_DETERMINANT": -55,
            "REPAIRED_DIRECT_B3_RELATIVE_DROC_Q0_TO_Q4": "UNIMODULAR",
            "FULL_RANK_BIVARIATE_R2_PROVIDER": "OPEN",
            "CLASSICAL_IWASAWA_FORCES_TERMINAL_MAXIMAL_CYCLIC": False,
            "MARKED_RANK_ONE_FINITE_ERROR_CONTROL": "PROVED_CONDITIONAL_INTERFACE",
            "BIVARIATE_IWASAWA_B3_FINITE_MODEL": "PROVED",
            "UNFRAMED_IWASAWA_CONTROLS_ROY_COMPLEX_VALUE": False,
            "FRAMED_IWASAWA_GREEN_RECIPROCITY": "OPEN",
            "MARKED_BIPLACE_IWASAWA_SMITH_TOWER": "OPEN",
            "MARKED_HIGHER_FITTING_SMITH_THEOREM": "PROVED",
            "UNIFORM_MBIST_M1_TO_M5": "OPEN",
            "FIXED_B_Q_IWASAWA_STYLE_TOWER_AVAILABLE": False,
            "FIXED_Q_NATURAL_NODE_TOWER_SURJECTIVE_CONTROL": False,
            "NONNATURAL_CORRESPONDENCE_TOWER": "OPEN",
            "PPOWER_REDUCTION_NEW_IWASAWA_MODULE": False,
            "ONE_SIDED_SCALING_GENUINE_TOWER": True,
            "ONE_SIDED_SCALING_PRESERVES_MARKED_CYCLIC_IMAGE": False,
            "CANONICAL_RANK_ONE_TERMINAL_SUBLATTICE": "OPEN",
            "MARKED_PRO_SMITH_IMAGE_UNIVERSALITY": "PROVED",
            "CANONICAL_SMITH_RETRACTION": False,
            "DETERMINANT_ONLY_FUNCTORIAL_MARKING": False,
            "ANALYTIC_ACTUAL_SECTION_AN_M1_TO_AN_M4": "OPEN",
            "ARBITRARY_INTEGRAL_PREQUOTIENT_MARKED_SURJECTION_FIRST_CASE": False,
            "EDGE_TO_EDGE_ENLARGED_CORRESPONDENCE": "OPEN",
            "TWO_EDGE_MEMORY_TERMINAL_LIFT": "PROVED_UNIQUE_MOD2_FIRST_CASE",
            "LITERAL_EDGE_TO_EDGE_TERMINAL_TRANSFER": False,
            "FIXED_ANCHOR_LONG_MEMORY_TOWER": "OPEN",
            "ONE_FIXED_P_DENOMINATOR_EATS_MARGIN": False,
            "UNIFORM_SAME_OBJECT_DENOMINATOR_OWNER": "OPEN",
            "RELATIVE_EDGE_H1_EQUALS_NEXT_RAW_VERTEX": "PROVED",
            "NATURAL_ADJACENT_EDGE_TRANSITION": "ZERO",
            "NEW_EDGE_CORRESPONDENCE_EDGE_C1_TO_C5": "OPEN",
            "FIXED_Q_T_NODE_LATTICE_EVENTUAL_STABILIZATION": "PROVED",
            "FIXED_ANCHOR_MEMORY_UNBOUNDED_GROWTH": False,
            "FIRST_FAMILY_STRICT_LONG_MEMORY_LIFT": "PROVED_CONSTANT_TOWER",
            "RATIONAL_EDGE_MEMORY_BIPLACE_TOWER": "SPECIFIED",
            "RATIONAL_EDGE_CORRESPONDENCE_RE1_RE5": "OPEN",
            "REMBT_ACTIVE_SCHEDULE_HALFRANK": "FEASIBLE",
            "FULL_MAHLER_DENOMINATOR_EXPONENT": "27_OVER_10",
            "REMBT_DIVIDED_POWER_DERIVATIVE_CHAIN_MAP": "PROVED",
            "REMBT_RE1": "PARTIAL_CHAIN_MAP",
            "ACTIVE_HALFRANK_DIAGONAL_POSITIVE_PAIR_BOUNDED": "NONE_FOUND",
            "FINITE_PRESENTATION_DEPENDENT_RE1_RE5_PROXY": "PROVED",
            "FINITE_RE5_PRIMITIVE_DENOMINATOR": 192,
            "UNIFORM_RE1_RE5_TOWER": "OPEN",
            "RELATION_CONTENT_ABSORPTION_IFF": "PROVED",
            "FINITE_PAIR_RELATION_CONTENT_ABSORPTION": "2_DIVIDES_2",
            "UNIFORM_RELATION_CONTENT_TOWER": "OPEN",
            "GAP_FOUR_POSITIVE_RESIDUAL_DERIVATIVE_MAP": "ZERO",
            "ADJACENT_NATURAL_MARKED_DERIVATIVE_EDGE": "PROVED_FINITE",
            "ADJACENT_NATURAL_EDGE_GROUP": "Z_OVER_16",
            "UNIFORM_NATURAL_DERIVATIVE_TOWER": "OPEN",
            "BHARGAVA_HASSE_LATTICE_SANDWICH": "PROVED",
            "HASSE_ETA_DETERMINANTAL_DIVISOR_FORMULA": "PROVED",
            "PAIR_20_21_DERIVATIVE_TERMINAL_MAP": "ZERO",
            "CYCLIC_STRICT_MARK_AND_TOR_CRITERION": "EQUAL_LENGTH_UNIT_SCALAR",
            "INFINITE_CONCATENATED_UNIT_DERIVATIVE_CHAIN": "OPEN",
            "CONFLUENT_SCALE_TRANSLATION_RE6_ALGEBRA": "PROVED",
            "CONFLUENT_PROJECTOR_FULL_ROY_DENOMINATOR_EXPONENT": "12_OVER_5",
            "THETA_CONFLUENT_MULTIPLICITY_SUPPLIER": "OPEN",
            "EXISTING_FINITE_ROY_ENDPOINT_CAN_OWN_Z16_MARK": False,
            "ACTUAL_TWO_VARIABLE_ROY_COMMUTING_SQUARE": "NOT_CONSTRUCTED",
            "RE6_MUST_ATTACH_AT_PREQUOTIENT_LEVEL": True,
            "MARKED_ORBIT_HOMOTOPY_PULLBACK_INTERFACE": "PROVED",
            "MOHP_FINITE_COUPLED_MARK_ORDER": 16,
            "ACTUAL_NONZERO_COMMON_ORBIT_MARK": "OPEN",
            "INTRINSIC_CONFLUENT_PROJECTOR_DENOMINATOR": 1,
            "GENERIC_CONFLUENT_ORBIT_SAMPLE_COUNT": "(A+1)(B+1)",
            "THETA_CONFLUENT_JET_SUPPLIER_IN_LITERATURE": "NOT_FOUND",
            "NATURAL_DERIVATIVE_COMPLETE_SUCCESSES_IN_DECLARED_RANGE": 1,
            "NATURAL_DERIVATIVE_LENGTH_TWO_CHAIN": False,
            "FINITE_ACTUAL_MOHP_PROTOTYPE": "NOT_CONSTRUCTED",
            "PSTAR_MISSING_CONFLUENT_JET_LABEL": "k=2",
            "RELATIVE_UNIT_STEP_ORBIT_CALCULUS": "PROVED",
            "FORMAL_U_TYPE_MISMATCH": "REPAIRED",
            "RELATIVE_ORBIT_EDGE_COMPLEX_WITH_NONZERO_MARK": "CONSTRUCTED_FINITE",
            "RELATIVE_ORBIT_EDGE_TWO_PRIMARY": "Z_OVER_2_PLUS_Z_OVER_4",
            "RELATIVE_ORBIT_ORDER2_MARK": "9_TIMES_Z",
            "FINITE_ALGEBRAIC_MOHP_COMPARISON_MAPS": "CONSTRUCTED",
            "K2_ROY_ANALYTIC_OWNER": "MISSING",
            "ADMISSIBLE_ANALYTIC_MOHP": "OPEN",
            "RAW_ROY_CONFLUENT_OBSERVATION_RANK": "FULL_IF_NONRESONANT",
            "RAW_ROY_ROW_HEIGHT_EXPONENT": "6_OVER_5",
            "UNIFORM_ALL_NONZERO_U_RAW_RANK": False,
            "FLOW_COMPATIBLE_U_LOG2_RAW_FULL_RANK": True,
            "WRONSKIAN_SUPPLIES_INDEPENDENT_R_SQUARED_DATA": False,
            "CS2_RAW_OBSERVATION_SUPPLIER": "CONDITIONAL",
            "CS2_LABELLED_GENERALIZED_EIGENJET_SUPPLIER": "OPEN",
            "GLOBAL_EXTERIOR_SPECTRAL_DISCRIMINANT": "PROVED",
            "LOG2_NONRESONANCE_ALL_FINITE_LEVELS": "PROVED",
            "GLOBAL_EXTERIOR_FORMAL_HEIGHT_EXPONENT": 3,
            "GLOBAL_EXTERIOR_WITHIN_FINAL_ALLOWANCE": True,
            "HCIZ_LAMBDA_ZERO_INVERSE_EXPONENT": "18_OVER_5",
            "HCIZ_FACTORIAL_SAME_OBJECT_CANCELLATION": "OPEN",
            "ACTUAL_RE6_DETERMINANT_LINE_ATTACHMENT": "OPEN",
            "FIXED_DIAGONAL_COMPLETE_UNIT_EDGES": "Q14_TO_15_AND_Q18_TO_19",
            "NEW_Z_OVER_8_UNIT_EDGE": "VERIFIED",
            "FIXED_DIAGONAL_LENGTH_TWO_SUCCESS_CHAIN": False,
            "FINITE_STATE_2ADIC_SMITH_TRANSITION": "OPEN",
            "P_REGULAR_SMITH_SEQUENCE": "NOT_PROVED",
            "INFINITE_CONTINUOUS_UNIT_EDGE_FAMILY": "NOT_PROVED",
            "HCIZ_FULL_POSITIVE_SCHUR_GAIN_POWER_MAX": "153_OVER_50",
            "HCIZ_INVERSE_LOG_COST_POWER_LOWER_BOUND": "18_OVER_5",
            "HCIZ_SADDLE_CAN_REACH_FINAL_ALLOWANCE": False,
            "OLD_HNF_TO_RELATIVE_ORBIT_BASED_CHAIN_MAP": "CONSTRUCTED",
            "OLD_HNF_MARK_IMAGE": "9_TIMES_Z_ORDER_2",
            "FUNCTORIAL_HNF_TO_ROY_LABEL_DICTIONARY": "OPEN",
            "K2_GENERAL_SELECTED_PN_OWNER": True,
            "K2_FIXED_TOY_PSTAR_OWNER": False,
            "FINITE_U1_EQUALS_ANALYTIC_ULOG2_FIBER": False,
            "UNIFORM_SELECTED_PN_RELATIVE_EDGE": "OPEN",
            "FINITE_HASSE_IDEAL_ALREADY_HCIZ_NUMERATOR": True,
            "EXISTING_SAME_OBJECT_FN_CANCELLATION": False,
            "NAIVE_CONFLUENT_SHUFFLE_QUOTIENT_INTEGER": False,
            "SIGNED_SHUFFLE_DIVISOR": "WELL_DEFINED_BUT_UNATTACHED",
            "BI_CONFLUENT_HCIZ_OWNER_SPLIT": "OPEN",
            "GLOBAL_RANK_N_FACTORIAL_ENDPOINT": "CONSTRUCTED",
            "LOWEST_SCHUR_CELL_SAME_OBJECT_ATTACHMENT": "PROVED",
            "MAP_TO_LAMBDA_ZERO_EXPONENTIAL_KERNEL_LINE": "CONSTRUCTED",
            "FORMAL_GESD_HAS_UNIVERSAL_F_N_CONTENT": False,
            "LOG2_ALGEBRAIC_P_ADIC_SPECIALIZATION": "UNAVAILABLE",
            "BASED_INTEGRAL_MAP_TO_ACTUAL_FULL_GESD": "OPEN",
            "COMMUTING_THETA_INCREASES_SEMISIMPLE_NODE_SUPPORT": False,
            "DENSE_VIRTUAL_NODE_VANDERMONDE_PENALTY_POWER": "18_OVER_5",
            "PSTAR_TWO_DIRECTIONS_GENERATE_RELATIVE_2_PRIMARY": True,
            "THETA_SMALL_LATTICE_TO_PSTAR_2_PRIMARY_SURJECTION": "OPEN",
            "PSTAR_RELATIVE_QUOTIENT_CAN_OWN_ORDER16_MARK": False,
            "SCHUR_REES_TRUNCATED_TAIL_COMPLEX": "CONSTRUCTED",
            "FULL_SCHUR_REES_TAIL_PERFECT_OVER_Z": False,
            "FULL_SCHUR_REES_TAIL_LOCAL_LENGTH_FINITE": False,
            "SCHUR_REES_CUTOFF_SUPERCRITICAL_THRESHOLD": "N_POWER_27_OVER_40",
            "SCHUR_REES_BASED_MAP_TO_ACTUAL_FULL_GESD": "OPEN",
            "RUBINSTEIN_RH_V2_PAGES": 265,
            "RUBINSTEIN_RH_V2_MAIN_INEQUALITY_M_PROVED_IN_PAPER": False,
            "HEIGHT_TWO_HURWITZ_DIVISIBILITY_PATTERN": "PROVED_IN_LEMNISCATE_MODEL",
            "THETA_SMALL_FAMILY_SLOPE_FOR_RELATIVE_ORBIT": "OPEN",
            "UNIFORM_WINDOW_SUPPLY_AS_SEPARATE_GATE": True,
            "SELECTED_RELATIVE_EDGE_RANK_OPEN": "PROVED",
            "PSTAR_MOD16_CYLINDER_MEETS_ROY_ORIGIN_FILTER": False,
            "FILTERED_MARKED_TEMPLATE_FINITE_T6": "PROVED",
            "FILTERED_SEED_MULTIPLICATION_UNIFORM_IN_T": "PROVED",
            "FILTERED_MARKED_MOD16_TEMPLATE_ALL_DEPTHS": "PROVED",
            "U1_TO_LOG2_INTEGRAL_SMITH_TRANSPORT": False,
            "THETA_SMALL_FAMILY_SLOPE_FINITE_TOOL": "CONSTRUCTED",
            "Q2_SECOND_OVERLAP_SURJECTIVITY_THEOREM": "PROVED",
            "Q2_AFFINE_SELECTION_LOG_LOSS": "log(2s)",
            "ACTUAL_THETA_OVERLAP_INPUT": "OPEN",
            "ROY_TRUE_LOCAL_FORMAL_GROUP": "G_A_TORSOR_X_G_M",
            "ROY_MULTIPLICATIVE_FORMAL_HEIGHT": 1,
            "INTEGRAL_HONDA_HEIGHT2_CONJUGACY": "IMPOSSIBLE",
            "HEIGHT2_ROY_CURRENT_18_OVER_5_GAP_CLOSED": False,
            "ACTUAL_FILTERED_COEFFICIENT_TARGET": "DEFINED",
            "TARGETED_CHARACTER_LARGE_SIEVE_TOOL": "PROVED",
            "CURRENT_DATA_BOUNDS_TARGETED_CHARACTER_MOMENT": False,
            "TARGETED_CHARACTER_AFFINE_SELECTION_LOG_COST": "log(8s)",
            "CURRENT_H12_STYLE_TLS_SUPPLY": "OPEN",
            "AFFINE_CYLINDER_EXACT_INVARIANT": "RHO_G",
            "AFFINE_CYLINDER_HIT_IFF_RHO_G_LE_ONE": "PROVED",
            "MOD16_VOLUME_ENTROPY_COST_SUBCRITICAL": True,
            "POINTWISE_16_POWER_HEIGHT_COST_SUBCRITICAL": False,
            "SAME_PACKET_SHRUNK_BODY_AFFINE_SELECTION": "PROVED",
            "CURRENT_ROY_MOD16_COSET_DISCREPANCY": "OPEN",
            "CURRENT_ORBIT_UNIFORM_TLS_GAP": False,
            "TARGETED_DUAL_BLOCK_DISTANCE_TOOL": "DEFINED",
            "CURRENT_ORBIT_DUAL_RELATIVE_DISTANCE": "O(1/t)",
            "UNIFORM_THETA_BLOCK_CODE_DISTANCE": "OPEN",
            "SHRUNK_PACKET_TARGET_LIFT_SCORE": "DEFINED",
            "SHRUNK_PACKET_RHO_G_LE_TLS": "PROVED",
            "ROY_SHRUNK_PACKET_FULL_MOD2_RANK": "OPEN",
            "ORIGIN_FILTER_MULTIPLICATIVE_IDEAL": "PROVED",
            "MIXER_CREATES_MISSING_AFFINE_INCIDENCE": False,
            "BINARY_CODE_TARGETED_BLOCK_AMPLIFIER": "PROVED",
            "CURRENT_ROY_SMALL_SPANNING_PACKET_IN_SHRUNK_BODY": "OPEN",
            "DIRECT_TARGET_SPAN_COMPILER": "PROVED",
            "DIRECT_TARGET_REQUIRED_SHRINK": "1/(8s)",
            "HIGH_MOMENT_REQUIRED_AFTER_DIRECT_INCIDENCE": False,
            "ACTUAL_H12_SHRUNK_TARGET_SPAN_SUPPLIER": "OPEN",
            "FULL_MOD2_SPAN_IF_LAMBDA_D_LE_2_OVER_CD": "PROVED",
            "LAMBDA_D_DIMENSION_LOSS": "SHARP_UP_TO_ENDPOINT",
            "ARBITRARY_VOLUME_IMPLIES_FULL_MOD2_SPAN": False,
            "FULL_MOD2_SPAN_IMPLIES_TARGET_MOD16_HIT": False,
            "TARGET_ADAPTED_FIXED_RANK_SIX_BLOCK": "PROVED",
            "TARGET_BLOCK_COEFFICIENT_HEIGHT_UNIFORM": 21,
            "LEVEL_LOCAL_COMPLEMENT_PRIMORIAL_INDEX": "PROVED",
            "EXPLICIT_TARGET_BLOCK_IS_ROY_SMALL_OWNER": False,
            "QR_FITS_ACTIVE_ROY_BOX_AT_DEPTH_TN": False,
            "MINIMUM_ACTIVE_W_DEGREE_EXPONENT": "3/20",
            "GROWING_W_HERMITE_PADE_CAPACITY_AVAILABLE": True,
            "GROWING_W_STABLE_RELATIVE_SMITH_MARK": "OPEN",
            "LITERAL_ZR_K3_IS_ACTUAL_ROY_SMALL_OWNER": False,
            "ACTUAL_ROY_SMALL_PACKET_HITS_TEMPLATE_MOD16": "OPEN",
            "TRANSPOSE_L1_EQUALS_POLAR_SUPPORT": "PROVED",
            "TARGET_POISSON_INCIDENCE_CRITERION": "PROVED",
            "CURRENT_K_OVER_8S_MOD16_INCIDENCE": "OPEN",
            "HURWITZ_NULL_MASK_ALL_ORIGIN_JETS_MOD16": "PROVED",
            "BOCKSTEIN_LIFT_CRITERION": "PROVED",
            "MULTIPLICATIVE_MASK_ACTIVE_BUDGET": "INSUFFICIENT",
            "CONGRUENCE_CONSTRAINED_HERMITE_PADE_ACTIVE_LIFT": "OPEN",
            "THETA_SIMULATED_MULTIPLICITY_KIND": "CHAINED_LOCAL_VALUATION",
            "THETA_SIMULATED_MULTIPLICITY_IS_GEOMETRIC": False,
            "THETA_SAME_MAP_IDENTIFICATION": "OPEN_FOR_SCHANUEL",
            "FIRST_POSITIVE_NET_ROY_MOD16_THETA_LEVEL": "OPEN",
            "SINGLELEVEL_INCIDENCE_CONSTANT": "KAPPA16",
            "ACTIVE_KAPPA16_LE_1_OVER_8S": "OPEN",
            "RESIDUE_ADAPTED_MARKED_TEMPLATE": "PROVED",
            "EXACT_ORDER_PLUS_SHORT_HEIGHT_IMPLIES_ROY_HALO": "PROVED",
            "MARKED_AFFINE_SIEGEL_BOUND": "OPEN",
            "FINITE_DIFFERENCE_STIRLING_NORMAL_FORM": "PROVED",
            "BOCKSTEIN_OBSTRUCTION_IS_2_PRIMARY": "PROVED",
            "ACTIVE_HURWITZ_CLASS_UNIFORM_VANISHING": "OPEN",
            "ADELIC_SIEGEL_DIRECTLY_PROVES_MARKED_AFFINE_MINIMUM": False,
            "MARKED_LAST_MINIMUM_SYNTHESIS_LEMMA": "PROVED",
            "MOD2_LAST_MINIMUM_SUFFICIENT_BOUND": "1/(Cd)",
            "MOD16_LAST_MINIMUM_SUFFICIENT_BOUND": "1/(8Cd)",
            "ACTUAL_ROY_ALL_QUOTIENT_SLOPE_BOUND": "OPEN",
            "DIRECT_LANGLANDS_AUTOMORPHIC_REALIZATION": False,
            "GENERIC_INHOMOGENEOUS_SIEGEL_ACTIVE_EXPONENT": "27/10",
            "GENERIC_INHOMOGENEOUS_SIEGEL_SUFFICIENT": False,
            "STIRLING_LAYER_2PRIMARY_CONTENT_BOUND": "PROVED",
            "ACTIVE_V2_MAXIMAL_MINOR_CONTENT": "T^2/(8(B+1))+O(T)",
            "BOMBIERI_VAALER_BAD_CODIMENSION_EXPONENT": "17/10",
            "HEREDITARY_PRIMITIVE_PLUECKER_SLOPE": "OPEN",
            "MAHLER_RATIONAL_PROFILE_PERFECTNESS": "PROVED",
            "DIRECT_PROFILE_LOG_HEIGHT_POWER": "27/10",
            "TWO_SATURATED_PROFILE_PACKET": "OPEN",
            "BOST_JET_FILTERED_AVERAGE_SLOPE": "PROVED",
            "BOST_ALL_HN_QUOTIENT_DETECTION": "OPEN",
            "CONDENSED_DERIVED_BOCKSTEIN_BOOKKEEPING": "PROVED",
            "CONDENSED_NEW_EFFECTIVE_HEIGHT_GAIN": False,
            "VALUATED_MATROID_EXCHANGE_TO_ALL_QUOTIENT": False,
            "LORENTZIAN_HODGE_TO_ALL_QUOTIENT": False,
            "HEREDITARY_FORCED_BASIS_MARGIN_TAU": "DEFINED",
            "ACTIVE_ROY_GAUGE_FIXED_TAU_BOUND": "OPEN",
            "RAW_JET_MOD2_RANK_ACTIVE": 4,
            "RAW_PROFILE_ODD_PLUECKER_CHART": "IMPOSSIBLE",
            "PRIMITIVE_ODD_COORDINATE_MINOR_CRITERION": "PROVED",
            "PRIMITIVE_SUPPORT_EXCHANGE": "OPEN",
            "ACTIVE_TWO_SATURATED_SHORT_PACKET": "OPEN",
            "MINIMUM_2ADIC_BASIS_PARITY_PACKET": "PROVED",
            "PRIMITIVE_SUPPORT_EXCHANGE_REQUIRED_FOR_EXISTENCE": False,
            "ROY_METRIZED_MINIMUM_BASIS": "OPEN",
            "HEREDITARY_2SATURATED_FRAME_EXISTENCE": "PROVED",
            "COHERENT_METRIZED_HN_FRAME": "OPEN",
            "ACTUAL_JET_CRITICAL_HEREDITARY_TAU": "PROVED",
            "UNIFORM_SUBCRITICAL_HEREDITARY_TAU": False,
            "ADAPTED_HN_FLAG": "OPEN",
            "REAL_EXPONENTIAL_CHEBYSHEV_ZERO_BOUND": "PROVED",
            "NAIVE_STEPANOV_CHAR0_MULTIPLICITY_SURPLUS": "NONE",
            "ARITHMETIC_STEPANOV_COMPRESSION": "OPEN",
            "ADJACENT_PRIMITIVE_SUPPORT_EXCHANGE": False,
            "PROFILE_BOCKSTEIN_CLOSURE_EQUALS_2SATURATION": "PROVED",
            "FINITE_GLOBAL_HALF_SUM_REPAIR": "PROVED",
            "ACTIVE_UNIFORM_2SATURATION_DEPTH": "OPEN",
            "HEREDITARY_ADAPTED_HN_BOCKSTEIN_PACKET": "OPEN",
            "TAIL_JET_ALL_DIRECTION_DETECTION": "PROVED",
            "TAIL_JET_AVAILABLE_HEIGHT_POWER": "9/5",
            "TOTAL_POSITIVITY_IMPLIES_NEAR_SEMISTABILITY": False,
            "LOCAL_PACKET_HN_TRANSPORT": "DEFINED",
            "LOCAL_PACKET_HN_TRANSPORT_SUPPLIED": False,
            "CONSECUTIVE_LOCAL_KERNELS_GENERATE_F_OVER_Q": "PROVED",
            "INTEGRAL_LOCAL_COKERNEL_IS_SMITH_TORSION": "PROVED",
            "LOCAL_TRANSFER_GROUP_CONTENT_RATIO": "PROVED",
            "MINIMAL_LOCAL_WINDOW_BV_HEIGHT_POWER": "3/2",
            "MESOSCOPIC_WINDOW_BV_POWER_AT_BETA_11_OVER_20": "19/20",
            "SLIDING_WINDOW_MIN_SLOPE_TRANSFER": "PROVED",
            "RESIDUE_SERRE_DUAL_KERNEL_MODEL": "PROVED",
            "HN_DUAL_PROJECTION_REFORMULATION": "PROVED",
            "SOBOLEV_CHRISTOFFEL_PROJECTOR_MODEL": "PROVED",
            "RANK_ONE_EXACT_SEMISTABILITY": False,
            "CAUCHY_BINET_RANK_ONE_DEFECT_POWER": "27/10",
            "MESOSCOPIC_WINDOW_NEAR_SEMISTABILITY": "OPEN",
            "MINIMUM_BASIS_PACKET_PRESERVES_MOD16": "PROVED",
            "FUNDAMENTAL_PACKET_BOUNDED_RATIONAL_INVERSE": "PROVED",
            "SHORT_MINIMUM_BASIS_FLAG_SUFFICIENT": "PROVED",
            "MINIMUM_BASIS_ALONE_CONTROLS_HEIGHT": False,
            "CONSECUTIVE_BALANCED_TOP_POTENTIAL": "SUBCRITICAL",
            "CONSECUTIVE_BALANCED_COEFFICIENT_SHORT": False,
            "ACTIVE_ADELIC_EQUILIBRIUM_PROFILE": "OPEN",
            "ARCSINE_ENDPOINT_EQUILIBRIUM_POWER": "21/20",
            "THETA_EQUILIBRIUM_CRITICAL_SMOOTHING_POWER": "1/20",
            "THETA_INTERLACED_EQUILIBRIUM_LAYERS": "OPEN",
            "INTEGER_ARCSINE_LOW_ORDER_LOAD_LAYERS": "PROVED",
            "LOW_ORDER_LAYERS_IN_ACTIVE_ORDER_T_KERNEL": False,
            "THETA_PREFIX_COMPOSITION_TO_ORDER_T": "OPEN",
            "THETA_EQUILIBRIUM_SAME_MAP_RETURN": "OPEN",
            "THETA_PRODUCT_ADDS_ORDERS": "PROVED",
            "THETA_PRODUCT_COMPRESSES_HEIGHT": False,
            "EXP_GRAPH_GROUP_ENDOMORPHISM_AMPLIFIES_ORDER": False,
            "FROBENIUS_LIKE_THETA_ENDOMORPHISM": "OPEN",
            "ORDINARY_L_PREFIX_COMPOSITION_TO_JT": "EXACT",
            "PREFIX_COMPOSITION_RANK_COMPRESSION": "NONE",
            "ARCSINE_PRODUCT_STRICT_EXPONENT_WINDOW": "EMPTY",
            "FOURIER_MOMENT_JET_IDENTIFICATION": "PROVED",
            "PARSEVAL_COEFFICIENT_METRIC_IDENTIFICATION": "PROVED",
            "BLACKBOX_TURAN_NAZAROV_SUPPLIES_O_N_HN_DEFECT": False,
            "HARMONIC_MESOSCOPIC_NEAR_SEMISTABILITY": "OPEN",
            "AUTOMORPHIC_REALIZATION_OF_ACTUAL_JET_PACKET": "OPEN",
            "DIAGONAL_BINOMIAL_TENSOR_REALIZATION": "PROVED",
            "DIAGONAL_COORDINATE_LATTICE_PRIMITIVE": "PROVED",
            "DIAGONAL_TENSOR_IS_SL2_SUBMODULE": False,
            "SU2_METRIC_EQUALS_ROY_METRIC": False,
            "LOWER_POLE_HARMONIC_CORRECTION": "EXACT",
            "SU2_PRIMITIVE_VOLUME_LOWER_BOUND": "OPEN",
            "PARAMETER_FREE_SUBLINEAR_TRANSFER_EXPONENT": False,
            "FINITE_DIFFERENCE_LOG_TOEPLITZ_RECURSION": "PROVED",
            "BOCKSTEIN_DEPTH_EQUALS_DELTA2": "PROVED",
            "POST_CLOSURE_MOD16_MARKER_TRANSPORT": "PROVED",
            "MESOSCOPIC_DELTA2_LOGD_O_N": "OPEN",
            "FULL_RANK_IMPLIES_LOGARITHMIC_DELTA2": False,
            "FIXED_ODD_M_SQUARE_FAMILY_LINEAR_DELTA2": "PROVED",
            "THREEFOLD_REDUNDANCY_ODDNESS": "CONJECTURAL_FINITE_EVIDENCE",
            "UNIVERSAL_PRIMITIVE_PROJECTION_LOWER_BOUND": "1/COVOL_L",
            "HN_RANK_PROPORTIONAL_PROJECTION_GAIN": "OPEN",
            "BIVARIATE_SOBOLEV_GRAM_SYMBOL": "PROVED",
            "DERIVATIVE_NODE_FACTOR_SEPARATION": "PROVED",
            "EXACT_BOUNDARY_NUMERATORS_RETAINED": "PROVED",
            "DOUBLE_DISPLACEMENT_RANK_AT_MOST_FOUR": "PROVED",
            "FINITE_SECTION_CHRISTOFFEL_INVERSE_ASYMPTOTICS": "OPEN",
            "FULL_PRINCIPAL_PART_TOEPLITZ_SYMBOL": "EXACT",
            "SAME_ROY_METRIC_SOBOLEV_GRAM": "EXACT",
            "BLOCK_CHRISTOFFEL_PROJECTOR": "EXACT",
            "ADJACENT_NODE_FRACTION_FREE_RELATION": "EXACT",
            "MINIMAL_EXACT_LAYERWISE_STATE_DIMENSION": ">=m",
            "FIXED_SIZE_RH_UNIFORMLY_BOUNDED_JUMP_COMPLEXITY": "NOT_PROVIDED",
            "BOUNDARY_MATRIX_UNIFORMLY_GLMZ": False,
            "PRIMITIVE_EXTERIOR_VOLUME_LOWER_BOUND": "OPEN",
            "HIGH_RANK_GAMMA_GREATER_THAN_17_OVER_10": "CLOSED",
            "ADJACENT_TRANSFER_PRESERVES_PRIMITIVITY": False,
            "CLOSED_LOCAL_BLOCK_RECURRENCE_FOR_M_J": False,
            "RANK_FOUR_SURVIVES_EXTERIOR_POWER_UNIFORMLY": False,
            "LOW_AND_MEDIUM_RANK_NEAR_SEMISTABILITY": "OPEN",
            "FULL_JET_GENERIC_CAPACITY_LOSS_POWER": "27/10",
            "GENERIC_CAPACITY_CLOSES_LOW_MEDIUM_RANKS": False,
            "STRUCTURED_FILTERED_JET_CAPACITY_FACTORIZATION": "OPEN",
            "UNIFORM_QUOTIENT_THETA_BOUND": "REDUCED_TO_FULL_DUAL",
            "CAPACITY_TAIL_ARITHMETIC_DISCREPANCY": "BYPASSED_BY_FULL_DUAL_THETA",
            "TRUNCATED_HN_TAIL_LARGE_DEVIATION": "OPEN",
            "FULL_DUAL_THETA_IMPLIES_ALL_QUOTIENT_BOUNDS": "PROVED",
            "RANK_ONE_NEAR_SEMISTABILITY_IMPLIES_ALL_EXTERIORS": "PROVED",
            "JET_THETA_LOCAL_CLT_IDENTITY": "EXACT",
            "STRUCTURED_FOURIER_MINOR_ARC_ESTIMATE": "OPEN",
            "WRAPPED_INVERSE_ACTIVE_SCALE_EQUIVALENT_TO_RANK_ONE": "PROVED",
            "SMITH_EXACT_PERIODS_REMOVE_SECONDARY_ARCS": False,
            "FALLING_FACTORIAL_CLEARING_IS_SUBCRITICAL": False,
            "ACTIVE_RANK_ONE_NEAR_SEMISTABILITY": "OPEN",
            "LOCAL_SHORT_SUBSPACE_CODIMENSION_POWER": "17/10",
            "LOCAL_FIRST_M_MINIMA_LOG_POWER": "19/20",
            "FULL_LOCAL_WINDOW_TRANSLATES_SPAN_GLOBAL_KERNEL": "PROVED",
            "SHORT_PACKET_GLOBAL_SPAN_IS_TRUNCATED_TOEPLITZ_RANK": "PROVED",
            "Z_W_A_REFLECTION_CLOSURES_FORCE_FULL_CHANNEL_RANK": False,
            "FILTRATION_BREAKING_B_OPERATOR": "PROVED",
            "B_ITERATION_CLOSES_ACTIVE_CHANNEL_DEFECT": False,
            "SCALAR_M_X_DELTA_R_SUBLINEAR_DEGREE_BREAKER": "IMPOSSIBLE",
            "STABLE_MISSING_CHANNEL_POWER": "23/20",
            "TWO_OVERLAPPING_FULL_RANK_WINDOWS_SPAN_GLOBAL_KERNEL": "PROVED",
            "MINIMAL_WINDOW_RECONSTRUCTION_HEIGHT_POWER": "27/20",
            "EXCEPTIONAL_STATE_OBSERVABILITY": "OPEN",
            "JET_KERNEL_TRANSLATION_CONVOLUTIONAL_CODE": "PROVED",
            "FORNEY_INDICES": "floor(T/m),ceil(T/m)",
            "FORNEY_SHIFTS_FORM_FINITE_Q_BASIS": "PROVED",
            "CANONICAL_FORNEY_HEIGHT_POWER": "27/20",
            "ACTIVE_PRIMITIVE_FORNEY_HEIGHT_O_N": "IMPOSSIBLE_AT_MINIMAL_WINDOW",
            "MIXED_ZX_R_CHANNEL_BREAKER": "ANALYTICALLY_PROVED",
            "MIXED_ZX_BREAKER_DENOMINATOR_LOG": "Theta(r)",
            "SPECIAL_CONGRUENCE_SHORT_PACKET_TOEPLITZ_RANK": "OPEN",
            "MINIMAL_WINDOW_LOG_COVOLUME_OVER_RANK": "Omega(T)",
            "MINIMAL_WINDOW_EXP_O_N_FRAME": "IMPOSSIBLE",
            "MINIMAL_FORNEY_ROUTE_STATUS": "CLOSED_NEGATIVE",
            "ONE_BREAKER_TOEPLITZ_RANK_DEFICIT": "(r-1)B+m-T",
            "ACTIVE_ONE_BREAKER_SPECIAL_PACKET_FULL_RANK": False,
            "ACTIVE_MULTIBREAKER_FINITE_BEZOUT_CERTIFICATE": "OPEN",
            "ACTIVE_TWO_BREAKER_MULTIPLIER_DIMENSION_SCREEN": "PASSES",
            "LOCAL_CODIMENSION_BOUNDS_FORCE_OBSERVABILITY": False,
            "ALIGNED_EXCEPTION_FOR_ANY_FINITE_WINDOW_SET": "PROVED",
            "CROSS_WINDOW_SHORT_SPACE_OBSERVABILITY": "OPEN",
            "FIXED_TOTAL_ORDER_NEWTON_MATCHING": "CLASSIFIED",
            "ONE_DIAGONAL_PROVES_THREEFOLD_REDUNDANCY": False,
            "THREEFOLD_PROOF_REQUIRES_CROSS_DIAGONAL_BOCKSTEIN": True,
            "MIDDLE_ORDER_TAYLOR_BREAKER_TRANSVERSE_DEFICIT": "r",
            "NATURAL_DOUBLE_BREAKER_FULL_TOEPLITZ_RANK": False,
            "CANONICAL_FIXED_THRESHOLD_OBSERVABILITY": False,
            "ACTIVE_SHELL_OBSERVABILITY_MINOR": "OPEN",
            "FIRST_ADDITIVE_OVERRUN_LITERAL_LATTICE_EQUALITY": "PROVED",
            "SECOND_BOCKSTEIN_FAN": "PROVED",
            "SPENCER_NORMAL_COUPLER_TRANSVERSE_ESCAPE": "PROVED_IN_STABLE_RANGE",
            "SPENCER_ACTIVE_TYPED_SUBCRITICAL_HEIGHT": "OPEN",
            "SINGLE_SPENCER_FULL_TOEPLITZ_RANK": False,
            "MULTI_MULTIPLIER_MATRIX_SPENCER_REQUIRED": True,
            "SHELL_OBSERVABILITY_EXACT_ESCAPE_THRESHOLD": "PROVED",
            "DETERMINANT_MEAN_CONTROLS_ESCAPE_RADIUS": False,
            "HIGHER_BOCKSTEIN_H2_Z2_CONTRACTION": "PROVED",
            "MAXIMAL_DIFFERENCE_H3_FAN_2SATURATED": False,
            "SECOND_NONMAXIMAL_DIFFERENCE_FAN": "OPEN",
            "GENERAL_INHOMOGENEOUS_SIEGEL_CLOSES_SPENCER_HEIGHT": False,
            "PRISMATIC_STRUCTURE_ON_LITERAL_JETS": "NOT_CONSTRUCTED",
            "DIRECT_EXTERNAL_RHO_OBS_SUPPLIER": "NOT_FOUND",
            "JET_ARITHMETIC_UNIMODULAR_COMPLETION": "OPEN",
            "SPENCER_R_NORMALIZED_GAIN_JETS_NECESSARY": False,
            "SPENCER_MINIMUM_GAIN_EXISTENCE_ROWS": "T+1",
            "H3_LITERAL_SMITH_EQUALITY_Q4_TO_Q8": "VERIFIED",
            "H3_GLOBAL_HERMITE_PADE_STAIRCASE_FORMULA": "OPEN",
            "MATRIX_SPENCER_ACTUAL_RATIONAL_FULL_RANK": "TRUE_IN_EXPLICIT_CASE",
            "DIRECT_INTEGRAL_MATRIX_SPENCER_SUBCRITICAL_HEIGHT": False,
            "TRANSVERSE_PRIMORIAL_DIVISIBILITY": "PROVED",
            "RATIONAL_SPENCER_SOURCE_CONTENT_CANCELLATION": "OPEN",
            "NEWTON_DERIVATIVE_LOG_CONVOLUTION": "PROVED",
            "INTEGER_ENDPOINT_IFF_INTEGER_LOG_HPADE_IDENTITY": "PROVED",
            "H3_LITERAL_INTEGRAL_ABSORPTION_Q4_TO_Q20": "VERIFIED",
            "GENERAL_H3_INTEGRAL_ENDPOINT_THEOREM": "OPEN",
            "GENERAL_H3_SUBCRITICAL_CERTIFICATE_HEIGHT": "OPEN",
            "DERIVATIVE_CONTENT_CANCELLATION_EXISTS": True,
            "DERIVATIVE_CONTENT_CANCELLATION_COMPLETE": False,
            "RATIONAL_SPENCER_FIRST_RESIDUAL_INDEX": 4,
            "RATIONAL_SPENCER_RESIDUAL_PRIMARY": 2,
            "ASYMPTOTIC_COMBINED_SMITH_PROFILE": "OPEN",
            "EXPLICIT_PRIMORIAL_DUAL_VECTOR": "PROVED",
            "ACTIVE_RANK_ONE_NEAR_SEMISTABILITY": "FALSE_FOR_DECLARED_RAW_LATTICE",
            "ACTIVE_SHORT_PACKET_TOEPLITZ_CONTROLLABILITY": "FALSE_AT_TARGET_HEIGHT",
            "CURRENT_RAW_LATTICE_ARCHIMEDEAN_ROUTE": "CLOSED",
            "DIVIDED_WEIGHTED_REPLACEMENT_GATE": "REQUIRES_FULL_NEW_OWNER_AUDIT",
            "MODULAR_BOCKSTEIN_SMITH_VALUATION_ALGORITHM": "VERIFIED",
            "ORDINARY_THRESHOLD_TABLE_M2_TO_M12": "VERIFIED_ON_STATED_RANGE",
            "H3_ODDNESS_WITHOUT_Q_LOWER_BOUND": False,
            "ORDINARY_AND_HASSE_THRESHOLDS_IDENTICAL": False,
            "UNIFORM_CLOSED_THRESHOLD_FORMULA": "OPEN",
            "INTEGER_SEED_SHIFT_LEMMA": "PROVED",
            "Q4_TO_Q23_ALL_M_INTEGER_LOG_HPADE_IDENTITY": "PROVED",
            "ORDINARY_CERTIFICATE_LOG_HEIGHT_LINEAR_IN_M": "PROVED",
            "ALL_Q_PARAMETERIZED_INTEGER_STAIRCASE": "OPEN",
            "SAME_POLYNOMIAL_ADELIC_OWNER_CHANGE_CANNOT_ESCAPE": "PROVED",
            "DIVIDED_NEWTON_X_OWNER_FEASIBILITY": "BEST_OF_THREE_BUT_FALSE",
            "TRUE_ESCAPE_REQUIRES_NEW_AUXILIARY_FUNCTION_SPACE": True,
            "KER_ELL_ONLY_ROY_CONSUMER": "OPEN",
            "EXPONENTIAL_CONFLUENT_PADE_EQUIVALENCE": "PROVED",
            "PERFECT_SYSTEM_IMPLIES_PRIMITIVE_INTEGER_SEED": False,
            "Q4_TO_Q41_ALL_M_INTEGER_LOG_HPADE_IDENTITY": "PROVED",
            "ALL_S_PRIMITIVE_CONTENT_FORMULA": "PROVED_AS_RESIDUE_DENOMINATOR_LCM",
            "SEED_LOG_HEIGHT_LITTLE_O_ACTIVE_ORDER": "OPEN",
            "OBSTRUCTION_PRIMES_STRICTLY_BELOW_S": "PROVED",
            "UNIFORM_QUADRATIC_PRIMITIVE_ORDER_LOWER_BOUND": "OPEN",
            "PRIMORIAL_ROW_IDENTITY_KA": "PROVED",
            "ONE_LEVEL_TRANSVERSE_RANK_CRITERION": "PROVED",
            "ACTIVE_BULK_DIMENSION_AFTER_REMOVAL": "N^(9/5+o(1))",
            "ACTIVE_PROVED_BAD_HN_FLAG_RANK": "N^(6/5+o(1))",
            "KER_ELL_ONLY_ROY_CONSUMER": "INSUFFICIENT",
            "CODIMENSIONAL_MARKED_INCIDENCE": "OPEN",
            "FIXED_K_GROWING_R_UNIFORM_RANK": "PROVED_UNDER_EXPLICIT_CRITERION",
            "ACTIVE_PROVED_SHORT_DUAL_BATCH": "KR_FOR_R_EQUALS_o_T_OVER_LOG_T",
            "ACTIVE_R_EQUALS_THETA_T_SHORT_HN_BATCH": "NOT_PROVED",
            "MOD_P_ENDPOINT_AUGMENTATION_NO_RANK_JUMP": "PROVED",
            "P_LOCAL_NONOBSTRUCTION_THROUGH_LS": "PROVED",
            "TAYLOR_SMITH_ENDPOINT_VALUATION_BOUND": "PROVED",
            "UNIFORM_POSITIVE_C_QUADRATIC_PRIMITIVE_ORDER": "OPEN",
            "ACTIVE_FRONTIER_DIRECTION_COUNT": "Theta(T)",
            "DELETE_ONLY_LEVEL1_m_OVER_LOGN": "INSUFFICIENT",
            "FULL_FRONTIER_EXACT_BULK_DETERMINANT": "OPEN_GRAM_ANGLES_MISSING",
            "GOOD_CLASS_MODULAR_INCIDENCE_IN_AUGMENTED_KERNEL": "PROVED",
            "ACTIVE_UNIFORM_AUGMENTED_BOCKSTEIN_VANISHING": "OPEN",
            "GOOD_CLASS_INCIDENCE_EQUALS_ROY_SMALL_HITTING": False,
            "KERNEL_COVOLUME_SCHUR_SMITH_FORMULA": "PROVED",
            "ORTHOGONALIZED_RHO_OVER_G_PRODUCT": "PROVED",
            "TARGET_TWO_SIDED_T2_OVER_LOGT_BOUND": "OPEN",
            "POWER_OF_TWO_ENDPOINT_MULTIPLIER_EXACTLY_ONE": "PROVED",
            "P2_INFINITE_QUADRATIC_LOCAL_SUBSEQUENCE": "PROVED",
            "GLOBAL_PRIMITIVE_QUADRATIC_SUBSEQUENCE": "OPEN",
            "VARIABLE_GOOD_AFFINE_FAMILY": "PROVED",
            "AFFINE_BOCKSTEIN_CANCELLATION_UNIFORM_ACTIVE": "OPEN",
            "DYADIC_BLOCK_SQUARE_BUDGET": "Theta(T^2/log_T)",
            "BLOCK_O_q2_SUPPLIER_IMPLIES_TARGET": "PROVED_CONDITIONALLY",
            "FC_PLUS_GG_ALONE_IMPLIES_SCHANUEL": False,
            "UNIFORM_ACTUAL_RELATION_REALIZATION": "OPEN",
            "ACTUAL_ARBITRARY_RELATION_PRIMITIVE_OWNER_SPLIT": "OPEN",
            "SAME_OBJECT_PRODUCTION_HASSE_ROY_ATTACHMENT": "OPEN",
            "ABSOLUTE_ELEMENTARY_DROC_AFTER_TYPED_INPUTS": "PROVED",
            "FINAL_ROY_SCHANUEL_ASSEMBLY": "OPEN",
            "FITTING_BOCKSTEIN_CRITERION": "PROVED",
            "UNCONDITIONAL_FULL_FRONTIER_SURJECTIVITY": False,
            "ACTIVE_SCALE_FULL_FRONTIER_SURJECTIVITY": "OPEN",
            "FIXED_ORDER_TWO_COUNTEREXAMPLE": "PROVED",
            "TRANSLATED_SAME_MARK_ENLARGEMENT": "PROVED_GOOD",
            "TRANSLATED_ACTIVE_FITTING_EQUALITY": "OPEN",
            "NEWTON_ORDER_FLAG_BINARY_LAYERS": "A+B-28",
            "ACTIVE_ORDER_FLAG_LONGITUDINAL_DEFICIT": "T-A-B+O(1)",
            "SPECTRAL_SMITH_MATCHING_BEYOND_ORDER_FLAG": "OPEN",
            "GLOBAL_D_S_FLOOR_HALF_S_SQUARED_EQUALS_ONE": "PROVED",
            "UNIFORM_PRIMITIVE_QUADRATIC_CONSTANT_ONE_HALF": "PROVED",
            "GENERIC_CERTIFICATE_LOG_HEIGHT_O_S4_LOG_S": "PROVED",
            "CERTIFICATE_LOG_HEIGHT_LITTLE_O_ACTIVE_ORDER": "OPEN",
            "GLOBAL_CERTIFICATE_LOG_HEIGHT_O_S2": "PROVED",
            "GLOBAL_CERTIFICATE_LOG_HEIGHT_LITTLE_O_S2": "OPEN",
            "RAW_LINEAR_MULTIAUXILIARY_ROY_EXTERIOR": "PROVED",
            "FIXED_SYMMETRIC_RELATION_LABEL_PLACEMENT": "OPEN",
            "ACTUAL_T4_TOTALIZATION_SURVIVAL": "OPEN",
            "CUTOFF_FREE_PRIME_CONGRUENCE": "PROVED",
            "FULL_SQUAREFREE_PRIMORIAL_DIVISOR": "PROVED",
            "HIGHER_PRIME_POWER_SUCCESSIVE_SMITH_EXCESS": "OPEN",
            "NORMALIZED_SCHUR_ANGLE_EXCESS": "OPEN",
            "FIRST_P2_LIFT_TWISTED_STAIRCASE_IDENTITY": "PROVED",
            "H_P_TWISTED_QUOTIENT_TRANSVERSALITY": "OPEN",
            "GLOBAL_QT_FITTING_OPTIMIZATION": "OPEN",
            "LONGITUDINAL_M_C_SHALLOW_SMITH_MATCH": "PROVED",
            "UNIVERSAL_SHALLOW_SPECTRUM": "1^4,2^4,8^4",
            "AUGMENTED_SHIFTED_WINDOW_FITTING": "OPEN",
            "ALL_CERTIFICATES_CHEBYSHEV_LOG_HEIGHT_OMEGA_S3_2": "PROVED",
            "ALL_CERTIFICATES_LOG_HEIGHT_OMEGA_S2": "OPEN",
            "BARE_DYADIC_LOG_G_OVER_V_O_q2": False,
            "SAME_OBJECT_COUNTEREXAMPLE": "PROVED",
            "CORRECTED_BASELINE_PLUS_q2_THEOREM": "OPEN",
            "POSITIVE_RAW_JET_DESCENT_FOR_ARBITRARY_RELATIONS": False,
            "CONORMAL_CORRECTED_ROY_SMALL_NORMALIZED_COCYCLE": "OPEN",
            "ANTIDIFFERENCE_BOUNDARY_STATE_DIMENSION": "q-1",
            "ADJACENT_GAIN_ONCE_PAID_RECURRENCE": "PROVED",
            "HALFRANK_SATURATED_LAYER_EXCHANGE_LOG_BOUND": "OPEN",
            "BALANCED_PADE_COMMON_ANCHOR": "PROVED",
            "BOUNDARY_STATE_VERTICAL_EDGE_IS_CYCLIC": "PROVED",
            "FULL_BOUNDARY_ONE_LCM_UNDER_HALFRANK": False,
            "HALFRANK_6363_INSTANCE_SCAN": "PASS_EVIDENCE_ONLY",
            "STIRLING_PASCAL_TAIL_RECURRENCE": "PROVED",
            "CONSECUTIVE_PASCAL_WINDOW_UNIMODULARITY": "PROVED",
            "THETA_CASCADE_INTEGRAL_RECURRENCE": "PROVED",
            "INDEPENDENT_FACTOR_ONE_SCALE_CHARGE": False,
            "ENDPOINT_RESIDUAL_IDEAL_FORMULA": "PROVED",
            "CYCLIC_KERNEL_AS_RESIDUAL_IDEAL_QUOTIENT": "PROVED",
            "DUAL_LEADING_COEFFICIENT_FORMULA": "PROVED",
            "HALFRANK_FULL_ENDPOINT_QUOTIENT_FACTORIAL_BOUND": False,
            "HALFRANK_CYCLIC_KERNEL_FACTORIAL_BOUND": False,
            "HASSE_MATRIX_LOG_TOEPLITZ_NORMAL_FORM": "PROVED",
            "COMMON_ROW_FACTOR_ENDPOINT_CANCELLATION": "PROVED",
            "HIGH_JET_ENDPOINT_ZERO_RANGE": "PROVED",
            "CRITICAL_FIRST_TAIL_ENDPOINT_FORMULA": "PROVED",
            "HALF_RANK_FACTORIAL_ENDPOINT_ANNIHILATOR": False,
            "GENERAL_LOG_TOEPLITZ_DETERMINANTAL_DIVISORS": "OPEN",
            "ENDPOINT_GAIN_AS_CYCLIC_TRUNCATION_KERNEL": "PROVED",
            "FLOOR_LOG_ENDPOINT_QUOTIENT_EXPONENT_BOUND": False,
            "CEIL_LOG_ENDPOINT_QUOTIENT_EXPONENT_BOUND": False,
            "PARALLEL_GATE_LEDGER": "PASS",
        }
    )


if __name__ == "__main__":
    main()
