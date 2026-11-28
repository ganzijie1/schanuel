"""Exact boundary and signed-cone audit for the T2 Q-initial chain.

This file deliberately separates three levels of evidence:

* coordinate-reorientation tests for the actual top cap, central defect,
  and bottom covectors;
* compound-matrix tests for the proposed two-step signed-positive map;
* bounded exact scans in B, which are not uniform proofs.

No growing global determinant is formed.
"""

import argparse
from itertools import combinations

import sympy as sp

from t2_color_gauge_structure import mode_core
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers
from t2_local_mode_pair_determinant import selected_mode_block
from t2_mode_crossratio_pencil import color_mode_step, mode_frame
from t2_q_initial_state_transfer import (
    apply_defect,
    canonical_subspace,
    indices_by_color_and_mode,
    propagate_regular,
    propagate_unselected_incoming,
    tight_data,
    tight_submatrix,
)


def sign(value):
    return 1 if value > 0 else -1 if value < 0 else 0


def minor_signs(matrix, order):
    """Signs of maximal minors of a plane/covector matrix."""
    if matrix.cols == order:
        return {
            rows: sign(matrix.extract(rows, range(order)).det())
            for rows in combinations(range(matrix.rows), order)
        }
    if matrix.rows == order:
        return {
            columns: sign(matrix.extract(range(order), columns).det())
            for columns in combinations(range(matrix.cols), order)
        }
    raise ValueError("matrix must represent an order-plane or order-covector")


def solve_reorientation(signs, ambient_dimension):
    """Solve sign(p_I)=global*product(i in I) coordinate_sign_i over F_2.

    A solution means that a diagonal coordinate sign change makes every
    nonzero Plucker coordinate have one common sign.  Zeros are retained as
    a separate obstruction to the *strict* positive Grassmannian.
    """
    equations = []
    for subset, value in signs.items():
        if value:
            mask = 1 << ambient_dimension  # global orientation variable
            for index in subset:
                mask ^= 1 << index
            equations.append([mask, 0 if value > 0 else 1])

    pivots = {}
    for mask, rhs in equations:
        while mask:
            pivot = mask.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = (mask, rhs)
                break
            old_mask, old_rhs = pivots[pivot]
            mask ^= old_mask
            rhs ^= old_rhs
        if not mask and rhs:
            return None

    solution = [0] * (ambient_dimension + 1)
    for pivot in sorted(pivots):
        mask, rhs = pivots[pivot]
        known = 0
        rest = mask ^ (1 << pivot)
        while rest:
            bit = (rest & -rest).bit_length() - 1
            known ^= solution[bit]
            rest &= rest - 1
        solution[pivot] = rhs ^ known
    return tuple(-1 if bit else 1 for bit in solution[:-1]), (
        -1 if solution[-1] else 1
    )


def sign_summary(signs, ambient_dimension):
    values = list(signs.values())
    return {
        "positive": values.count(1),
        "negative": values.count(-1),
        "zero": values.count(0),
        "reorientable": solve_reorientation(signs, ambient_dimension) is not None,
        "strict_reorientable": (
            0 not in values
            and solve_reorientation(signs, ambient_dimension) is not None
        ),
    }


def normalized_signature(signs):
    """Basis-orientation-independent ordered sign signature."""
    values = tuple(signs[key] for key in sorted(signs))
    first = next((value for value in values if value), 1)
    return tuple(first * value for value in values)


