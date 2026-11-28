"""Exact checker for the nonlocal T2 B -> B+2 regular-chain connection.

The all-parameter statements checked here are algebraic identities once the
established Q-initial top template is fixed.  Sign statements are explicitly
reported as bounded discoveries.
"""

import argparse
from functools import lru_cache
from itertools import combinations
from math import factorial

import sympy as sp

from t2_local_mode_pair_determinant import (
    bulk_coefficient,
    finite_coefficient,
    selected_mode_block,
)
from t2_q_initial_state_transfer import (
    indices_by_color_and_mode,
    tight_data,
)


def _exact_entry(row, column):
    output_degree, color, output_jet = row
    is_endpoint, mode, multiplier, source_jet = column
    shift = output_degree - multiplier
    if not 0 <= shift <= 3:
        return sp.Integer(0)
    coefficient = bulk_coefficient(color, shift, source_jet, output_jet)
    if is_endpoint:
        coefficient = (
            finite_coefficient(color, shift, source_jet, output_jet)
            - coefficient
        )
    return sp.Rational(mode**shift, factorial(shift)) * coefficient


@lru_cache(maxsize=1)
def top_template():
    """Return the fixed 34 x 38 top-cap combinatorial template."""
    rows, columns, tight = tight_data(5)
    row_groups, column_groups = indices_by_color_and_mode(rows, columns)
    row_indices = row_groups[0] + row_groups[1]
    column_indices = sum((column_groups[m] for m in (8, 9, 10, 11)), [])
    return (
        tuple(rows[i] for i in row_indices),
        tuple(columns[j] for j in column_indices),
        tuple(tuple(tight[i][j] for j in column_indices) for i in row_indices),
    )


@lru_cache(maxsize=None)
def top_matrix(B):
    rows, base_columns, tight = top_template()
    columns = tuple(
        (endpoint, 2 * B + mode - 10, multiplier, source_jet)
        for endpoint, mode, multiplier, source_jet in base_columns
    )
    return sp.Matrix([
        [
            _exact_entry(row, columns[j]) if tight[i][j] else 0
            for j in range(38)
        ]
        for i, row in enumerate(rows)
    ])


@lru_cache(maxsize=None)
def top_graph(B):
    """Canonical [I_4; G_B] frame of the first-mode top state."""
    matrix = top_matrix(B)
    tail = matrix[:, 4:]
    solution = tail.inv(method="DM") * (-matrix[:, :4])
    full_kernel = sp.eye(4).col_join(solution)
    assert matrix * full_kernel == sp.zeros(34, 4)
    return full_kernel[:10, :]


@lru_cache(maxsize=None)
def regular_step(color, incoming_mode):
    left = selected_mode_block(color, incoming_mode - 2)
    middle = selected_mode_block(color, incoming_mode - 1)
    right = selected_mode_block(color, incoming_mode)
    return (left.row_join(middle).inv(method="DM") * (-right))[:10, :]


def predefect_frame(B):
    state = top_graph(B)
    defect_color = (B + 1) // 2
    for color in range(2, defect_color):
        state = regular_step(color, 2 * (B - color + 1)) * state
    return state


def augmented_connection(B):
    """Exact ambient map carrying the B predefect plane to the B+2 plane."""
    source_top = top_graph(B)
    target_top = top_graph(B + 2)
    connection = sp.eye(10)
    connection[4:, :4] = target_top[4:, :] - source_top[4:, :]
    assert connection * source_top == target_top

    defect_color = (B + 1) // 2
    for color in range(2, defect_color):
        incoming = 2 * (B - color + 1)
        connection = (
            regular_step(color, incoming + 4)
            * connection
            * regular_step(color, incoming).inv(method="DM")
        )

    extra_incoming = 2 * ((B + 2) - defect_color + 1)
    return regular_step(defect_color, extra_incoming) * connection


def expected_top_chart_determinant(B):
    q = (
        1536 * B**7 - 3456 * B**6 + 2112 * B**5 + 528 * B**4
        - 856 * B**3 + 72 * B**2 + 118 * B - 25
    )
    return (
        -B**3 * (B - 1) ** 2 * (2 * B - 1) ** 2
        * (4 * B**2 - 3 * B + 1) * q / sp.Integer(11664)
    )


def certify_top_chart_determinant():
    # Every entry has degree at most three, so the 34 x 34 determinant has
    # degree at most 102.  Agreement at 103 points is an exact identity proof.
    for B in range(103):
        actual = top_matrix(B)[:, 4:].det(method="domain-ge")
        assert actual == expected_top_chart_determinant(sp.Integer(B))

    x = sp.symbols("x", nonnegative=True)
    B = x + 4
    q = sp.Poly(sp.expand(
        1536 * B**7 - 3456 * B**6 + 2112 * B**5 + 528 * B**4
        - 856 * B**3 + 72 * B**2 + 118 * B - 25
    ), x)
    assert all(coefficient > 0 for coefficient in q.all_coeffs())


def sign(value):
    return 1 if value > 0 else -1 if value < 0 else 0


def entry_sign_outer_product(matrix):
    left = tuple(sign(matrix[i, 0]) for i in range(10))
    corner = left[0]
    right = tuple(corner * sign(matrix[0, j]) for j in range(10))
    return (
        all(
            sign(matrix[i, j]) == left[i] * right[j]
            for i in range(10) for j in range(10)
        ),
        left,
        right,
    )


def compound_witness(matrix):
    anchor = (0, 1, 2, 3)
    other = (0, 1, 2, 4)
    values = (
        sign(matrix.extract(anchor, anchor).det()),
        sign(matrix.extract(other, anchor).det()),
        sign(matrix.extract(anchor, other).det()),
        sign(matrix.extract(other, other).det()),
    )
    assert values[0] * values[3] != values[1] * values[2]
    return {"anchor": anchor, "other": other, "sign_rectangle": values}


def check_value(B):
    connection = augmented_connection(B)
    source = predefect_frame(B)
    target = predefect_frame(B + 2)
    assert connection * source == target
    outer, left, right = entry_sign_outer_product(connection)
    return {
        "B": B,
        "exact_plane_transfer": True,
        "entry_sign_outer_product": outer,
        "left_signs": left,
        "right_signs": right,
    }, connection


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--values", nargs="*", type=int, default=[5, 6, 7, 8])
    parser.add_argument("--skip-determinant-certificate", action="store_true")
    args = parser.parse_args()

    if not args.skip_determinant_certificate:
        certify_top_chart_determinant()

    results = []
    matrices = {}
    for B in args.values:
        result, matrices[B] = check_value(B)
        results.append(result)

    witness_B = 5 if 5 in matrices else args.values[0]
    witness = compound_witness(matrices[witness_B])
    print({
        "all_parameter_theorems": {
            "top_chart_rational_for_B_ge_4": True,
            "zero_curvature_B_to_B_plus_2_identity": True,
        },
        "bounded_sign_discovery_only": results,
        "positive_Grassmann_cone_obstruction": {
            "B": witness_B,
            **witness,
        },
        "all_B_sign_or_cone_claim": False,
    })


if __name__ == "__main__":
    main()
