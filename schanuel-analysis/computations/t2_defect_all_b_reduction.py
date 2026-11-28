"""Low-memory all-B reduction for the terminal central-defect interface.

This checker does not interpolate in B.  It verifies the exact exterior
linear-algebra reduction and records finite exact parity samples separately.
"""

from __future__ import annotations

from itertools import combinations
from math import lcm

import sympy as sp

from t2_defect_quotient_minor import missing_coordinate_constraints, recovery_map
from t2_grassmann_graph_state import kernel_basis
from t2_invariant_quotient_section import construct_section
from t2_kernel_invariant_flag import constant_flag_basis
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers

VARIABLE, _, _, SECTION, _, _ = construct_section()
FLAG = constant_flag_basis()
KERNEL = kernel_basis()


def common_denominator(matrix: sp.Matrix) -> int:
    result = 1
    for value in matrix:
        result = lcm(result, int(sp.denom(sp.cancel(value))))
    return result


def low_dimensional_factors(B: int):
    """Return K,A,C for the terminal C1 wedge C3 interface at integer B."""
    constraints, outgoing = missing_coordinate_constraints(B)
    colour = (B + 1) // 2
    source_mode = B + 1 if B % 2 else B + 2
    source_gauge = diagonal_powers(sp.Integer(colour), UPPER_COL_J)
    source_frame = SECTION.subs(VARIABLE, source_mode).row_join(KERNEL * FLAG)
    K = (constraints * source_gauge.inv() * source_frame).applyfunc(sp.cancel)

    if B % 2:
        target_mode = B - 1
        target_gauge = source_gauge
        raw_map = outgoing
    else:
        target_mode = B - 2
        target_gauge = diagonal_powers(sp.Integer(colour + 1), UPPER_COL_J)
        raw_map = recovery_map(B, colour) * outgoing[:8, :]
    target_frame = SECTION.subs(VARIABLE, target_mode).row_join(KERNEL * FLAG)
    coordinate_map = (
        target_frame.inv(method="DM") * target_gauge * raw_map
        * source_gauge.inv() * source_frame
    ).applyfunc(sp.cancel)
    return K, coordinate_map[6:8, :], coordinate_map[8:10, :]


def terminal_matrix(K: sp.Matrix, A: sp.Matrix, C: sp.Matrix) -> sp.Matrix:
    """The 4 x 210 terminal map via four-covector determinants."""
    output_pairs = ((0, 0), (0, 1), (1, 0), (1, 1))
    source_fours = tuple(combinations(range(10), 4))
    return sp.Matrix([
        [sp.cancel(sp.Matrix.vstack(K, A[a, :], C[c, :])[:, four].det())
         for four in source_fours]
        for a, c in output_pairs
    ])


def quotient_rank_formula(K: sp.Matrix, A: sp.Matrix, C: sp.Matrix):
    rK = K.rank()
    rKA = K.col_join(A).rank()
    rKC = K.col_join(C).rank()
    rKAC = K.col_join(A).col_join(C).rank()
    a = rKA - rK
    b = rKC - rK
    intersection = rKA + rKC - rK - rKAC
    predicted = a * b - intersection * (intersection + 1) // 2
    return (rKA, rKC, rKAC), (a, b, intersection), predicted


def audit(B: int, verify_exterior: bool = False):
    K, A, C = low_dimensional_factors(B)
    ranks, quotient_dimensions, predicted = quotient_rank_formula(K, A, C)
    verified_terminal_rank = None
    if verify_exterior:
        verified_terminal_rank = terminal_matrix(K, A, C).rank()
        assert verified_terminal_rank == predicted
    stacks = (K.col_join(A), K.col_join(C), K.col_join(A).col_join(C))
    pivots = tuple(tuple(matrix.rref()[1]) for matrix in stacks)
    pivot_signs = tuple(
        sp.sign(matrix[:, list(pivot)].det())
        for matrix, pivot in zip(stacks, pivots)
    )
    return {
        "B": B,
        "parity": "odd" if B % 2 else "even_recovered",
        "stack_ranks": ranks,
        "quotient_dimensions_a_b_intersection": quotient_dimensions,
        "predicted_terminal_rank": predicted,
        "verified_terminal_rank": verified_terminal_rank,
        "pivot_charts": pivots,
        "pivot_signs": pivot_signs,
        "fixed_frame_factor_denominator": common_denominator(
            K.col_join(A).col_join(C)
        ),
    }


def main():
    records = tuple(audit(B, verify_exterior=B in (5, 6)) for B in range(5, 17))
    assert all(record["stack_ranks"] == (4, 4, 6) for record in records)
    print({
        "all_B_reduction_theorem": (
            "rank terminal = a*b-c*(c+1)/2; full rank iff stack ranks 4,4,6"
        ),
        "finite_exact_sample_range": (5, 16),
        "direct_exterior_cross_checks": (5, 6),
        "records": records,
        "parity_chart_stability_claimed_all_B": False,
        "all_B_nonvanishing_claimed": False,
        "minimum_lattice_denominator_computed": False,
        "BIR_index_computed": False,
        "T2_DEFECT_ALL_B_REDUCTION": "PASS",
    })


if __name__ == "__main__":
    main()
