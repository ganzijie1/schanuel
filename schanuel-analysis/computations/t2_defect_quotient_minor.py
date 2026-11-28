"""Exact 4 x 4 certificates for quotient transversality at the T2 defect.

The first two certificate rows are the raw compatibility constraints at the
unique deficient mode.  The last two rows lift quotient coordinates of the
outgoing state through the same raw relation.  Consequently the certificate
determinant on the incoming four-plane is nonzero exactly when compatibility
cuts it to dimension two and the resulting outgoing two-plane projects
isomorphically to the fixed quotient.  For even B we also form the certificate
after the mandatory 8 -> 10 recovery.
"""

from __future__ import annotations

import argparse

import sympy as sp

from t2_boundary_signed_cone import boundary_data
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers
from t2_local_mode_pair_determinant import selected_mode_block
from t2_q_initial_state_transfer import unselected_mode_block


QUOTIENT = sp.Matrix([
    [1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, sp.Rational(3, 4), sp.Rational(1, 2),
     sp.Rational(1, 4), 0, 0],
])
C_ACTION = sp.Matrix([[-5, 48], [sp.Rational(1, 2), -5]])


def regular_solution(color: int, left_mode: int) -> sp.Matrix:
    """All 20 solved coefficients for the completed regular relation."""
    left = selected_mode_block(color, left_mode)
    middle = selected_mode_block(color, left_mode + 1)
    right = selected_mode_block(color, left_mode + 2)
    return left.row_join(middle).inv(method="DM") * (-right)


def missing_coordinate_constraints(B: int) -> tuple[sp.Matrix, sp.Matrix]:
    """Canonical defect constraints and completed regular outgoing map.

    Odd B removes the last two middle-mode columns.  Even B removes the last
    two outgoing even-mode columns.  Thus the defect compatibility equations
    are literally the corresponding two coordinates of the completed regular
    solve, with no nullspace normalization ambiguity.
    """
    color = (B + 1) // 2
    left_mode = B - 1 if B % 2 else B
    solution = regular_solution(color, left_mode)
    outgoing = solution[:10, :]
    constraints = solution[18:20, :] if B % 2 else outgoing[8:10, :]
    assert constraints.rank() == 2
    return constraints, outgoing


def supported_row_lift(matrix: sp.Matrix, target: sp.Matrix) -> sp.Matrix:
    """Return L with L*matrix=target, supported on independent matrix rows."""
    row_indices = list(matrix.T.rref()[1])
    assert len(row_indices) == matrix.cols
    square = matrix[row_indices, :]
    supported = target * square.inv(method="DM")
    lift = sp.zeros(target.rows, matrix.rows)
    for local, ambient in enumerate(row_indices):
        lift[:, ambient] = supported[:, local]
    assert lift * matrix == target
    return lift


def recovery_map(B: int, color: int) -> sp.Matrix:
    """Raw 8 -> 10 coefficient map immediately after an even-B defect."""
    assert B % 2 == 0
    next_color = color + 1
    left_mode = B - 2
    left = selected_mode_block(next_color, left_mode)
    middle = selected_mode_block(next_color, left_mode + 1)
    right = unselected_mode_block(next_color, B)
    solution = left.row_join(middle).inv(method="DM") * (-right)
    result = solution[:10, :]
    assert result.shape == (10, 8)
    return result


