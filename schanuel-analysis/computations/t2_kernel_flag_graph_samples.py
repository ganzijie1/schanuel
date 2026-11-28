"""Finite exact projection checks for actual post-defect T2 graph states."""

from __future__ import annotations

from t2_boundary_signed_cone import boundary_data
from t2_grassmann_graph_state import graph_coordinates
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis, hyperbolic_plane
from t2_q_initial_state_transfer import (
    apply_defect,
    propagate_regular,
    propagate_unselected_incoming,
)


def audit(B, variable, quotient, section, plane, flag_inverse):
    data = boundary_data(B)
    state = data["top"]
    color = 2
    defect_seen = False
    ranks = []

    def record(current, current_color, current_mode):
        _, graph = graph_coordinates(
            current, current_color, current_mode, quotient, section, variable
        )
        transverse_rank = plane.row_join(graph).rank()
        hyperbolic_coordinate_rank = (flag_inverse * graph)[:2, :].rank()
        assert transverse_rank == 4
        assert hyperbolic_coordinate_rank == 2
        ranks.append((transverse_rank, hyperbolic_coordinate_rank))

    while color < B - 1:
        left_mode = 2 * (B - color)
        if B in (left_mode, left_mode + 1):
            state = apply_defect(B, color, left_mode, state)
            defect_seen = True
        else:
            state = propagate_regular(color, left_mode, state)

        if defect_seen and state.cols == 2:
            record(state, color + 1, left_mode)

        if state.rows == 8 and color + 1 < B - 1:
            next_color = color + 1
            next_mode = 2 * (B - next_color)
            state = propagate_unselected_incoming(
                next_color, next_mode, state, B
            )
            color += 1
            record(state, color + 1, next_mode)
        color += 1

    record(state, B - 1, 4)
    return {"B": B, "records": len(ranks), "ranks": ranks}


def main():
    variable, quotient, _, section, _, _ = construct_section()
    plane = hyperbolic_plane()
    flag_inverse = constant_flag_basis().inv()
    results = [
        audit(B, variable, quotient, section, plane, flag_inverse)
        for B in range(5, 13)
    ]
    print(
        {
            "domain_checked": "5<=B<=12",
            "actual_graph_equals_hyperbolic_plane": False,
            "all_graphs_transverse_to_hyperbolic_plane": True,
            "all_hyperbolic_coordinate_projections_rank_two": True,
            "samples": results,
            "all_B_theorem": False,
        }
    )


if __name__ == "__main__":
    main()
