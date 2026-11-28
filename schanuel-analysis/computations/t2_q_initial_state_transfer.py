"""Exact rational 4-state/2-state transfer for the A=3 Q-initial minor.

This script never forms or inverts the global minor.  It extracts the top
cap, propagates only its small relation subspace through certified local
mode-pair solves, applies the unique eight-column defect at m=B, and returns
the final 2 x 2 bottom closure matrix.
"""

import argparse
from math import factorial, gcd, lcm

import sympy as sp

from t2_a3_antimonge_initial import INFINITY, hungarian, raw_minor
from t2_local_mode_pair_determinant import (
    bulk_coefficient,
    finite_coefficient,
    selected_mode_block,
)


def exact_entry(row, column):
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


def tight_data(B):
    rows, columns, _, costs = raw_minor(B)
    _, _, row_potential, column_potential = hungarian(costs)
    tight = [
        [
            costs[i][j] < INFINITY
            and costs[i][j] == row_potential[i] + column_potential[j]
            for j in range(len(columns))
        ]
        for i in range(len(rows))
    ]
    return rows, columns, tight


def indices_by_color_and_mode(rows, columns):
    row_groups = {}
    for index, row in enumerate(rows):
        row_groups.setdefault(row[1], []).append(index)
    column_groups = {}
    for index, column in enumerate(columns):
        column_groups.setdefault(column[1], []).append(index)
    return row_groups, column_groups


def tight_submatrix(rows, columns, tight, row_indices, column_indices):
    return sp.Matrix([
        [
            exact_entry(rows[i], columns[j]) if tight[i][j] else 0
            for j in column_indices
        ]
        for i in row_indices
    ])


def unselected_mode_block(color, mode):
    return selected_mode_block(color, mode)[:, :8]


def independent_row_solve(matrix, right_hand_side):
    row_indices = list(matrix.T.rref()[1])
    assert len(row_indices) == matrix.cols
    square = matrix[row_indices, :]
    solution = square.inv(method="DM") * right_hand_side[row_indices, :]
    assert matrix * solution == right_hand_side
    return solution


def canonical_subspace(matrix):
    """Canonical RREF basis for the column space, without changing it."""
    return matrix.T.rref()[0].T