def boundary_data(B):
    rows, columns, tight = tight_data(B)
    row_groups, column_groups = indices_by_color_and_mode(rows, columns)

    top_rows = row_groups[0] + row_groups[1]
    top_modes = [2 * B - 2, 2 * B - 1, 2 * B, 2 * B + 1]
    top_columns = sum((column_groups[m] for m in top_modes), [])
    top = tight_submatrix(rows, columns, tight, top_rows, top_columns)
    top_kernel = sp.Matrix.hstack(*top.nullspace())
    top_state = canonical_subspace(top_kernel[:10, :])

    state = top_state
    pre_defect = None
    post_defect = None
    defect_color = None
    color = 2
    while color < B - 1:
        left_mode = 2 * (B - color)
        if B in (left_mode, left_mode + 1):
            pre_defect = state
            state = apply_defect(B, color, left_mode, state)
            post_defect = state
            defect_color = color
            break

        state = propagate_regular(color, left_mode, state)
        color += 1

    assert post_defect is not None

    recovered_post_defect = None
    recovered_color = None
    if post_defect.rows == 8:
        recovered_color = defect_color + 1
        recovered_post_defect = propagate_unselected_incoming(
            recovered_color,
            2 * (B - recovered_color),
            post_defect,
            B,
        )
        assert recovered_post_defect.shape == (10, 2)

    bottom_rows = row_groups[B - 1] + row_groups[B]
    bottom_modes = [4, 0, 1, 2, 3]
    bottom_columns = sum((column_groups[m] for m in bottom_modes), [])
    bottom = tight_submatrix(rows, columns, tight, bottom_rows, bottom_columns)
    incoming_columns = len(column_groups[4])
    incoming_block = bottom[:, :incoming_columns]
    exclusive = bottom[:, incoming_columns:]
    annihilator = sp.Matrix.vstack(*[v.T for v in exclusive.T.nullspace()])
    bottom_covectors = annihilator.rref()[0] * incoming_block

    return {
        "top": top_state,
        "pre_defect": pre_defect,
        "post_defect": post_defect,
        "recovered_post_defect": recovered_post_defect,
        "recovered_color": recovered_color,
        "defect_color": defect_color,
        "bottom_covectors": bottom_covectors,
    }


def orbit_signatures(B, data=None):
    """Record the actual boundary orbit, including the even-B recovery."""
    if data is None:
        data = boundary_data(B)
    state = data["top"]
    before = []
    after = []
    color = 2
    defect_seen = False
    while color < B - 1:
        left_mode = 2 * (B - color)
        if B in (left_mode, left_mode + 1):
            state = apply_defect(B, color, left_mode, state)
            defect_seen = True
            after.append((color, state.rows, normalized_signature(
                minor_signs(state, state.cols)
            )))
            if state.rows == 8:
                next_color = color + 1
                if next_color < B - 1:
                    next_left = 2 * (B - next_color)
                    state = propagate_unselected_incoming(
                        next_color, next_left, state, B
                    )
                    color += 1
                    after.append((color, state.rows, normalized_signature(
                        minor_signs(state, state.cols)
                    )))
        else:
            state = propagate_regular(color, left_mode, state)
            record = after if defect_seen else before
            record.append((color, state.rows, normalized_signature(
                minor_signs(state, state.cols)
            )))
        color += 1
    return before, after


def pair_stability(records):
    """Compare signatures two transitions apart in one fixed coordinate chart."""
    comparable = [entry for entry in records if entry[1] == 10]
    comparisons = []
    for left, right in zip(comparable, comparable[2:]):
        comparisons.append((left[0], right[0], left[2] == right[2]))
    return comparisons


def compound_sign_outer_product(matrix, order):
    """Test whether all order-minor signs factor by row and column subsets."""
    subsets = list(combinations(range(matrix.rows), order))
    assert matrix.rows == matrix.cols
    signs = {}
    for row_subset in subsets:
        for column_subset in subsets:
            signs[(row_subset, column_subset)] = sign(
                matrix.extract(row_subset, column_subset).det()
            )

    nonzero = {key: value for key, value in signs.items() if value}
    if not nonzero:
        return {"outer_product": False, "positive": 0, "negative": 0,
                "zero": len(signs)}
    anchor_rows, anchor_columns = next(iter(nonzero))
    row_sign = {}
    column_sign = {}
    for row_subset in subsets:
        value = signs[(row_subset, anchor_columns)]
        if value:
            row_sign[row_subset] = value
    for column_subset in subsets:
        value = signs[(anchor_rows, column_subset)]
        if value:
            column_sign[column_subset] = value * signs[(anchor_rows, anchor_columns)]
    outer = all(
        row_subset in row_sign
        and column_subset in column_sign
        and value == row_sign[row_subset] * column_sign[column_subset]
        for (row_subset, column_subset), value in nonzero.items()
    )
    values = list(signs.values())
    return {
        "outer_product": outer,
        "positive": values.count(1),
        "negative": values.count(-1),
        "zero": values.count(0),
    }


def two_step_matrix(color, mode):
    """The previously documented, but mode-misaligned, two-step matrix."""
    block = selected_mode_block(1, 1)
    upper_constant = block[:10, :]
    constant_graph = block[10:, :] * upper_constant.inv(method="DM")
    return color_mode_step(
        constant_graph, upper_constant, color + 1, mode - 2
    ) * color_mode_step(constant_graph, upper_constant, color, mode)


