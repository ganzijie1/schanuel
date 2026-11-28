"""All-B symbolic rank theorem for the T2 top state and fixed quotient.

The top cap is a 34 by 38 raw tight block.  Its first ten columns are the
incoming mode 2B-2 and its remaining 28 columns are exclusive.  We avoid a
generic kernel or inverse:

* one explicit 28 by 28 exclusive minor proves that projection of the
  four-dimensional top kernel to the incoming ten-space is injective;
* one explicit 36 by 36 minor after appending Q D(2) proves that the fixed
  quotient has rank two on that top state.
"""

from __future__ import annotations

import sympy as sp
from sympy.polys.matrices import DomainMatrix

from t2_bottom_plucker_content import raw_entry
from t2_local_graph_gauge import UPPER_COL_J, diagonal_powers
from t2_q_initial_state_transfer import indices_by_color_and_mode, tight_data


QUOTIENT = sp.Matrix(
    [
        [1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
        [
            0,
            0,
            0,
            0,
            1,
            sp.Rational(3, 4),
            sp.Rational(1, 2),
            sp.Rational(1, 4),
            0,
            0,
        ],
    ]
)

EXCLUSIVE_PIVOT_ROWS = (
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14,
    15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 29,
)


def symbolic_top_block():
    B = sp.symbols("B", integer=True, positive=True)
    rows, columns, tight = tight_data(5)
    row_groups, column_groups = indices_by_color_and_mode(rows, columns)
    row_indices = row_groups[0] + row_groups[1]
    sample_modes = (8, 9, 10, 11)
    column_indices = sum(
        (column_groups[mode] for mode in sample_modes), []
    )
    mode_map = {
        8: 2 * B - 2,
        9: 2 * B - 1,
        10: 2 * B,
        11: 2 * B + 1,
    }
    symbolic_columns = [
        (is_endpoint, mode_map[mode], multiplier, jet)
        for is_endpoint, mode, multiplier, jet in (
            columns[index] for index in column_indices
        )
    ]
    block = [
        [
            raw_entry(rows[row_index], symbolic_columns[local_column])
            if tight[row_index][column_index]
            else 0
            for local_column, column_index in enumerate(column_indices)
        ]
        for row_index in row_indices
    ]
    return B, block


def exclusive_pivot_minor(B, block):
    entries = [
        [block[row][column] for column in range(10, 38)]
        for row in EXCLUSIVE_PIVOT_ROWS
    ]
    determinant = sp.factor(
        DomainMatrix.from_list_sympy(28, 28, entries).det().as_expr()
    )
    expected = B**2 * (2 * B - 1) ** 2 * (16 * B - 5) / 1728
    assert sp.factor(determinant - expected) == 0
    return determinant


def quotient_augmented_minor(B, block):
    quotient_in_raw_color = QUOTIENT * diagonal_powers(
        sp.Integer(2), UPPER_COL_J
    )
    augmented = [row[:36] for row in block]
    augmented.extend(
        [
            [
                quotient_in_raw_color[row, column] if column < 10 else 0
                for column in range(36)
            ]
            for row in range(2)
        ]
    )
    determinant = sp.factor(
        DomainMatrix.from_list_sympy(36, 36, augmented).det().as_expr()
    )
    polynomial = (
        165888 * B**11
        - 1009152 * B**10
        + 2814912 * B**9
        - 4746528 * B**8
        + 5374416 * B**7
        - 4295064 * B**6
        + 2478264 * B**5
        - 1036308 * B**4
        + 309014 * B**3
        - 62706 * B**2
        + 7755 * B
        - 433
    )
    expected = -B**2 * (B - 1) ** 2 * (2 * B - 1) ** 2 * polynomial / 69984
    assert sp.factor(determinant - expected) == 0

    x = sp.symbols("x", nonnegative=True)
    shifted = sp.Poly(sp.expand(polynomial.subs(B, x + 1)), x)
    coefficients = shifted.all_coeffs()
    assert all(coefficient > 0 for coefficient in coefficients)
    assert coefficients == [
        165888,
        815616,
        1847232,
        2547360,
        2383824,
        1594008,
        777912,
        276684,
        70022,
        11952,
        1233,
        58,
    ]
    return determinant, polynomial, coefficients


def main():
    B, block = symbolic_top_block()
    exclusive = exclusive_pivot_minor(B, block)
    augmented, polynomial, coefficients = quotient_augmented_minor(B, block)
    print(
        {
            "domain": "B>=4",
            "top_shape": (34, 38),
            "exclusive_pivot_minor": exclusive,
            "top_rank": 34,
            "top_kernel_dimension": 4,
            "incoming_projection_injective": True,
            "quotient_color_gauge": "Q*diag(2^w)",
            "augmented_pivot_columns": tuple(range(36)),
            "augmented_minor": augmented,
            "positive_shifted_polynomial": sp.expand(polynomial.subs(B, sp.Symbol("x") + 1)),
            "shifted_coefficients": coefficients,
            "top_state_quotient_rank": 2,
        }
    )


if __name__ == "__main__":
    main()
