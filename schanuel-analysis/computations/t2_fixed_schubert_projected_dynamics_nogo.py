"""Exact no-go for a projected fixed-Schubert Riccati proof.

This is an all-coordinate, one-step symbolic certificate, not a scan in B.
It proves that the four entries of FZ do not determine the next four entries
and that the open set det(FZ)>0 is not invariant for all graph states under a
legal regular T2 step.  It makes no claim about the distinguished boundary
orbit Z_B.
"""

from pathlib import Path

import sympy as sp

from t2_boundary_signed_cone import actual_mode_step
from t2_corrected_mode_spectral import constant_data
from t2_fixed_bottom_graph_form import FIXED_BOTTOM_FORM
from t2_grassmann_graph_state import KERNEL_ROWS, kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers


def projected_step_certificate() -> dict:
    variable, quotient, _, section, _, _ = construct_section()
    kernel = kernel_basis()
    upper, graph = constant_data()

    # This is an ordinary legal bulk relation: incoming mode 8 goes to mode
    # 6 while the colour changes from 2 to 3.
    incoming_mode = sp.Integer(8)
    colour = sp.Integer(2)
    mode_step = actual_mode_step(graph, upper, incoming_mode)
    colour_step = diagonal_powers(
        sp.Rational(colour + 1, colour), UPPER_COL_J
    )
    transfer = colour_step * mode_step

    current_section = section.subs(variable, incoming_mode)
    next_section = section.subs(variable, incoming_mode - 2)
    terminal = FIXED_BOTTOM_FORM

    # Choose a rational right inverse Z0 of F, so F Z0=I.  Every perturbation
    # by a column in ker(F) has exactly the same projected state FZ=I.
    base_graph = terminal.T * (terminal * terminal.T).inv()
    null_basis = sp.Matrix.hstack(*terminal.nullspace())
    perturbation = sp.zeros(8, 2)
    perturbation[:, 0] = null_basis[:, 0]
    parameter = sp.symbols("x")
    graph_family = base_graph + parameter * perturbation
    assert sp.simplify(terminal * graph_family) == sp.eye(2)

    normalized_state = current_section + kernel * graph_family
    transported = transfer * normalized_state
    quotient_coordinates = sp.simplify(quotient * transported)
    chart_determinant = sp.factor(quotient_coordinates.det())
    normalized_next = sp.simplify(
        transported * quotient_coordinates.inv(method="DM")
    )
    vertical_next = sp.simplify(normalized_next - next_section)
    next_graph = vertical_next.extract(KERNEL_ROWS, range(2))
    projected_next = sp.simplify(terminal * next_graph)
    next_schubert = sp.factor(projected_next.det())

    expected_chart = -(
        sp.Integer(63650068948503442242267232) * parameter
        - sp.Integer(115333942028466982256963863)
    ) / sp.Integer(74317863236840351631360)
    expected_schubert = -sp.Integer(192) * (
        sp.Integer(98129745481789707840) * parameter
        + sp.Integer(834824986581272814273169)
    ) / (
        sp.Integer(63650068948503442242267232) * parameter
        - sp.Integer(115333942028466982256963863)
    )
    assert sp.factor(chart_determinant - expected_chart) == 0
    assert sp.factor(next_schubert - expected_schubert) == 0

    # The same current projected point FZ=I has positive and negative next
    # Schubert determinants, with both next graph charts nonsingular.
    assert next_schubert.subs(parameter, 0) > 0
    assert next_schubert.subs(parameter, 10) < 0
    assert chart_determinant.subs(parameter, 0) != 0
    assert chart_determinant.subs(parameter, 10) != 0

    # More strongly, the actual next Schubert divisor is reached exactly at
    # this rational parameter while the quotient chart remains defined.
    zero_parameter = -sp.Rational(
        834824986581272814273169, 98129745481789707840
    )
    assert next_schubert.subs(parameter, zero_parameter) == 0
    assert chart_determinant.subs(parameter, zero_parameter) != 0

    # The failure is not confined to the displayed one-dimensional slice.
    # Linearize the normalized graph map at Z0 along all 12 directions in
    # ker(F) tensor Q^2.  These invisible current directions map onto all
    # four entries of the next projected 2 x 2 matrix.
    coordinate_reader = sp.zeros(8, 10)
    for row, ambient_row in enumerate(KERNEL_ROWS):
        coordinate_reader[row, ambient_row] = 1
    base_state = current_section + kernel * base_graph
    base_transport = transfer * base_state
    base_quotient = quotient * base_transport
    base_normalized = base_transport * base_quotient.inv(method="DM")
    linear_operator = sp.simplify(
        terminal
        * coordinate_reader
        * (sp.eye(10) - base_normalized * quotient)
        * transfer
        * kernel
    )
    derivative_columns = []
    for column in range(2):
        for null_column in range(null_basis.cols):
            direction = sp.zeros(8, 2)
            direction[:, column] = null_basis[:, null_column]
            derivative = sp.simplify(
                linear_operator * direction * base_quotient.inv(method="DM")
            )
            derivative_columns.append(sp.Matrix(list(derivative)))
    fibre_derivative = sp.Matrix.hstack(*derivative_columns)
    assert fibre_derivative.shape == (4, 12)
    assert fibre_derivative.rank() == 4

    return {
        "legal_regular_step": (int(colour), int(incoming_mode)),
        "current_projected_state_for_all_x": "F Z(x) = I_2",
        "chart_determinant": chart_determinant,
        "next_fixed_schubert_determinant": next_schubert,
        "next_sign_at_x_0": 1,
        "next_sign_at_x_10": -1,
        "exact_next_divisor_parameter": zero_parameter,
        "next_chart_defined_at_divisor": True,
        "hidden_fibre_dimension": 12,
        "hidden_fibre_to_next_FZ_derivative_rank": 4,
        "FZ_is_a_closed_state_variable": False,
        "det_FZ_positive_is_universally_invariant": False,
        "distinguished_actual_orbit_refuted": False,
        "finite_B_extrapolation_used": False,
    }


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    report = (
        root / "T2-FIXED-SCHUBERT-PROJECTED-DYNAMICS-NOGO.md"
    ).read_text(encoding="utf-8")
    for anchor in (
        "do not form a closed dynamical state",
        "does not refute the distinguished actual orbit",
        "theorem remains OPEN",
        "No finite sample is extrapolated",
    ):
        assert anchor in report
    result = projected_step_certificate()
    result["T2_FIXED_SCHUBERT_PROJECTED_DYNAMICS_NOGO"] = "PASS"
    print(result)


if __name__ == "__main__":
    main()
