"""Exact fixed bottom form in the invariant-quotient graph chart.

The raw bottom covectors depend on t=B-1.  After the colour gauge and the
fixed ker(Q) coordinates, their row directions are constant: only two
nonzero scalar row factors retain t-dependence.  This removes the 45-term
ambient Plucker expansion from the final transversality question.
"""

from __future__ import annotations

import sympy as sp

from t2_boundary_signed_cone import boundary_data
from t2_bottom_plucker_content import induced_covectors
from t2_grassmann_graph_state import graph_coordinates, kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers
from t2_q_initial_state_transfer import (
    apply_defect,
    propagate_regular,
    propagate_unselected_incoming,
)


FIXED_BOTTOM_FORM = sp.Matrix(
    [
        [0, -sp.Rational(61, 27), 0, -sp.Rational(1, 9),
         -sp.Rational(2, 9), sp.Rational(1, 9), 0, -sp.Rational(4, 9)],
        [0, 0, sp.Rational(14, 9), sp.Rational(1, 6),
         sp.Rational(1, 3), sp.Rational(1, 2), -sp.Rational(14, 9), 0],
    ]
)

HYPERBOLIC_PLANE = sp.Matrix(
    [
        [-3, 0],
        [0, 0],
        [1, 0],
        [0, 3],
        [0, -3],
        [0, 1],
        [1, 0],
        [0, 1],
    ]
)


def adapted_kernel_basis() -> sp.Matrix:
    """Return [W,V] with F=[0 | I_2 0] on the six-dimensional quotient."""
    quotient_complement = sp.eye(8)[:, :6]
    assert HYPERBOLIC_PLANE.row_join(quotient_complement).det() != 0
    quotient_form = FIXED_BOTTOM_FORM * quotient_complement
    pivot_columns = list(quotient_form.rref()[1])
    assert len(pivot_columns) == 2
    right_inverse = sp.zeros(6, 2)
    pivot_inverse = quotient_form[:, pivot_columns].inv()
    for row, pivot in enumerate(pivot_columns):
        right_inverse[pivot, :] = pivot_inverse[row, :]
    quotient_kernel = sp.Matrix.hstack(*quotient_form.nullspace())
    adapted_quotient = right_inverse.row_join(quotient_kernel)
    assert adapted_quotient.det() != 0
    adapted_basis = HYPERBOLIC_PLANE.row_join(
        quotient_complement * adapted_quotient
    )
    expected_terminal_form = sp.zeros(2, 8)
    expected_terminal_form[:, 2:4] = sp.eye(2)
    assert FIXED_BOTTOM_FORM * adapted_basis == expected_terminal_form
    return adapted_basis


def verify() -> dict:
    t = sp.symbols("t", positive=True, integer=True)
    bottom = induced_covectors(t)
    gauge = diagonal_powers(t, UPPER_COL_J)
    graph_form = sp.simplify(bottom * gauge.inv() * kernel_basis())
    row_scale = sp.diag(t**-2, t)
    assert sp.simplify(graph_form - row_scale * FIXED_BOTTOM_FORM) == sp.zeros(2, 8)

    # The row scale has determinant 1/t, so it never changes the sign or
    # zero set on positive integral t.
    assert sp.factor(row_scale.det()) == 1 / t
    assert FIXED_BOTTOM_FORM.rank() == 2
    assert FIXED_BOTTOM_FORM * HYPERBOLIC_PLANE == sp.zeros(2, 2)

    # Choose a quotient complement and adapt its basis to F.  In this basis
    # the terminal exterior functional is one designated Plucker coordinate
    # on wedge^2(ker(Q)/W), even though the transport still couples all 15.
    adapted_basis = adapted_kernel_basis()
    result = {
        "fixed_bottom_form_rank": 2,
        "row_scale_determinant": sp.factor(row_scale.det()),
        "ambient_45_term_expansion_needed": False,
        "hyperbolic_invariant_plane_annihilated": True,
        "adapted_basis_determinant": sp.factor(adapted_basis.det()),
        "terminal_quotient_plucker_coordinate": (0, 1),
        "remaining_condition": "det(FIXED_BOTTOM_FORM * Z_B) != 0",
    }
    print(result)
    return result


def final_graph(B: int, quotient, section, variable) -> sp.Matrix:
    """Reproduce only the actual final graph plane, without bottom elimination."""
    state = boundary_data(B)["top"]
    color = 2
    while color < B - 1:
        left_mode = 2 * (B - color)
        if B in (left_mode, left_mode + 1):
            state = apply_defect(B, color, left_mode, state)
        else:
            state = propagate_regular(color, left_mode, state)
        if state.rows == 8:
            next_color = color + 1
            if next_color < B - 1:
                state = propagate_unselected_incoming(
                    next_color, 2 * (B - next_color), state, B
                )
                color += 1
        color += 1
    _, graph = graph_coordinates(
        state, B - 1, 4, quotient, section, variable
    )
    return graph


def scan(values=range(5, 13)) -> None:
    variable, quotient, _, section, _, _ = construct_section()
    for B in values:
        paired = sp.simplify(
            FIXED_BOTTOM_FORM * final_graph(B, quotient, section, variable)
        )
        diagonal_product = paired[0, 0] * paired[1, 1]
        off_diagonal_product = paired[0, 1] * paired[1, 0]
        determinant = sp.factor(diagonal_product - off_diagonal_product)
        absolute_mass = abs(diagonal_product) + abs(off_diagonal_product)
        relative_gap = abs(determinant) / absolute_mass
        print(
            {
                "B": B,
                "determinant_sign": sp.sign(determinant),
                "two_term_signs": (
                    sp.sign(diagonal_product), sp.sign(off_diagonal_product)
                ),
                "B2_relative_two_term_gap": float(B * B * relative_gap),
                "entry_signs": tuple(sp.sign(value) for value in paired),
            },
            flush=True,
        )


if __name__ == "__main__":
    verify()
