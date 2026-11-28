"""Light exact certificate for the joint mode-colour T2 bundle.

This checker intentionally does not construct the full 45 by 45 compound
order table.  It proves the quotient-degree dimensions, exact adjacent
couplings of the infinitesimal colour action, and the corrected joint-ray
Newton constraint on the previously obstructing two-cycle.
"""

from __future__ import annotations

from itertools import combinations

import sympy as sp

from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J


def rational_order(value, variable):
    if value == 0:
        return -sp.oo
    numerator, denominator = sp.fraction(sp.cancel(value))
    return sp.degree(numerator, variable) - sp.degree(denominator, variable)


def exterior_lie_entry(generator, target, source):
    """Coefficient of e_target in the derivation induced on Lambda^2."""
    a, b = target
    c, d = source
    value = 0
    # J(e_c wedge e_d)=J e_c wedge e_d + e_c wedge J e_d.
    for row in range(generator.rows):
        coefficient = generator[row, c]
        if coefficient and row != d and tuple(sorted((row, d))) == target:
            value += coefficient * (1 if row < d else -1)
    for row in range(generator.rows):
        coefficient = generator[row, d]
        if coefficient and c != row and tuple(sorted((c, row))) == target:
            value += coefficient * (1 if c < row else -1)
    return sp.cancel(value)


def first_nonzero_exterior_coupling(generator, targets, sources):
    for target in targets:
        for source in sources:
            value = exterior_lie_entry(generator, target, source)
            if value != 0:
                return target, source, sp.factor(value)
    raise AssertionError("claimed exterior block is zero")


def main():
    e, _, _, section, _, _ = construct_section()
    kernel = kernel_basis()
    flag = constant_flag_basis()
    moving = sp.diag(sp.Matrix([[1, 0], [e, 1]]), sp.eye(6))
    frame = section.row_join(kernel * flag * moving)
    generator = (
        frame.inv(method="DM") * sp.diag(*UPPER_COL_J) * frame
    ).applyfunc(sp.cancel)

    q_to_k = generator[2:, :2]
    k_to_q = generator[:2, 2:]
    assert q_to_k.rank() == 2
    assert k_to_q.rank() == 2

    # The exact quotient-degree decomposition Lambda^2(Q+K).
    pairs = list(combinations(range(10), 2))
    layers = {
        degree: [pair for pair in pairs
                 if sum(index >= 2 for index in pair) == degree]
        for degree in (0, 1, 2)
    }
    assert tuple(len(layers[d]) for d in (0, 1, 2)) == (1, 16, 28)

    # All four adjacent directions occur exactly.  Therefore no union of the
    # three whole quotient-degree layers, except all of them, is invariant.
    representatives = {
        "0_to_1": first_nonzero_exterior_coupling(
            generator, layers[1], layers[0]),
        "1_to_0": first_nonzero_exterior_coupling(
            generator, layers[0], layers[1]),
        "1_to_2": first_nonzero_exterior_coupling(
            generator, layers[2], layers[1]),
        "2_to_1": first_nonzero_exterior_coupling(
            generator, layers[1], layers[2]),
    }
    # The only non-monomial representative numerator is positive on e>=6.
    hard_value = representatives["1_to_2"][2]
    hard_numerator = sp.fraction(hard_value)[0]
    x = sp.symbols("x", nonnegative=True)
    shifted = sp.Poly(sp.expand(hard_numerator.subs(e, x + 6)), x)
    assert all(coefficient > 0 for coefficient in shifted.all_coeffs())
    section_denominator = 9 * e**4 - 36 * e**3 + 36 * e**2 - 8
    assert all(
        coefficient > 0
        for coefficient in sp.Poly(
            sp.expand(section_denominator.subs(e, x + 6)), x
        ).all_coeffs()
    )

    # Correct the old Newton obstruction.  The exact two-edge cycle has
    # generator orders 2 and 0.  In D_(1+1/j)=I+J/j+..., on a joint ray
    # z=e/j=O(1), each nonidentity edge loses one e-order.  The cycle orders
    # are therefore 1 and -1, sum zero.  A shear with d_4-d_0=1 makes both
    # transformed orders zero, so this cycle no longer forbids boundedness.
    forward = rational_order(generator[4, 0], e)
    backward = rational_order(generator[0, 4], e)
    assert (forward, backward) == (2, 0)
    joint_orders = (forward - 1, backward - 1)
    shear_difference = 1
    balanced = (
        joint_orders[0] - shear_difference,
        joint_orders[1] + shear_difference,
    )
    assert joint_orders == (1, -1)
    assert balanced == (0, 0)

    print({
        "vector_colour_leakage_ranks_q_to_k_k_to_q": (2, 2),
        "exterior_quotient_degree_dimensions": (1, 16, 28),
        "exact_adjacent_layer_couplings": representatives,
        "representative_couplings_nonzero_for_integer_e_ge_6": True,
        "smallest_closed_union_of_whole_degree_layers": 45,
        "old_generator_cycle_orders": (2, 0),
        "joint_ray_cycle_orders_after_1_over_j": joint_orders,
        "balancing_shear_d4_minus_d0": shear_difference,
        "balanced_cycle_orders": balanced,
        "old_diagonal_power_nogo_survives_joint_scaling": False,
        "full_45_by_45_order_table_proved": False,
        "all_B_endpoint_pairing_nonzero_proved": False,
    })


if __name__ == "__main__":
    main()