def defect_certificate(B: int, recovered: bool = False):
    """Return the raw 4 x 10 certificate and its structural ingredients."""
    B = int(B)
    color = (B + 1) // 2
    if B % 2:
        left_mode = B - 1
        left = selected_mode_block(color, left_mode)
        middle = unselected_mode_block(color, B)
        left_dimension = 10
    else:
        left_mode = B
        left = unselected_mode_block(color, B)
        middle = selected_mode_block(color, B + 1)
        left_dimension = 8
    relation = left.row_join(middle)
    right = selected_mode_block(color, left_mode + 2)

    annihilator = sp.Matrix.vstack(*[v.T for v in relation.T.nullspace()])
    constraints = annihilator * right
    assert constraints.shape == (2, 10) and constraints.rank() == 2

    quotient = QUOTIENT
    if recovered:
        assert B % 2 == 0
        outgoing_map = recovery_map(B, color)
        # The recovery is a relation at color color+1, hence its two ends use
        # that common local color gauge in the quotient identity Q M_e=C Q.
        gauge = diagonal_powers(sp.Integer(color + 1), UPPER_COL_J)
        outgoing_covectors = quotient * gauge * outgoing_map
    else:
        gauge = diagonal_powers(sp.Integer(color), UPPER_COL_J)
        outgoing_covectors = (
            quotient[:, :left_dimension]
            * gauge[:left_dimension, :left_dimension]
        )

    target = outgoing_covectors.row_join(
        sp.zeros(2, relation.cols - left_dimension)
    )
    lift = supported_row_lift(relation, target)
    output_pullback = -lift * right
    certificate = constraints.col_join(output_pullback)
    assert certificate.shape == (4, 10)
    return certificate, constraints, output_pullback


def audit(B: int):
    data = boundary_data(B)
    pre = data["pre_defect"]
    immediate, constraints, _ = defect_certificate(B)
    canonical_constraints, regular_outgoing = missing_coordinate_constraints(B)
    assert sp.Matrix.vstack(constraints, canonical_constraints).rank() == 2
    color = (B + 1) // 2
    input_gauge = diagonal_powers(sp.Integer(color), UPPER_COL_J)
    # This is the all-parameter local quotient theorem specialized exactly at
    # the defect.  Both ends of one raw relation use its common color gauge;
    # changing to the next color is the separately budgeted gauge leakage.
    assert sp.simplify(
        QUOTIENT * input_gauge * regular_outgoing
        - C_ACTION * QUOTIENT * input_gauge
    ) == sp.zeros(2, 10)

    canonical_minor = sp.factor(
        (canonical_constraints.col_join(QUOTIENT * input_gauge) * pre).det()
    )
    immediate_minor = sp.factor((immediate * pre).det())
    result = {
        "B": B,
        "parity": "odd" if B % 2 else "even",
        "constraint_rank_on_pre": (constraints * pre).rank(),
        "canonical_transversality_nonzero": canonical_minor != 0,
        "canonical_transversality_minor": canonical_minor,
        "immediate_certificate_nonzero": immediate_minor != 0,
        "immediate_certificate": immediate_minor,
    }
    if B % 2 == 0:
        recovered, recovered_constraints, _ = defect_certificate(B, recovered=True)
        assert recovered_constraints == constraints
        recovered_minor = sp.factor((recovered * pre).det())
        second_outgoing = regular_solution(color + 1, B - 2)[:10, :]
        recovery = recovery_map(B, color)
        # On the compatibility kernel the completed first output has last two
        # coordinates zero, so this equality identifies the actual recovery
        # with the second completed regular step.
        assert second_outgoing[:, :8] == recovery
        recovery_gauge = diagonal_powers(sp.Integer(color + 1), UPPER_COL_J)
        assert sp.simplify(
            QUOTIENT * recovery_gauge * second_outgoing
            - C_ACTION * QUOTIENT * recovery_gauge
        ) == sp.zeros(2, 10)
        canonical_recovered_minor = sp.factor((
            canonical_constraints.col_join(
                QUOTIENT * recovery_gauge * regular_outgoing
            ) * pre
        ).det())
        result.update({
            "recovered_certificate_nonzero": recovered_minor != 0,
            "recovered_certificate": recovered_minor,
            "canonical_recovered_transversality_nonzero":
                canonical_recovered_minor != 0,
            "canonical_recovered_transversality_minor":
                canonical_recovered_minor,
        })
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--values", nargs="*", type=int, default=list(range(5, 13)))
    args = parser.parse_args()
    for B in args.values:
        print(audit(B), flush=True)


if __name__ == "__main__":
    main()
