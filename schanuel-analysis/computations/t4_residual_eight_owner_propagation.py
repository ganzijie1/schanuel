"""Owner propagation for the terminal order-eight R jet class."""

from __future__ import annotations

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

from t4_canonical_homology_matched_core import transitions
from t4_consumer_extension_ext_lift import extension_data
from t4_literal_consumer_augmentation import repaired_production
from t4_minimal_odd_corner_incidence_audit import EIGHT_BOUNDARY_TEMPLATE


# In the next window the preceding terminal class has order two.  This fixed
# q=2 template bounds 2*e_(3,1,2); translate it by q-1 for q->q+1.
TWO_BOUNDARY_NEXT_TEMPLATE = {
    (0, 0, 0): -48, (0, 0, 1): 51, (0, 0, 2): 108,
    (0, 1, 0): 48, (0, 1, 1): -51, (0, 1, 2): -108,
    (1, 0, 0): -4, (1, 0, 1): -20, (1, 0, 2): 30,
    (1, 1, 0): 4, (1, 1, 1): -28, (1, 1, 2): 21,
    (2, 0, 1): -2, (2, 0, 2): 2,
    (2, 1, 1): -2, (2, 1, 2): 2,
    (0, 0, 3): -4, (0, 0, 4): -12,
    (0, 0, 5): -27, (0, 1, 3): 77,
}


def labelled_vector(columns, template, shift):
    vector = sp.zeros(len(columns), 1)
    for (degree, mode, order), coefficient in template.items():
        label = (degree + shift, mode, order)
        assert label in columns
        vector[columns.index(label), 0] += coefficient
    return vector


def top_witness(q: int):
    rows, columns, differential = repaired_production(q, "R")
    witness = labelled_vector(columns, EIGHT_BOUNDARY_TEMPLATE, q - 1)
    unit = sp.zeros(len(rows), 1)
    unit[rows.index((q + 2, 1, 2)), 0] = 1
    assert differential * witness == 8 * unit
    return rows, columns, sp.Matrix(differential), witness, unit


def owner_transition(q: int) -> dict[str, object]:
    left = extension_data(q, "R")
    right = extension_data(q + 1, "R")
    for item in (left, right):
        item["data"]["h"] = item["h"]
        item["data"]["j0"] = item["j0"]
    source_map, target_map, _, _ = transitions(left["data"], right["data"])

    left_rows, left_columns, left_d, left_witness, left_unit = top_witness(q)
    right_rows, right_columns, right_d, _, _ = top_witness(q + 1)
    assert left_rows == list(left["data"]["rows"])
    assert right_rows == list(right["data"]["rows"])
    assert source_map * left_witness == labelled_vector(
        right_columns, EIGHT_BOUNDARY_TEMPLATE, q - 1
    )
    old_unit = target_map * left_unit
    expected_old = sp.zeros(len(right_rows), 1)
    expected_old[right_rows.index((q + 2, 1, 2)), 0] = 1
    assert old_unit == expected_old
    assert right_d * (source_map * left_witness) == 8 * old_unit

    two_witness = labelled_vector(
        right_columns, TWO_BOUNDARY_NEXT_TEMPLATE, q - 1
    )
    assert right_d * two_witness == 2 * old_unit
    # The coordinate row is even on every production column, so the class is
    # nonzero modulo two and consequently has exact order two.
    residual_row = right_d[right_rows.index((q + 2, 1, 2)), :]
    assert all(int(value) % 2 == 0 for value in residual_row)

    # The old eight-witness differs from four copies of the minimal next-
    # window witness by a literal source cycle.
    comparison_cycle = source_map * left_witness - 4 * two_witness
    assert right_d * comparison_cycle == sp.zeros(right_d.rows, 1)

    epsilon = sp.Matrix(right["data"]["epsilon_literal"])
    assert epsilon * old_unit == sp.zeros(1, 1)
    assert epsilon * right_d * two_witness == sp.zeros(1, 1)
    return {
        "transition": f"q={q}->q={q + 1}",
        "terminal_order_before": 8,
        "image_order_after": 2,
        "owner_map": "Z/8 -> Z/2, generator to generator",
        "owner_map_kernel_order": 4,
        "two_boundary_support": len(TWO_BOUNDARY_NEXT_TEMPLATE),
        "two_boundary_l1": sum(abs(v) for v in TWO_BOUNDARY_NEXT_TEMPLATE.values()),
        "eight_vs_four_times_two_difference_is_source_cycle": True,
        "evaluation_zero": True,
    }


