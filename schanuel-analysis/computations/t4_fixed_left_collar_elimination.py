#!/usr/bin/env python3
"""Fixed unimodular elimination of the recentered production left collar.

The proof is local.  For the two Toeplitz blocks A,B it emits fixed integral
matrices V,U,X with AV=[C|0], U C=I, B ker(A)=A X, and B X=0.  These
identities split four unit pivots from every raw adjacent window without a
propagating tail.  A fixed role change turns the actual conormal row into
(3,0,...,0), giving four 3-pivots and 32 zero added source columns.
"""

from __future__ import annotations

import sympy as sp

from t4_actual_labelled_multigenerator_four_face import production_conormal_complex
from t4_production_conormal_window_embedding import (
    phi_entry,
    production_matrix,
    source_labels,
    target_labels,
)


def toeplitz_blocks() -> tuple[sp.Matrix, sp.Matrix]:
    columns = [(0, mode, order) for mode in range(2) for order in range(3)]
    rows0 = [(0, colour, jet) for colour in range(2) for jet in range(2)]
    rows1 = [(1, colour, jet) for colour in range(2) for jet in range(2)]
    a = sp.Matrix([[phi_entry(row, column) for column in columns] for row in rows0])
    b = sp.Matrix([[phi_entry(row, column) for column in columns] for row in rows1])
    return a, b


def fixed_data():
    a, b = toeplitz_blocks()
    pivots = (0, 1, 2, 4)
    pivot_columns = sp.Matrix.hstack(*[sp.eye(6)[:, index] for index in pivots])
    k = sp.Matrix.hstack(
        sp.Matrix([1, -2, -1, -1, 2, 0]),
        sp.Matrix([0, 0, -2, 0, 0, 1]),
    )
    v = pivot_columns.row_join(k)
    c = a * pivot_columns
    u = c.inv()
    x = sp.Matrix(
        [
            [0, 0],
            [0, 2],
            [0, -2],
            [0, 0],
            [-1, -2],
            [1, 2],
        ]
    )
    assert int(v.det()) == 1
    assert int(c.det()) == -1
    assert all(entry.q == 1 for entry in u)
    assert a * v == c.row_join(sp.zeros(4, 2))
    assert u * c == sp.eye(4)
    assert b * k == a * x
    assert b * x == sp.zeros(4, 2)
    return a, b, pivot_columns, k, v, c, u, x


def eliminate_left_collar(phi_next: sp.Matrix, phi_old: sp.Matrix) -> sp.Matrix:
    """Apply the fixed local row/column operations to Phi_(q+1)."""
    a, b, pivots, k, v, _, u, x = fixed_data()
    rows, cols = phi_next.shape

    # Change only the six new left source columns by V.
    column_v = sp.diag(v, sp.eye(cols - 6))
    transformed = phi_next * column_v

    # Normalize the four top pivot rows, then clear their entries one block
    # below. Top rows have zero support outside the first source block.
    row_u = sp.diag(u, sp.eye(rows - 4))
    transformed = row_u * transformed
    clear = sp.eye(rows)
    clear[4:8, 0:4] = -(b * pivots)
    transformed = clear * transformed

    # The two kernel columns now equal B K in the first shifted row block.
    # Subtract the next six core columns with coefficients X. Since B X=0,
    # this creates no tail in the following row block.
    column_clear = sp.eye(cols)
    column_clear[6:12, 4:6] = -x
    transformed = transformed * column_clear

    expected = sp.zeros(rows, cols)
    expected[:4, :4] = sp.eye(4)
    expected[4:, 6:] = phi_old
    assert transformed == expected
    return transformed


def role_change() -> sp.Matrix:
    primitive = sp.Matrix([[1, -3, 0, 0, -1, 3]])
    w = sp.eye(6)
    for column in range(1, 6):
        w[0, column] = -primitive[column]
    assert int(w.det()) == 1
    assert primitive * w == sp.Matrix([[1, 0, 0, 0, 0, 0]])
    return w


def group_active_columns(matrix: sp.Matrix, labels: int) -> sp.Matrix:
    active = [6 * label for label in range(labels)]
    inactive = [column for column in range(matrix.cols) if column not in active]
    return matrix[:, active + inactive]


def main() -> None:
    a, b, _, _, v, c, u, x = fixed_data()
    w = role_change()
    raw_checks = []
    actual_checks = []

    for q in range(5):
        rows_old = target_labels(q, ordinary_order=1, colours=1)
        columns_old = source_labels(q, modes=2, orders=3)
        rows_next = target_labels(q + 1, ordinary_order=1, colours=1)
        columns_next = source_labels(q + 1, modes=2, orders=3)
        phi_old = production_matrix(rows_old, columns_old)
        phi_next = production_matrix(rows_next, columns_next)
        eliminated = eliminate_left_collar(phi_next, phi_old)
        raw_checks.append((q, phi_next.shape, eliminated.shape))

        # Apply the same fixed role basis independently to every production
        # label. It turns a1 into [3 Phi | 0] after a column permutation.
        _, _, (actual_old, _, _) = production_conormal_complex(q, rows_old)
        _, _, (actual_next, _, _) = production_conormal_complex(q + 1, rows_next)
        role_old = sp.diag(*([w] * len(columns_old)))
        role_next = sp.diag(*([w] * len(columns_next)))
        grouped_old = group_active_columns(actual_old * role_old, len(columns_old))
        grouped_next = group_active_columns(actual_next * role_next, len(columns_next))
        assert grouped_old[:, : len(columns_old)] == 3 * phi_old
        assert grouped_next[:, : len(columns_next)] == 3 * phi_next
        assert grouped_old[:, len(columns_old) :] == sp.zeros(
            len(rows_old), 5 * len(columns_old)
        )
        assert grouped_next[:, len(columns_next) :] == sp.zeros(
            len(rows_next), 5 * len(columns_next)
        )

        # Phi recurrence adds two zero active columns. Together with the 30
        # inactive role columns of the six new labels this is exactly 32.
        assert 2 + 5 * (len(columns_next) - len(columns_old)) == 32
        actual_checks.append((q, actual_next.shape, 32))

    fixed_entries = list(v) + list(u) + list(x) + list(w)
    max_fixed_coefficient = max(abs(int(entry)) for entry in fixed_entries)
    assert max_fixed_coefficient == 3

    print(
        {
            "toeplitz_A_shape": a.shape,
            "toeplitz_B_shape": b.shape,
            "pivot_columns": (0, 1, 2, 4),
            "pivot_determinant": int(c.det()),
            "V_determinant": int(v.det()),
            "local_no_tail_identities": {"B_kernel_equals_A_X": True, "B_X_zero": True},
            "raw_recurrence": "Phi_(q+1) ~ I4 direct_sum Phi_q plus 2 zero columns",
            "stabilized_raw_recurrence": "P_(q+1) ~ I4 direct_sum P_q plus 32 zero columns",
            "actual_recurrence": "a1_(q+1) ~ 3I4 direct_sum a1_q plus 32 zero columns",
            "windows_checked": tuple(q for q, _, _ in raw_checks),
            "actual_windows_checked": tuple(q for q, _, _ in actual_checks),
            "maximum_fixed_elimination_coefficient": max_fixed_coefficient,
            "residual_extension_class": 0,
            "actual_collar_smith": (3, 3, 3, 3),
            "raw_collar_smith": (1, 1, 1, 1),
        }
    )
    print("T4_FIXED_LEFT_COLLAR_ELIMINATION=PASS")


if __name__ == "__main__":
    main()
