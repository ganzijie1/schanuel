"""Audit whether the fixed T2 spectral factor has a fixed subspace.

The common characteristic factor x^2 + 10*x + 1 gives a two-dimensional
primary subspace for each corrected transfer.  It does not by itself imply
that these subspaces agree as the mode parameter varies.  This script tests
that distinction in exact rational arithmetic after raw-solve calibration.
"""

from __future__ import annotations

import sympy as sp

from t2_corrected_mode_spectral import calibrated_data, corrected_step


def fixed_factor_space(matrix: sp.Matrix, dual: bool = False) -> sp.Matrix:
    operator = matrix * matrix + 10 * matrix + sp.eye(matrix.rows)
    if dual:
        operator = operator.T
    basis = operator.nullspace()
    return sp.Matrix.hstack(*basis)


def intersection_dimension(left: sp.Matrix, right: sp.Matrix) -> int:
    joined = left.row_join(-right)
    relations = joined.nullspace()
    if not relations:
        return 0
    left_coefficients = sp.Matrix.hstack(*relations)[: left.cols, :]
    return left_coefficients.rank()


def main() -> None:
    upper, graph = calibrated_data()
    modes = (6, 8, 12)
    spaces = {
        mode: fixed_factor_space(corrected_step(upper, graph, mode))
        for mode in modes
    }
    dual_spaces = {
        mode: fixed_factor_space(corrected_step(upper, graph, mode), dual=True)
        for mode in modes
    }
    dual_basis_rrefs = {
        mode: space.T.rref()[0] for mode, space in dual_spaces.items()
    }
    quotient_actions = {}
    rref_quotient_actions = {}
    for mode in modes:
        matrix = corrected_step(upper, graph, mode)
        dual = dual_spaces[mode]
        column_action = dual.gauss_jordan_solve(matrix.T * dual)[0]
        quotient_actions[mode] = sp.simplify(column_action.T)
        rref_quotient = dual_basis_rrefs[mode]
        rref_column_basis = rref_quotient.T
        rref_column_action = rref_column_basis.gauss_jordan_solve(
            matrix.T * rref_column_basis
        )[0]
        rref_quotient_actions[mode] = sp.simplify(rref_column_action.T)

    results = []
    for mode, space in spaces.items():
        assert space.rows == 10 and space.cols == 2
        results.append(
            {
                "right_mode": mode,
                "fixed_factor_space_dimension": space.rank(),
                "basis_rref": space.T.rref()[0],
            }
        )

    comparisons = []
    dual_comparisons = []
    for index, left_mode in enumerate(modes):
        for right_mode in modes[index + 1 :]:
            left = spaces[left_mode]
            right = spaces[right_mode]
            comparisons.append(
                {
                    "modes": (left_mode, right_mode),
                    "sum_dimension": left.row_join(right).rank(),
                    "intersection_dimension": intersection_dimension(left, right),
                    "same_subspace": left.row_join(right).rank() == 2,
                }
            )
            dual_left = dual_spaces[left_mode]
            dual_right = dual_spaces[right_mode]
            dual_comparisons.append(
                {
                    "modes": (left_mode, right_mode),
                    "sum_dimension": dual_left.row_join(dual_right).rank(),
                    "intersection_dimension": intersection_dimension(
                        dual_left, dual_right
                    ),
                    "same_quotient": dual_left.row_join(dual_right).rank() == 2,
                }
            )

    print(
        {
            "spaces": results,
            "dual_basis_rrefs": dual_basis_rrefs,
            "quotient_actions": quotient_actions,
            "rref_quotient_actions": rref_quotient_actions,
            "subspace_comparisons": comparisons,
            "quotient_comparisons": dual_comparisons,
        }
    )


if __name__ == "__main__":
    main()
