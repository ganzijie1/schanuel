"""Exact two-parameter diagonal gauge for the A=3 selected-mode graph."""

import sympy as sp

from t2_local_mode_pair_determinant import selected_mode_block


ROW_M = (2, 2, 3, 3, 3, 3, 4, 4, 4, 4)
COL_M = (0, 0, 0, 0, 1, 1, 1, 1, 2, 2)
ROW_J = (0, -1, 3, 2, 1, 0, 4, 3, 2, 1)
COL_J = (0, -1, -2, -3, 1, 0, -1, -2, 2, 1)

# Exact row/column weights for the upper graph chart U(j,m).  These are
# different from the right weights of R_j(m): the latter are the row weights
# of U because R=L U^{-1}.
UPPER_ROW_J = COL_J
UPPER_COL_J = (0, 1, 2, 3, -1, 0, 1, 2, 3, 2)
UPPER_ROW_M = COL_M
UPPER_COL_M = (0, 0, 0, 0, -1, -1, -1, -1, 0, -1)


def diagonal_powers(variable, exponents):
    return sp.diag(*[variable**exponent for exponent in exponents])


def main():
    color, mode = sp.symbols("j m", nonzero=True)
    block = selected_mode_block(color, mode)
    upper = block[:10, :]
    lower = block[10:, :]
    assert sp.factor(upper.det()) == color**8 * mode**3 / 2

    upper_constant = selected_mode_block(1, 1)[:10, :]
    upper_expected = (
        diagonal_powers(color, UPPER_ROW_J)
        * diagonal_powers(mode, UPPER_ROW_M)
        * upper_constant
        * diagonal_powers(color, UPPER_COL_J)
        * diagonal_powers(mode, UPPER_COL_M)
    )
    assert upper == upper_expected

    graph = sp.simplify(lower * upper.inv(method="DM"))
    constant = selected_mode_block(1, 1)
    constant_graph = sp.simplify(
        constant[10:, :] * constant[:10, :].inv(method="DM")
    )
    expected = (
        diagonal_powers(mode, ROW_M)
        * diagonal_powers(color, ROW_J)
        * constant_graph
        * diagonal_powers(color, [-value for value in COL_J])
        * diagonal_powers(mode, [-value for value in COL_M])
    )
    assert graph == expected

    bulk = upper[:8, :8]
    endpoint = upper[:8, 8:]
    bottom_bulk = upper[8:, :8]
    bottom_endpoint = upper[8:, 8:]
    schur = sp.simplify(
        bottom_endpoint - bottom_bulk * bulk.inv() * endpoint
    )
    expected_schur = (
        sp.diag(color**5 * mode**2, color**4 * mode**2)
        * sp.Matrix([[-2, -1], [sp.Rational(17, 2), 4]])
        * sp.diag(1, 1 / (color * mode))
    )
    assert schur == expected_schur

    def color_gauge(value):
        return (
            diagonal_powers(value, [-entry for entry in COL_J])
            * selected_mode_block(value, mode)[:10, :]
        )

    color_transition = sp.simplify(
        color_gauge(color + 1) * color_gauge(color).inv(method="DM")
    )
    assert color_transition[:4, 4:] == sp.zeros(4, 6)
    assert color_transition[:4, :4] == sp.diag(*[
        ((color + 1) / color) ** degree for degree in range(4)
    ])
    assert sum(entry != 0 for entry in color_transition) == 44


    # In the exact weight basis the shared-mode color transition is diagonal.
    # S_m is independent of the color j.
    mode_frame = (
        diagonal_powers(mode, UPPER_ROW_M)
        * upper_constant
        * diagonal_powers(mode, UPPER_COL_M)
    )
    expected_transition = (
        mode_frame
        * diagonal_powers((color + 1) / color, UPPER_COL_J)
        * mode_frame.inv(method="DM")
    )
    assert sp.simplify(color_transition - expected_transition) == sp.zeros(10)

    previous_mode_frame = (
        diagonal_powers(mode - 2, UPPER_ROW_M)
        * upper_constant
        * diagonal_powers(mode - 2, UPPER_COL_M)
    )
    mode_frame_change = sp.simplify(
        previous_mode_frame.inv(method="DM") * mode_frame
    )
    assert sp.factor(mode_frame_change.det()) == (mode / (mode - 2)) ** 3
    mode_order = (0, 1, 2, 3, 4, 5, 8, 6, 7, 9)
    ordered_change = mode_frame_change.extract(mode_order, mode_order)
    assert ordered_change[:4, :4] == sp.eye(4)
    assert ordered_change[:4, 4:] == sp.zeros(4, 6)
    assert ordered_change[4:7, 7:] == sp.zeros(3, 3)
    assert sp.factor(ordered_change[4:7, 4:7].det()) == (
        mode / (mode - 2)
    ) ** 2
    assert ordered_change[7:, 7:] == sp.diag(1, 1, mode / (mode - 2))
    print({
        "det_upper": sp.factor(upper.det()),
        "row_mode_weights": ROW_M,
        "column_mode_weights": COL_M,
        "row_color_weights": ROW_J,
        "column_color_weights": COL_J,
        "upper_row_color_weights": UPPER_ROW_J,
        "upper_column_color_weights": UPPER_COL_J,
        "upper_row_mode_weights": UPPER_ROW_M,
        "upper_column_mode_weights": UPPER_COL_M,
        "endpoint_schur": schur,
        "color_transition_nonzeros": 44,
        "color_transition_top_flag": color_transition[:4, :4],
        "mode_frame_change_nonzeros": sum(
            entry != 0 for entry in mode_frame_change
        ),
        "mode_frame_change_determinant": sp.factor(mode_frame_change.det()),
        "mode_frame_change_blocks": "4|3|1|1|1",
    })


if __name__ == "__main__":
    main()
