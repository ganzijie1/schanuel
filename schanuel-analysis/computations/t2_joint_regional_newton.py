"""Sparse exact Newton audit for the actual 45-dimensional T2 bulk step.

The checker never materialises a 45 by 45 symbolic matrix.  It constructs the
ten-dimensional regular step in the exact moving quotient/kernel frame,
specialises the joint ray by j=e/z, and propagates exact vector valuations to
all exterior constraints.  Newton infeasibility is certified by one exact
exterior self-loop, rather than by expanding all 2025 minors.
"""

from __future__ import annotations

from itertools import combinations

import sympy as sp

from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J
from t2_six_channel_amplitude_audit import rational_order
from t2_weighted_kernel_block import polynomial_kernel_solution


def difference_potential(vertex_count, edges):
    """Solve d_target >= d_source + order by longest-path relaxation."""
    potential = [0] * vertex_count
    predecessor = [-1] * vertex_count
    predecessor_order = [0] * vertex_count
    last_changed = -1
    for _ in range(vertex_count):
        changed = False
        last_changed = -1
        for target, source, order in edges:
            candidate = potential[source] + order
            if potential[target] < candidate:
                potential[target] = candidate
                predecessor[target] = source
                predecessor_order[target] = order
                changed = True
                last_changed = target
        if not changed:
            return tuple(potential), ()
    vertex = last_changed
    for _ in range(vertex_count):
        vertex = predecessor[vertex]
    cycle = []
    start = vertex
    while True:
        source = predecessor[vertex]
        cycle.append((vertex, source, predecessor_order[vertex]))
        vertex = source
        if vertex == start:
            break
    cycle.reverse()
    return None, tuple(cycle)


def leading_coefficient(value, variable):
    if value == 0:
        return sp.Integer(0)
    numerator, denominator = sp.fraction(sp.cancel(value))
    return sp.cancel(
        sp.Poly(numerator, variable).LC() / sp.Poly(denominator, variable).LC()
    )


