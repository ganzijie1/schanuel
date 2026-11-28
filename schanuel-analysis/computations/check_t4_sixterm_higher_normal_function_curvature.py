#!/usr/bin/env python3
"""Type audit for the six-term higher-normal-function curvature route."""

cohomological_degree = 3
tate_twist = 3
kernel_cohomology_degree = cohomological_degree - 1
kernel_pure_weight = kernel_cohomology_degree
kernel_twisted_weight = kernel_pure_weight - 2 * tate_twist

assert kernel_cohomology_degree == 2
assert kernel_twisted_weight == -4

ordinary_biextension_kernel_weight = -1
assert kernel_twisted_weight != ordinary_biextension_kernel_weight

required_weights = (0, -2, -4, -6)
required_ranks = (1, 2, 2, 1)
assert required_weights[2] == kernel_twisted_weight
assert required_ranks[1] == required_ranks[2] == 2

status = {
    "one_global_class_can_have_rank2_infinitesimal_invariant": True,
    "coordinate_symbol_extension_kernel_weight": kernel_twisted_weight,
    "ordinary_weight_minus1_biextension_applies_directly": False,
    "required_selfdual_weights": required_weights,
    "required_selfdual_ranks": required_ranks,
    "weight_minus2_dual_layer_constructed": False,
    "four_step_selfdual_completion_constructed": False,
    "mahler_hessian_identified_with_higher_height": False,
    "schanuel_proved": False,
    "audit": "SIXTERM_HIGHER_NORMAL_FUNCTION_TYPE_PASS",
}

for key, value in status.items():
    print(f"{key.upper()}: {value}")