def rational_primitive_decomposition(values):
    """Write a nonzero rational vector as content times a primitive Z-vector.

    The primitive vector is oriented by making its first nonzero coordinate
    positive.  The rational content is signed, so the equality is exact and
    independent of denominator clearing choices.
    """
    denominator = 1
    for value in values:
        denominator = lcm(denominator, int(sp.denom(value)))
    integers = [int(value * denominator) for value in values]
    common = 0
    for value in integers:
        common = gcd(common, abs(value))
    integers = [value // common for value in integers]
    first = next(value for value in integers if value)
    orientation = 1
    if first < 0:
        integers = [-value for value in integers]
        orientation = -1
    content = sp.Rational(orientation * common, denominator)
    assert [content * value for value in integers] == list(values)
    return integers, content


def primitive_vector(values):
    return rational_primitive_decomposition(values)[0]


def plucker_two_space(matrix):
    assert matrix.cols == 2
    return primitive_vector([
        matrix.extract([i, j], [0, 1]).det()
        for i in range(matrix.rows)
        for j in range(i + 1, matrix.rows)
    ])


def plucker_two_covectors(matrix):
    assert matrix.rows == 2
    return primitive_vector([
        matrix.extract([0, 1], [i, j]).det()
        for i in range(matrix.cols)
        for j in range(i + 1, matrix.cols)
    ])


def raw_plucker_two_space(matrix):
    assert matrix.cols == 2
    return [
        matrix.extract([i, j], [0, 1]).det()
        for i in range(matrix.rows)
        for j in range(i + 1, matrix.rows)
    ]


def raw_plucker_two_covectors(matrix):
    assert matrix.rows == 2
    return [
        matrix.extract([0, 1], [i, j]).det()
        for i in range(matrix.cols)
        for j in range(i + 1, matrix.cols)
    ]


def propagate_regular(color, left_mode, incoming):
    odd_mode = left_mode + 1
    right_mode = left_mode + 2
    left = selected_mode_block(color, left_mode)
    odd = selected_mode_block(color, odd_mode)
    right = selected_mode_block(color, right_mode)
    solution = left.row_join(odd).inv(method="DM") * (-right * incoming)
    return canonical_subspace(solution[:10, :])


def apply_defect(B, color, left_mode, incoming):
    odd_mode = left_mode + 1
    right_mode = left_mode + 2
    right = selected_mode_block(color, right_mode)
    if odd_mode == B:  # B odd: the unique odd space has only eight columns.
        left = selected_mode_block(color, left_mode)
        middle = unselected_mode_block(color, odd_mode)
        matrix = left.row_join(middle)
        left_dimension = 10
    else:  # B even: the outgoing shared even space has eight columns.
        assert left_mode == B
        left = unselected_mode_block(color, left_mode)
        middle = selected_mode_block(color, odd_mode)
        matrix = left.row_join(middle)
        left_dimension = 8
    annihilator = sp.Matrix.vstack(*[v.T for v in matrix.T.nullspace()])
    constraints = annihilator * right * incoming
    coefficient_kernel = sp.Matrix.hstack(*constraints.nullspace())
    assert coefficient_kernel.cols == 2
    restricted_incoming = incoming * coefficient_kernel
    solution = independent_row_solve(matrix, -right * restricted_incoming)
    return canonical_subspace(solution[:left_dimension, :])


def propagate_unselected_incoming(color, left_mode, incoming, B):
    left = selected_mode_block(color, left_mode)
    odd = selected_mode_block(color, left_mode + 1)
    right = unselected_mode_block(color, B)
    solution = left.row_join(odd).inv(method="DM") * (-right * incoming)
    return canonical_subspace(solution[:10, :])


def audit(B):
    if B < 4:
        raise ValueError("the separated-cap transfer starts at B=4")
    rows, columns, tight = tight_data(B)
    row_groups, column_groups = indices_by_color_and_mode(rows, columns)

    top_rows = row_groups[0] + row_groups[1]
    top_modes = [2 * B - 2, 2 * B - 1, 2 * B, 2 * B + 1]
    top_columns = sum((column_groups[m] for m in top_modes), [])
    top = tight_submatrix(rows, columns, tight, top_rows, top_columns)
    top_kernel = sp.Matrix.hstack(*top.nullspace())
    assert top.rank() == 34 and top_kernel.cols == 4
    state = canonical_subspace(
        top_kernel[: len(column_groups[2 * B - 2]), :]
    )
    assert state.rank() == 4 and state.rows == 10

    defect_seen = False
    color = 2
    while color < B - 1:
        left_mode = 2 * (B - color)
        if B in (left_mode, left_mode + 1):
            state = apply_defect(B, color, left_mode, state)
            defect_seen = True
        else:
            state = propagate_regular(color, left_mode, state)

        # For even B, the eight-dimensional edge is incoming to the next
        # color and then returns to an ordinary ten-dimensional edge.
        if state.rows == 8:
            next_color = color + 1
            if next_color < B - 1:
                next_left = 2 * (B - next_color)
                state = propagate_unselected_incoming(
                    next_color, next_left, state, B
                )
                color += 1
        color += 1

    assert defect_seen and state.shape == (len(column_groups[4]), 2)

    bottom_rows = row_groups[B - 1] + row_groups[B]
    bottom_modes = [4, 0, 1, 2, 3]
    bottom_columns = sum((column_groups[m] for m in bottom_modes), [])
    bottom = tight_submatrix(
        rows, columns, tight, bottom_rows, bottom_columns
    )
    incoming_columns = len(column_groups[4])
    incoming_block = bottom[:, :incoming_columns]
    exclusive = bottom[:, incoming_columns:]
    annihilator = sp.Matrix.vstack(*[v.T for v in exclusive.T.nullspace()])
    annihilator = annihilator.rref()[0]
    bottom_covectors = annihilator * incoming_block
    closure = sp.simplify(bottom_covectors * state)
    assert closure.shape == (2, 2)
    state_raw_plucker = raw_plucker_two_space(state)
    bottom_raw_plucker = raw_plucker_two_covectors(bottom_covectors)
    state_plucker, state_content = rational_primitive_decomposition(
        state_raw_plucker
    )
    bottom_plucker, bottom_content = rational_primitive_decomposition(
        bottom_raw_plucker
    )
    primitive_pairing = sum(
        left * right for left, right in zip(bottom_plucker, state_plucker)
    )
    assert primitive_pairing != 0
    assert sp.factor(
        closure.det()
        - state_content * bottom_content * primitive_pairing
    ) == 0
    product_signs = sorted({
        1 if left * right > 0 else -1 if left * right < 0 else 0
        for left, right in zip(bottom_plucker, state_plucker)
    })
    result = {
        "B": B,
        "top_rank": top.rank(),
        "top_state_rank": top_kernel[:10, :].rank(),
        "closure": closure,
        "closure_det": sp.factor(closure.det()),
        "state_plucker_content": state_content,
        "bottom_plucker_content": bottom_content,
        "primitive_plucker_pairing": primitive_pairing,
        "primitive_plucker_terms": [
            left * right for left, right in zip(bottom_plucker, state_plucker)
        ],
        "plucker_product_signs": product_signs,
    }
    print({
        "B": B,
        "top_rank": result["top_rank"],
        "top_state_rank": result["top_state_rank"],
        "closure_nonzero": result["closure_det"] != 0,
        "primitive_plucker_pairing": primitive_pairing,
        "plucker_product_signs": product_signs,
    }, flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--values", nargs="*", type=int, default=[5, 7])
    args = parser.parse_args()
    for value in args.values:
        audit(value)
