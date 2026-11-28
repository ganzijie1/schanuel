"""One exact even fixed-chart minor as a sparse bordered determinant.

The checker never forms either local inverse.  A two-stage Schur complement
packages the defect solve and mandatory recovery into one 44 x 44 determinant.
"""

from __future__ import annotations

import sympy as sp
from sympy.polys.matrices import DomainMatrix

from t2_defect_all_b_reduction import FLAG, KERNEL, SECTION, VARIABLE
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers
from t2_local_mode_pair_determinant import (
    expected_factorization, selected_mode_block,
)
from t2_q_initial_state_transfer import unselected_mode_block


TERMINAL_INVERSE_ROWS = sp.Matrix([
    [0, 0, 0, 1, 0, 0, 0, 0, -1, 0],
    [0, 0, 0, 0, 1, 1, 1, 1, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, -1, -1, -1, 0, 0, -1],
])


def selector(rows, ambient=20):
    result = sp.zeros(len(rows), ambient)
    for local, row in enumerate(rows):
        result[local, row] = 1
    return result


def clear_columns(matrix, variable):
    """Clear each column separately and return its scale product."""
    cleared = sp.zeros(*matrix.shape)
    scale = sp.Integer(1)
    denominators = []
    for column in range(matrix.cols):
        denominator = sp.Integer(1)
        for row in range(matrix.rows):
            entry_denominator = sp.fraction(sp.cancel(matrix[row, column]))[1]
            denominator = sp.lcm(denominator, entry_denominator, variable)
        denominators.append(sp.factor(denominator))
        scale *= denominator
        for row in range(matrix.rows):
            cleared[row, column] = sp.cancel(denominator * matrix[row, column])
    return cleared, sp.factor(scale), tuple(denominators)


def main():
    j = sp.symbols("j", integer=True, positive=True)

    source_frame = SECTION.subs(VARIABLE, 2*j + 2).row_join(KERNEL * FLAG)
    target_frame = SECTION.subs(VARIABLE, 2*j - 2).row_join(KERNEL * FLAG)
    assert TERMINAL_INVERSE_ROWS * target_frame == sp.zeros(4, 6).row_join(sp.eye(4))
    source_change = diagonal_powers(j, UPPER_COL_J).inv() * source_frame

    L1 = selected_mode_block(j, 2*j).row_join(selected_mode_block(j, 2*j + 1))
    R1 = selected_mode_block(j, 2*j + 2)
    L2 = selected_mode_block(j + 1, 2*j - 2).row_join(
        selected_mode_block(j + 1, 2*j - 1)
    )
    R2 = unselected_mode_block(j + 1, 2*j)
    E8 = selector(range(8))
    E10 = selector(range(10))

    Ablock = L1.row_join(sp.zeros(20)).col_join((R2 * E8).row_join(L2))
    Krows = selector((8, 9))
    det1 = expected_factorization(j, 2*j, 2*j + 1)
    det2 = expected_factorization(j + 1, 2*j - 2, 2*j - 1)
    target_rows = TERMINAL_INVERSE_ROWS * diagonal_powers(j + 1, UPPER_COL_J)
    cases = (
        ("KA", (0, 1, 2, 6), target_rows[:2, :]),
        ("KC", (0, 1, 2, 8), target_rows[2:, :]),
        ("KAC", (0, 1, 2, 6, 7, 8), target_rows),
    )
    records = {}
    t = sp.symbols("t", nonnegative=True)
    for name, chart, Hrows in cases:
        size = len(chart)
        G, column_scale, column_denominators = clear_columns(
            source_change[:, list(chart)], j
        )
        Bblock = (R1 * G).col_join(sp.zeros(20, size))
        Oblock = Krows.row_join(sp.zeros(2, 20)).col_join(
            sp.zeros(Hrows.rows, 20).row_join(Hrows * E10)
        )
        bordered = Ablock.row_join(Bblock).col_join(
            Oblock.row_join(sp.zeros(size))
        )
        assert bordered.shape == (40 + size, 40 + size)
        bordered_det = sp.factor(
            DomainMatrix.from_Matrix(bordered).to_field().det().as_expr()
        )
        cleared_minor = sp.factor(bordered_det / (det1 * det2))
        assert cleared_minor != 0
        minor = sp.factor(cleared_minor / column_scale)
        numerator, denominator = sp.fraction(sp.cancel(minor))
        shifted_numerator = sp.Poly(sp.expand(numerator.subs(j, t + 3)), t)
        shifted_denominator = sp.Poly(sp.expand(denominator.subs(j, t + 3)), t)
        numerator_one_sign = (
            all(value > 0 for value in shifted_numerator.all_coeffs())
            or all(value < 0 for value in shifted_numerator.all_coeffs())
        )
        denominator_positive = all(
            value > 0 for value in shifted_denominator.all_coeffs()
        )
        assert numerator_one_sign and denominator_positive
        records[name] = {
            "chart": chart,
            "bordered_shape": bordered.shape,
            "column_denominators": column_denominators,
            "minor": minor,
            "minor_num_den_degrees": (
                sp.degree(numerator, j), sp.degree(denominator, j)
            ),
            "all_j_nonzero": True,
        }

    print({
        "parameter": "B=2j, j>=3",
        "explicit_local_inverse_formed": False,
        "records": records,
        "all_three_even_charts_nonzero_for_every_j_ge_3": True,
        "T2_DEFECT_EVEN_BORDERED_MINOR": "PASS",
    })


if __name__ == "__main__":
    main()