def main():
    e, z = sp.symbols("e z", nonzero=True)

    section_variable, _, quotient_action, section, _, _ = construct_section()
    section = section.subs(section_variable, e)
    kernel = kernel_basis()
    flag = constant_flag_basis()
    moving = sp.diag(sp.Matrix([[1, 0], [e, 1]]), sp.eye(6))
    frame = section.row_join(kernel * flag * moving)

    kernel_variable, _, _, numerator, denominator = polynomial_kernel_solution()
    numerator = numerator.subs(kernel_variable, e)
    denominator = denominator.subs(kernel_variable, e)
    flagged = (flag.inv() * numerator * flag / denominator).applyfunc(sp.cancel)
    regular_kernel = (
        moving.subs(e, e - 2).inv() * flagged * moving
    ).applyfunc(sp.cancel)
    mode_step = sp.diag(quotient_action, regular_kernel)

    # The colour change is exact.  On j=e/z one has (j+1)/j=1+z/e.
    output_frame = frame.subs(e, e - 2)
    ratio = 1 + z / e
    raw_colour = sp.diag(*[ratio**weight for weight in UPPER_COL_J])
    colour_step = (
        output_frame.inv(method="DM") * raw_colour * output_frame
    ).applyfunc(sp.cancel)
    joint_step = (colour_step * mode_step).applyfunc(sp.cancel)

    vector_orders = {}
    vector_edges = []
    for target in range(10):
        for source in range(10):
            value = joint_step[target, source]
            if value != 0:
                order = int(rational_order(value, e))
                vector_orders[target, source] = order
                vector_edges.append((target, source, order))
    vector_potential, vector_positive_cycle = difference_potential(10, vector_edges)
    assert vector_positive_cycle
    assert sum(edge[2] for edge in vector_positive_cycle) > 0

    pairs = list(combinations(range(10), 2))
    induced_potential = None
    vector_leading = {
        edge: leading_coefficient(joint_step[edge], e) for edge in vector_orders
    }
    exterior_edges = []
    exterior_order_histogram = {}
    tied_leading_cancellations = 0
    exact_leading_orders = 0
    exterior_self_loop_witness = None
    for target_index, target in enumerate(pairs):
        for source_index, source in enumerate(pairs):
            a, b = target
            c, d = source
            first_order = vector_orders.get((a, c), -10**6) + vector_orders.get(
                (b, d), -10**6
            )
            second_order = vector_orders.get((a, d), -10**6) + vector_orders.get(
                (b, c), -10**6
            )
            upper_order = max(first_order, second_order)
            if upper_order < -10**5:
                continue
            # This tropical order is a rigorous upper bound for the exact
            # minor.  When the two product orders differ, or their leading
            # coefficients do not cancel, it is also the exact order.
            exact_at_leading_order = first_order != second_order
            if first_order == second_order:
                first_leading = vector_leading.get((a, c), 0) * vector_leading.get(
                    (b, d), 0
                )
                second_leading = vector_leading.get((a, d), 0) * vector_leading.get(
                    (b, c), 0
                )
                leading_minor = sp.cancel(first_leading - second_leading)
                exact_at_leading_order = leading_minor != 0
                if not exact_at_leading_order:
                    tied_leading_cancellations += 1
            elif first_order > second_order:
                leading_minor = (
                    vector_leading.get((a, c), 0)
                    * vector_leading.get((b, d), 0)
                )
            else:
                leading_minor = -(
                    vector_leading.get((a, d), 0)
                    * vector_leading.get((b, c), 0)
                )
            if exact_at_leading_order:
                exact_leading_orders += 1
            exterior_order_histogram[upper_order] = (
                exterior_order_histogram.get(upper_order, 0) + 1
            )
            exterior_edges.append((target_index, source_index, upper_order))
            if target_index == source_index == 29:
                exterior_self_loop_witness = (
                    pairs[29], upper_order, sp.factor(leading_minor)
                )

    # The tropical supergraph is useful for locating an obstruction.  The
    # reported exterior conclusion below rests on the separately verified
    # nonzero leading coefficient of its self-loop, not on the supergraph.
    exterior_potential, exterior_tropical_positive_cycle = difference_potential(
        45, exterior_edges
    )

    # The old witness is retained as a calibration inside the complete graph.
    assert vector_orders[4, 0] == 1
    assert vector_orders[0, 4] == -1
    assert vector_orders[3, 3] == 1
    assert vector_leading[3, 3] != 0
    assert exterior_self_loop_witness is not None
    assert exterior_self_loop_witness[1] == 1
    assert exterior_self_loop_witness[2] != 0

    print({
        "joint_ray": "j=e/z with fixed nonzero z",
        "vector_nonzero_edges": len(vector_edges),
        "vector_order_range": (min(vector_orders.values()), max(vector_orders.values())),
        "vector_diagonal_shear_exists": vector_potential is not None,
        "vector_positive_cycle": vector_positive_cycle,
        "vector_positive_cycle_order": sum(edge[2] for edge in vector_positive_cycle),
        "vector_self_loop_3_leading": sp.factor(vector_leading[3, 3]),
        "exterior_tropical_constraints": len(exterior_edges),
        "exterior_tropical_order_histogram": dict(sorted(exterior_order_histogram.items())),
        "exterior_constraints_exact_at_leading_order": exact_leading_orders,
        "tied_leading_cancellations_with_strictly_lower_exact_order": tied_leading_cancellations,
        "induced_exterior_shear": induced_potential,
        "exterior_tropical_shear_exists": exterior_potential is not None,
        "exterior_tropical_positive_cycle": exterior_tropical_positive_cycle,
        "exact_exterior_self_loop_witness": exterior_self_loop_witness,
        "arbitrary_exact_exterior_diagonal_shear_exists": False,
        "whole_layer_closure_implies_irreducibility": False,
        "top_cap_controlled_by_bulk_shear": False,
        "defect_recovery_controlled_by_bulk_shear": False,
        "bottom_cap_controlled_by_bulk_shear": False,
        "all_B_endpoint_pairing_nonzero_proved": False,
    })


if __name__ == "__main__":
    main()
