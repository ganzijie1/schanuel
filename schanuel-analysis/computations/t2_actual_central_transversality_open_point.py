"""Exact low-memory audit of the first actual T2 exterior-chain open point.

The all-B rank theorem for the ambient defect map does not decide whether
the one decomposable line selected by the top cap is killed.  This checker
verifies the exact decomposable-line criterion, checks a finite regression
window, and gives a same-local-data counterexample to the invalid rank-only
inference.  It deliberately makes no all-B claim about the actual line.
"""

from itertools import combinations
from pathlib import Path

import sympy as sp

from t2_boundary_signed_cone import boundary_data
from t2_defect_quotient_minor import (
    QUOTIENT,
    missing_coordinate_constraints,
    recovery_map,
)
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers


PAIRS = tuple(combinations(range(10), 2))
FOURS = tuple(combinations(range(10), 4))


def wedge_coordinates(frame: sp.Matrix, degree: int) -> sp.Matrix:
    rows = tuple(combinations(range(frame.rows), degree))
    columns = tuple(range(degree))
    assert frame.cols == degree
    return sp.Matrix([frame.extract(row, columns).det() for row in rows])


def contraction_two(covectors: sp.Matrix) -> sp.Matrix:
    """Matrix of i_(k_1)i_(k_0): wedge^4 Q^10 -> wedge^2 Q^10."""
    assert covectors.shape == (2, 10)
    pair_index = {pair: index for index, pair in enumerate(PAIRS)}
    result = sp.zeros(len(PAIRS), len(FOURS))
    for column, four in enumerate(FOURS):
        for first_position, first_coordinate in enumerate(four):
            triple = four[:first_position] + four[first_position + 1 :]
            first = (-1) ** first_position * covectors[0, first_coordinate]
            for second_position, second_coordinate in enumerate(triple):
                pair = triple[:second_position] + triple[second_position + 1 :]
                result[pair_index[pair], column] += (
                    first * (-1) ** second_position
                    * covectors[1, second_coordinate]
                )
    return result


def compound_two(matrix: sp.Matrix) -> sp.Matrix:
    return sp.Matrix([
        [matrix.extract(output, source).det() for source in PAIRS]
        for output in PAIRS
    ])


def completed_outgoing(B: int, outgoing: sp.Matrix) -> sp.Matrix:
    if B % 2:
        return outgoing
    colour = (B + 1) // 2
    return recovery_map(B, colour) * outgoing[:8, :]


def actual_record(B: int):
    data = boundary_data(B)
    pre = data["pre_defect"]
    constraints, outgoing = missing_coordinate_constraints(B)
    completed = completed_outgoing(B, outgoing)

    tau = wedge_coordinates(pre, 4)
    contraction = contraction_two(constraints)
    contracted = contraction * tau
    defect_image = compound_two(completed) * contracted

    assert pre.shape == (10, 4) and pre.rank() == 4
    assert constraints.rank() == 2
    assert sp.Matrix.vstack(constraints, completed).rank() == 10
    assert (contracted == sp.zeros(45, 1)) == (
        (constraints * pre).rank() < 2
    )
    assert (defect_image == sp.zeros(45, 1)) == (
        (constraints * pre).rank() < 2
    )

    # The Q-initial transfer computes the same outgoing two-plane, up to its
    # canonical choice of basis.  Equality of projective Pluecker points is
    # tested by rank one of the two-column coordinate packet.
    post = (
        data["recovered_post_defect"]
        if data["recovered_post_defect"] is not None
        else data["post_defect"]
    )
    post_plucker = wedge_coordinates(post, 2)
    assert sp.Matrix.hstack(defect_image, post_plucker).rank() == 1
    return {
        "B": B,
        "parity": "odd" if B % 2 else "even_recovered",
        "constraint_rank_on_actual_plane": (constraints * pre).rank(),
        "D_B_tau_B_nonzero": defect_image != sp.zeros(45, 1),
        "actual_post_plane_matches_projectively": True,
    }


def rank_only_counterexample():
    """Use the actual B=5 local maps but replace only the selected four-plane."""
    B = 5
    constraints, outgoing = missing_coordinate_constraints(B)
    colour = (B + 1) // 2
    quotient = QUOTIENT * diagonal_powers(sp.Integer(colour), UPPER_COL_J)

    kernel = sp.Matrix.hstack(*constraints.nullspace())
    assert kernel.shape == (10, 8)
    quotient_on_kernel = quotient * kernel
    assert quotient_on_kernel.rank() == 2
    quotient_pivots = list(quotient_on_kernel.rref()[1])
    chosen = quotient_pivots[:2]
    chosen += [index for index in range(8) if index not in chosen][:2]
    alternative = kernel[:, chosen]
    assert alternative.rank() == 4
    assert (quotient * alternative).rank() == 2
    assert constraints * alternative == sp.zeros(2, 4)

    alternative_tau = wedge_coordinates(alternative, 4)
    killed = compound_two(outgoing) * contraction_two(constraints) * alternative_tau
    assert killed == sp.zeros(45, 1)
    return {
        "parameter": B,
        "same_actual_local_constraints_and_outgoing_map": True,
        "alternative_plane_dimension": alternative.rank(),
        "alternative_quotient_rank": (quotient * alternative).rank(),
        "alternative_line_killed_by_D_B": True,
        "consequence": "ambient rank plus quotient rank does not imply D_B tau_B != 0",
    }


def main():
    root = Path(__file__).resolve().parents[1]
    report = (root / "T2-ACTUAL-CENTRAL-TRANSVERSALITY-FIRST-OPEN-POINT.md").read_text(
        encoding="utf-8"
    )
    for anchor in (
        "rank(K_B U_B)=2",
        "D_B tau_B != 0",
        "LOGICAL NON-IMPLICATION",
        "ACTUAL ALL-B STATEMENT: OPEN",
        "finite regression is not extrapolation",
    ):
        assert anchor in report

    records = tuple(actual_record(B) for B in range(5, 13))
    assert all(record["D_B_tau_B_nonzero"] for record in records)
    print({
        "exact_decomposable_line_criterion": "D_B tau(U) != 0 iff rank(K_B U)=2",
        "finite_regression": records,
        "rank_only_counterexample": rank_only_counterexample(),
        "all_B_actual_line_nonvanishing_proved": False,
        "all_B_actual_line_vanishing_refuted": False,
        "finite_sample_used_as_global_theorem": False,
        "T2_ACTUAL_CENTRAL_TRANSVERSALITY_OPEN_POINT": "PASS",
    })


if __name__ == "__main__":
    main()
