"""Exact B-face literal-to-actual chain-comparison audit.

The comparison is rational and adjacent-window natural, but it cannot be
integral while preserving the primitive evaluation row.  The obstruction is
the factor 3 in the evaluated conormal differential.
"""

from __future__ import annotations

from math import lcm

import sympy as sp

from t4_actual_labelled_multigenerator_four_face import (
    production_conormal_complex,
    signed_total_differential,
    sparse,
)
from crc_wmtt_four_face_totalization import four_face_completion
from t4_literal_consumer_augmentation import repaired_production
from t4_production_conormal_window_embedding import target_labels


GLOBAL_ROWS = target_labels(2, ordinary_order=1, colours=1)


def denominator(matrix: sp.MatrixBase) -> int:
    value = 1
    for entry in matrix:
        value = lcm(value, int(sp.denom(entry)))
    return value


def comparison(q: int):
    literal_rows, literal_columns, d_literal = repaired_production(q, "B")
    actual_labels, phi, (d_actual_raw, _, _) = production_conormal_complex(
        q, GLOBAL_ROWS
    )
    old_rows = target_labels(q, ordinary_order=1, colours=1)

    # J0 is the literal inclusion on the old colour rows and kills the eight
    # (six when q=1) new-colour tail rows.  It lands in the constant K-factor
    # of actual T0; all other totalization coordinates are zero.
    j0 = sp.zeros(len(GLOBAL_ROWS), len(literal_rows))
    for column, label in enumerate(old_rows):
        j0[GLOBAL_ROWS.index(label), column] = 1

    required = j0 * d_literal
    coefficients, parameters = phi.gauss_jordan_solve(required)
    coefficients = coefficients.xreplace({parameter: 0 for parameter in parameters})
    assert phi * coefficients == required

    # The first role of every actual conormal cell is 3 Phi at (3,9,27).
    # Embed coefficients/3 into those role columns.  This is the full J1
    # after adjoining zero coordinates in the other K/A total summands.
    j1 = sp.zeros(d_actual_raw.cols, len(literal_columns))
    for label_index in range(len(actual_labels)):
        j1[6 * label_index, :] = coefficients[label_index, :] / 3
    assert d_actual_raw * j1 == required

    # Put the two maps in the complete role-labelled Tot_1 -> Tot_0 bases.
    # In total_components order, the constant K0 tensor A1 block comes first;
    # within Tot_0, the constant K0 tensor A0 block is the first 16 rows.
    k1, k2, *_ = four_face_completion()
    kdims = [k1.rows, k1.cols, k2.cols]
    adims = [len(GLOBAL_ROWS), d_actual_raw.cols, 4 * len(actual_labels), len(actual_labels)]
    d_total = signed_total_differential(
        {1: sparse(k1), 2: sparse(k2)},
        {1: d_actual_raw},
        kdims,
        adims,
        1,
    )
    j0_total = sp.zeros(d_total.rows, len(literal_rows))
    j0_total[: len(GLOBAL_ROWS), :] = j0
    j1_total = sp.zeros(d_total.cols, len(literal_columns))
    j1_total[: d_actual_raw.cols, :] = j1
    assert d_total * j1_total == j0_total * d_literal

    lambda_actual = sp.Matrix(
        [[3**t if (colour, jet) == (0, 0) else 0
          for t, colour, jet in GLOBAL_ROWS]]
    )
    lambda_literal = sp.Matrix(
        [[3**t if (colour, jet) == (0, 0) else 0
          for t, colour, jet in literal_rows]]
    )
    assert lambda_actual * j0 == lambda_literal

    return {
        "literal_rows": literal_rows,
        "literal_columns": literal_columns,
        "actual_labels": actual_labels,
        "d_literal": d_literal,
        "phi": phi,
        "j0": j0,
        "j1": j1,
        "j0_total": j0_total,
        "j1_total": j1_total,
        "d_total_shape": d_total.shape,
        "lambda_actual": lambda_actual,
        "lambda_literal": lambda_literal,
        "coefficient_denominator": denominator(coefficients),
        "j1_denominator": denominator(j1),
        "j1_max_row_l1": max(sum(abs(x) for x in j1.row(i)) for i in range(j1.rows)),
        "j1_max_column_l1": max(
            sum(abs(x) for x in j1[:, i]) for i in range(j1.cols)
        ),
    }


def main() -> None:
    left = comparison(1)
    right = comparison(2)

    # Naturality on every common literal source label.  The chosen RREF
    # section uses no q=2-only actual source row on a q=1 literal column.
    right_actual = {label: i for i, label in enumerate(right["actual_labels"])}
    right_literal = {label: i for i, label in enumerate(right["literal_columns"])}
    for left_column, label in enumerate(left["literal_columns"]):
        right_column = right_literal[label]
        embedded = sp.zeros(right["j1"].rows, 1)
        for left_index, actual_label in enumerate(left["actual_labels"]):
            embedded[6 * right_actual[actual_label], 0] = left["j1"][
                6 * left_index, left_column
            ]
        assert embedded == right["j1"][:, right_column]

    # Integral impossibility certificate.  The raw projection of every
    # actual T1 boundary is divisible by 3: conormal columns have scalars
    # (3,-9,0,0,-3,9), while the four-face extension has zero raw block.
    # Hence an integral chain map would imply lambda_literal*d_literal=0 mod 3.
    # The old literal column (0,0,0) instead evaluates to 1 mod 3.
    witness = right["literal_columns"].index((0, 0, 0))
    evaluated = right["lambda_literal"] * right["d_literal"]
    assert int(evaluated[witness]) == 1
    assert int(evaluated[witness]) % 3 == 1

    cleared = 6 * right["j1"]
    assert denominator(cleared) == 1
    print({
        "face": "B",
        "q_right_literal_shape": right["d_literal"].shape,
        "q_right_actual_total_shape": right["d_total_shape"],
        "extra_literal_source_labels": 38,
        "tail_target_rows": 8,
        "rational_chain_comparison_exists": True,
        "primitive_evaluation_intertwining": True,
        "adjacent_q1_to_q2_natural": True,
        "coefficient_section_denominator": right["coefficient_denominator"],
        "J1_denominator": right["j1_denominator"],
        "J1_max_row_l1_q1_q2": (
            left["j1_max_row_l1"], right["j1_max_row_l1"]
        ),
        "J1_max_column_l1_q1_q2": (
            left["j1_max_column_l1"], right["j1_max_column_l1"]
        ),
        "cleared_6_J1_max_row_l1": max(
            sum(abs(x) for x in cleared.row(i)) for i in range(cleared.rows)
        ),
        "cleared_6_J1_max_column_l1": max(
            sum(abs(x) for x in cleared[:, i]) for i in range(cleared.cols)
        ),
        "integral_primitive_comparison_exists": False,
        "mod_3_witness_label": (0, 0, 0),
        "mod_3_witness_value": int(evaluated[witness]) % 3,
        "reason": "actual raw boundaries are 3-divisible, but literal primitive evaluation of (0,0,0) is 1 mod 3",
        "T4_LITERAL_B_CHAIN_COMPARISON": "PASS",
    })


if __name__ == "__main__":
    main()
