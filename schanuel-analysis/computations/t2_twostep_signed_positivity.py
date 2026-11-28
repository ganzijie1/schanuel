"""Corrected raw-transfer audit and exact two-step sign counterexample.

This file replaces an obsolete experiment whose mode differences were
shifted by two.  Here ``e`` is the right mode of the local triple
``(e-2,e-1,e)``.  The exact mode operator is therefore

    M_e = S_(e-2)^(-1) Delta_(e-2)^(-1) Delta_(e-1) S_e.

The program validates this formula directly against the raw 20 x 20 local
solve and gives an exact 2 x 2 sign-cycle counterexample to the proposed
two-step left/right sign gauge.  No numerical approximation is used.
"""

import sympy as sp

from t2_color_gauge_structure import mode_core
from t2_local_graph_gauge import (
    UPPER_COL_J,
    UPPER_COL_M,
    UPPER_ROW_M,
    diagonal_powers,
)
from t2_local_mode_pair_determinant import selected_mode_block


def mode_frame(upper_constant, mode):
    return (
        diagonal_powers(mode, UPPER_ROW_M)
        * upper_constant
        * diagonal_powers(mode, UPPER_COL_M)
    )


def constant_data():
    base = selected_mode_block(1, 1)
    upper = base[:10, :]
    graph = base[10:, :] * upper.inv(method="DM")
    return upper, graph


def corrected_mode_step(upper, graph, right_mode):
    e = sp.Integer(right_mode)
    first = mode_core(graph, e - 1) - mode_core(graph, e - 2)
    second = mode_core(graph, e) - mode_core(graph, e - 1)
    return (
        mode_frame(upper, e - 2).inv(method="DM")
        * first.inv(method="DM")
        * second
        * mode_frame(upper, e)
    )


def normalized_step(upper, graph, color, right_mode):
    j = sp.Integer(color)
    dilation = diagonal_powers((j + 1) / j, UPPER_COL_J)
    return dilation * corrected_mode_step(upper, graph, right_mode)


def raw_regular_transfer(color, right_mode):
    """The left ten coefficients solved from the raw local 20 x 20 block."""
    j = sp.Integer(color)
    e = sp.Integer(right_mode)
    left = selected_mode_block(j, e - 2)
    middle = selected_mode_block(j, e - 1)
    right = selected_mode_block(j, e)
    return (left.row_join(middle).inv(method="DM") * (-right))[:10, :]


def main():
    upper, graph = constant_data()

    # Directly tie the corrected difference indices to the source-of-truth
    # local solve, at independent exact parameter values.
    for color, right_mode in ((2, 6), (3, 8), (5, 12)):
        color_diagonal = diagonal_powers(
            sp.Integer(color), UPPER_COL_J
        )
        expected_raw = (
            color_diagonal.inv()
            * corrected_mode_step(upper, graph, right_mode)
            * color_diagonal
        )
        assert raw_regular_transfer(color, right_mode) == expected_raw

    # The proposed two-step operator follows the actual chain coupling
    # (j,e) -> (j+1,e-2).  Its sign matrix is not an outer product.
    # Use a point belonging to two genuinely regular steps of the full
    # chain.  For (j,e)=(2,12), one has B=7 and the triples (10,11,12)
    # and (8,9,10), neither of which contains the unselected mode B.
    B, j, e = 7, 2, 12
    assert e == 2 * (B - j) + 2
    two_step = (
        normalized_step(upper, graph, j + 1, e - 2)
        * normalized_step(upper, graph, j, e)
    )
    witness_indices = ((0, 0), (0, 9), (2, 0), (2, 9))
    witness = tuple(sp.factor(two_step[index]) for index in witness_indices)
    assert tuple(sp.sign(value) for value in witness) == (1, 1, -1, 1)
    sign_cycle = sp.factor(sp.prod(witness))
    assert sign_cycle < 0

    # Under arbitrary left/right diagonal sign gauges, every 2 x 2 sign
    # cycle is invariant.  A negative cycle therefore rules out an
    # entrywise-positive gauge, already at the regular-chain point (2,12).
    print(
        {
            "corrected_operator": (
                "S_(e-2)^-1 Delta_(e-2)^-1 Delta_(e-1) S_e"
            ),
            "raw_solve_checks": 3,
            "counterexample_B_j_e": (B, j, e),
            "witness_indices": witness_indices,
            "witness_entries": witness,
            "gauge_invariant_sign_cycle": sign_cycle,
            "two_step_left_right_positive_gauge": False,
        }
    )


if __name__ == "__main__":
    main()