def emitted_actual_projection_no_go(q: int) -> dict[str, object]:
    item = extension_data(q, "R")
    data = item["data"]
    j0 = sp.Matrix(data["j0"])
    d_literal = sp.Matrix(data["d_literal"])
    h = sp.Matrix(item["h"])
    phi = (sp.Matrix(data["d_actual"][:, ::6]) / 3).applyfunc(int)
    assert j0 * d_literal == phi * h
    assert j0 * d_literal != sp.zeros(j0.rows, d_literal.cols)

    # The first common source column gives phi_0.  In coker(3 phi), phi_0
    # has exact order three: it has a coordinate equal to one, whereas every
    # vector in im(3 phi) is coordinatewise divisible by three, and 3 phi_0
    # is literally a boundary.
    phi0 = phi[:, 0]
    assert any(abs(int(value)) == 1 for value in phi0)
    actual_boundary = 3 * phi
    image_hnf = hermite_normal_form(actual_boundary)
    assert hermite_normal_form(actual_boundary.row_join(phi0)) != image_hnf
    assert hermite_normal_form(actual_boundary.row_join(3 * phi0)) == image_hnf
    return {
        "q": q,
        "j0_is_integral_coordinate_projection": True,
        "j0_d_equals_phi_h": True,
        "j0_d_zero": False,
        "j0_descends_to_coker_3phi": False,
        "displayed_descent_obstruction_order": 3,
        "j0_section_is_not_an_H0_rho_section": True,
    }


def section_independence_counterexample() -> dict[str, object]:
    # Same raw boundary, saturation, constant and evaluation; two possible
    # actual-coordinate maps have different primitive-section behavior.
    d = sp.Matrix([[0], [0], [8]])
    evaluation = sp.Matrix([[1, 0, 0]])
    rho_good = sp.Matrix([[1, 0, 0], [0, 1, 0]])
    rho_bad = sp.Matrix([[1, 0, 0], [0, 2, 0]])
    assert rho_good * d == sp.zeros(2, 1)
    assert rho_bad * d == sp.zeros(2, 1)
    eval_target = sp.Matrix([[1, 0]])
    assert eval_target * rho_good == evaluation
    assert eval_target * rho_bad == evaluation
    good_section = sp.Matrix([[1, 0], [0, 1], [0, 0]])
    assert rho_good * good_section == sp.eye(2)
    # The second row of rho_bad has even image, so no integral right inverse
    # can exist.  Its induced Smith factors are (1,2).
    assert all(int(value) % 2 == 0 for value in rho_bad[1, :])
    return {
        "same_boundary_saturation_owner": "Z/8",
        "same_primitive_constant_and_evaluation": True,
        "good_coordinate_map_has_primitive_section": True,
        "bad_coordinate_map_smith": (1, 2),
        "bad_coordinate_map_has_integral_section": False,
        "boundary_owner_does_not_determine_coordinate_image_owner": True,
    }


def main() -> None:
    transitions_out = [owner_transition(q) for q in range(1, 5)]
    actual_no_go = [emitted_actual_projection_no_go(q) for q in range(1, 5)]
    independence = section_independence_counterexample()
    print({
        "owner_DAG": (
            "new terminal Z/8 at each window; preceding terminal generator "
            "maps onto a Z/2 class with kernel of order 4"
        ),
        "owner_transitions_q1_to_q5": transitions_out,
        "evaluation_kernel_compatible": True,
        "emitted_j0_no_go_q1_to_q4": actual_no_go,
        "primitive_rho_section_independence": independence,
        "boundary_saturation_owner": "Bsat/B",
        "actual_coordinate_owner": "L_T/rho(C0)",
        "owners_identified": False,
        "actual_coordinate_primitive_section_emitted": False,
        "Schanuel_proved": False,
        "T4_RESIDUAL_EIGHT_OWNER_PROPAGATION": "PASS",
    })


if __name__ == "__main__":
    main()
