"""Exact graph-coordinate reduction of the post-defect T2 two-plane."""

from __future__ import annotations

import sympy as sp

from t2_boundary_signed_cone import boundary_data
from t2_invariant_quotient_section import construct_section
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers
from t2_q_initial_state_transfer import (
    apply_defect,
    propagate_regular,
    propagate_unselected_incoming,
)


KERNEL_ROWS = (1, 2, 3, 5, 6, 7, 8, 9)


def kernel_basis() -> sp.Matrix:
    basis = sp.zeros(10, 8)
    basis[1, 0], basis[0, 0] = 1, -1
    basis[2, 1], basis[0, 1] = 1, -1
    basis[3, 2], basis[0, 2] = 1, -1
    basis[5, 3], basis[4, 3] = 1, -sp.Rational(3, 4)
    basis[6, 4], basis[4, 4] = 1, -sp.Rational(1, 2)
    basis[7, 5], basis[4, 5] = 1, -sp.Rational(1, 4)
    basis[8, 6] = 1
    basis[9, 7] = 1
    return basis


def embed_state(state: sp.Matrix) -> sp.Matrix:
    if state.rows == 10:
        return state
    assert state.rows == 8
    return state.col_join(sp.zeros(2, state.cols))


def graph_coordinates(state, color, mode, quotient, section, variable):
    state = embed_state(state)
    gauge = diagonal_powers(sp.Integer(color), UPPER_COL_J)
    gauged = gauge * state
    quotient_coordinates = sp.simplify(quotient * gauged)
    assert quotient_coordinates.shape == (2, 2)
    assert quotient_coordinates.det() != 0
    normalized = sp.simplify(gauged * quotient_coordinates.inv())
    specialized_section = section.subs(variable, mode)
    vertical = sp.simplify(normalized - specialized_section)
    assert sp.simplify(quotient * vertical) == sp.zeros(2, 2)
    graph = vertical.extract(KERNEL_ROWS, range(2))
    assert sp.simplify(specialized_section + kernel_basis() * graph - normalized) == sp.zeros(10, 2)
    return quotient_coordinates, graph


def audit(B, variable, quotient, section):
    data = boundary_data(B)
    state = data["top"]
    color = 2
    defect_seen = False
    graph_records = []
    while color < B - 1:
        left_mode = 2 * (B - color)
        if B in (left_mode, left_mode + 1):
            state = apply_defect(B, color, left_mode, state)
            defect_seen = True
        else:
            state = propagate_regular(color, left_mode, state)

        if defect_seen and state.cols == 2:
            qcoords, graph = graph_coordinates(
                state, color + 1, left_mode, quotient, section, variable
            )
            graph_records.append((color, left_mode, state.rows, qcoords, graph))

        if state.rows == 8:
            next_color = color + 1
            if next_color < B - 1:
                next_left = 2 * (B - next_color)
                state = propagate_unselected_incoming(
                    next_color, next_left, state, B
                )
                color += 1
                qcoords, graph = graph_coordinates(
                    state, color + 1, next_left, quotient, section, variable
                )
                graph_records.append((color, next_left, state.rows, qcoords, graph))
        color += 1

    assert defect_seen and state.shape == (10, 2)
    final_qcoords, final_graph = graph_coordinates(
        state, B - 1, 4, quotient, section, variable
    )
    bottom = data["bottom_covectors"]
    bottom_gauge = diagonal_powers(sp.Integer(B - 1), UPPER_COL_J)
    bottom_vertical = sp.simplify(bottom * bottom_gauge.inv() * kernel_basis())
    closure = sp.simplify(bottom * state)
    predicted = sp.simplify(bottom_vertical * final_graph * final_qcoords)
    assert sp.simplify(closure - predicted) == sp.zeros(2, 2)

    return {
        "B": B,
        "post_defect_graph_records": len(graph_records),
        "all_quotient_coordinates_invertible": True,
        "bottom_vertical_pairing_det": sp.factor(
            (bottom_vertical * final_graph).det()
        ),
        "quotient_coordinate_det": sp.factor(final_qcoords.det()),
        "closure_det": sp.factor(closure.det()),
        "graph_factorization": True,
    }


def main() -> None:
    variable, quotient, _, section, _, _ = construct_section()
    print([audit(B, variable, quotient, section) for B in range(5, 13)])


if __name__ == "__main__":
    main()
