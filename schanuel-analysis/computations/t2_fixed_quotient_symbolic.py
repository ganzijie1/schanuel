"""Symbolic proof of the fixed two-dimensional quotient of corrected T2.

Only two transposed systems are solved.  We avoid forming and simplifying
the full generic corrected transfer.
"""

from __future__ import annotations

import sympy as sp

from t2_color_gauge_structure import mode_core
from t2_corrected_mode_spectral import constant_data, mode_frame
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers


def main() -> None:
    e = sp.symbols("e", nonzero=True)
    upper, graph = constant_data()

    delta_left = mode_core(graph, e - 1) - mode_core(graph, e - 2)
    delta_right = mode_core(graph, e) - mode_core(graph, e - 1)
    pencil_left = delta_left * mode_frame(upper, e - 2)
    pencil_right = delta_right * mode_frame(upper, e)

    quotient = sp.Matrix(
        [
            [1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 1, sp.Rational(3, 4), sp.Rational(1, 2),
             sp.Rational(1, 4), 0, 0],
        ]
    )
    expected_action = sp.Matrix([[-5, 48], [sp.Rational(1, 2), -5]])

    transported_dual = pencil_left.T.inv(method="DM") * quotient.T
    residual = (transported_dual.T * pencil_right - expected_action * quotient)
    residual = residual.applyfunc(sp.factor)
    assert residual == sp.zeros(2, 10)
    assert expected_action.charpoly().as_expr() == sp.Symbol("lambda") ** 2 + 10 * sp.Symbol("lambda") + 1

    color = sp.Integer(2)
    color_transition = diagonal_powers(
        sp.Rational(color + 1, color), UPPER_COL_J
    )
    quotient_after_color_change = quotient * color_transition
    color_span_rank = quotient.col_join(quotient_after_color_change).rank()
    assert color_span_rank == 4

    print(
        {
            "quotient": quotient,
            "action": expected_action,
            "identity": "Q M_e = C Q",
            "symbolic_residual_zero": True,
            "color_2_to_3_joint_row_rank": color_span_rank,
            "fixed_quotient_preserved_by_color_gauge": False,
        }
    )


if __name__ == "__main__":
    main()