def actual_mode_step(constant_graph, upper_constant, incoming_mode):
    """Coefficient transfer from incoming mode e to outgoing mode e-2.

    The local relation uses modes (e-2,e-1,e), so its graph difference is
    Delta_(e-2)^(-1) Delta_(e-1).  This index is essential: using Delta_e
    with the same two frames does not represent the Q-initial chain.
    """
    e = sp.Integer(incoming_mode)
    delta = mode_core(constant_graph, e - 1) - mode_core(
        constant_graph, e - 2
    )
    next_delta = mode_core(constant_graph, e) - mode_core(
        constant_graph, e - 1
    )
    return (
        mode_frame(upper_constant, e - 2).inv(method="DM")
        * delta.inv(method="DM")
        * next_delta
        * mode_frame(upper_constant, e)
    )


def actual_color_mode_step(constant_graph, upper_constant, color, incoming_mode):
    return diagonal_powers(
        sp.Rational(color + 1, color), UPPER_COL_J
    ) * actual_mode_step(constant_graph, upper_constant, incoming_mode)


def actual_two_step_matrix(color, incoming_mode):
    block = selected_mode_block(1, 1)
    upper_constant = block[:10, :]
    constant_graph = block[10:, :] * upper_constant.inv(method="DM")
    return actual_color_mode_step(
        constant_graph, upper_constant, color + 1, incoming_mode - 2
    ) * actual_color_mode_step(
        constant_graph, upper_constant, color, incoming_mode
    )


def assert_actual_step_matches_raw(color, incoming_mode):
    """Exact non-symbolic calibration against the original local blocks."""
    color = sp.Integer(color)
    incoming_mode = sp.Integer(incoming_mode)
    left_mode = incoming_mode - 2
    left = selected_mode_block(color, left_mode)
    middle = selected_mode_block(color, left_mode + 1)
    right = selected_mode_block(color, incoming_mode)
    raw = left.row_join(middle).inv(method="DM") * (-right)
    raw = raw[:10, :]

    block = selected_mode_block(1, 1)
    upper_constant = block[:10, :]
    constant_graph = block[10:, :] * upper_constant.inv(method="DM")
    expected = actual_color_mode_step(
        constant_graph, upper_constant, color, incoming_mode
    )
    left_gauge = diagonal_powers(color + 1, UPPER_COL_J)
    right_gauge = diagonal_powers(color, UPPER_COL_J)
    assert left_gauge * raw == expected * right_gauge


def signed_matrix(matrix, left_signs, right_signs):
    return sp.diag(*left_signs) * matrix * sp.diag(*right_signs)


def audit_boundary(B):
    data = boundary_data(B)
    result = {"B": B, "defect_color": data["defect_color"]}
    for name in ("top", "pre_defect", "post_defect", "bottom_covectors"):
        matrix = data[name]
        order = matrix.cols if name != "bottom_covectors" else matrix.rows
        result[name] = sign_summary(
            minor_signs(matrix, order),
            matrix.rows if name != "bottom_covectors" else matrix.cols,
        )
    before, after = orbit_signatures(B, data)
    result["pre_defect_two_step_signature_matches"] = pair_stability(before)
    result["post_defect_two_step_signature_matches"] = pair_stability(after)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--values", nargs="*", type=int, default=[4, 7, 12])
    parser.add_argument(
        "--full-scan",
        action="store_true",
        help="run the exact B=4,...,20 scan (about two minutes)",
    )
    parser.add_argument("--compound-samples", action="store_true")
    args = parser.parse_args()

    values = list(range(4, 21)) if args.full_scan else args.values
    for B in values:
        print(audit_boundary(B), flush=True)

    if args.compound_samples:
        old_left = (-1, 1, 1, -1, 1, -1, 1, -1, -1, -1)
        old_right = (1, 1, 1, 1, 1, 1, 1, 1, 1, -1)
        for color, mode in ((2, 6), (2, 8), (3, 10)):
            old_matrix = two_step_matrix(color, mode)
            old_gauged = signed_matrix(old_matrix, old_left, old_right)
            print({
                "old_misaligned_two_step": (color, mode),
                "old_misaligned_order_2_gauged": compound_sign_outer_product(
                    old_gauged, 2
                ),
            }, flush=True)
        for color, mode in ((2, 12), (2, 14), (3, 14), (4, 16)):
            assert_actual_step_matches_raw(color, mode)
            matrix = actual_two_step_matrix(color, mode)
            print({
                "actual_regular_two_step": (color, mode),
                "order_1": compound_sign_outer_product(matrix, 1),
                "order_2": compound_sign_outer_product(matrix, 2),
            }, flush=True)


if __name__ == "__main__":
    main()
