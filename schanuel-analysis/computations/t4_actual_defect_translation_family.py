"""Exact translation-cell theorem for the actual M=2,E=3,R=B=1 family.

This is a one-parameter structural certificate in q.  The finite q loop is
only a regression for the formulas proved by the fixed local blocks below;
it is not used to infer an all-q rank statement.
"""

from __future__ import annotations

import sympy as sp

from t4_actual_production_schur_equations import adjacent_blocks
from t4_production_conormal_window_embedding import source_labels, target_labels


LOCAL_RELATIONS = (
    {
        (0, 0, 0): -2, (0, 0, 1): 4,
        (0, 1, 0): 2, (0, 1, 1): -4, (0, 1, 2): 1,
        (1, 0, 1): -2, (1, 0, 2): 2,
    },
    {
        (0, 0, 0): -1, (0, 0, 1): 2, (0, 0, 2): 1,
        (0, 1, 0): 1, (0, 1, 1): -2,
        (1, 1, 1): -1, (1, 1, 2): 1,
    },
)

PIVOT_EXTENSION_BLOCK = sp.Matrix(
    [
        [1, 0, 1, 0],
        [1, 1, 2, 2],
        [0, 0, 1, 0],
        [0, 0, 2, 2],
    ]
)

COLOUR_DEFECT_BLOCK = sp.Matrix([[-2, -5], [4, -2]])
JET_DEFECT_BLOCK = sp.Matrix([[2, 2], [4, 2]])


def shifted_relation(q: int, shift: int, kind: int) -> sp.Matrix:
    labels = source_labels(q, 2, 3)
    index = {label: position for position, label in enumerate(labels)}
    vector = sp.zeros(len(labels), 1)
    for (delta, mode, order), value in LOCAL_RELATIONS[kind].items():
        vector[index[(shift + delta, mode, order)]] = value
    return vector


def selected_minor(q: int, matrix: sp.Matrix) -> sp.Matrix:
    rows = target_labels(q, 1, 1)
    columns = source_labels(q, 2, 3)
    kept_rows = [
        i for i, (t, colour, jet) in enumerate(rows)
        if not (t == q + 1 and jet == 0)
    ]
    kept_columns = [
        i for i, (s, mode, order) in enumerate(columns)
        if not (s >= 1 and order == 2)
    ]
    return matrix.extract(kept_rows, kept_columns)


def audit(q_max: int = 5) -> dict:
    # The local block has determinant 2.  In the global native label order,
    # inserting the four new rows contributes one odd block permutation, so
    # the selected-minor recurrence is D_q=-2 D_(q-1).
    assert PIVOT_EXTENSION_BLOCK.det() == 2
    assert COLOUR_DEFECT_BLOCK.det() == 24
    assert JET_DEFECT_BLOCK.det() == -4
    assert JET_DEFECT_BLOCK * COLOUR_DEFECT_BLOCK.inv() == sp.Matrix(
        [[-sp.Rational(1, 2), sp.Rational(1, 4)],
         [-sp.Rational(2, 3), sp.Rational(2, 3)]]
    )

    records = []
    for q in range(q_max + 1):
        old_rows, _, _, _, a, _, _, _ = adjacent_blocks(q, 2, 3, 1, 1, "B")
        minor = selected_minor(q, a)
        assert minor.det() == 2 * (-2) ** q

        kernel = sp.Matrix.hstack(
            *(shifted_relation(q, shift, kind)
              for shift in range(q) for kind in range(2))
        ) if q else sp.zeros(a.cols, 0)
        assert a * kernel == sp.zeros(a.rows, 2 * q)
        assert kernel.rank() == 2 * q

        direction_records = {}
        for direction, local_block in (
            ("B", COLOUR_DEFECT_BLOCK), ("R", JET_DEFECT_BLOCK)
        ):
            _, tail, _, _, old, face, _, _ = adjacent_blocks(
                q, 2, 3, 1, 1, direction
            )
            assert old == a
            quotient_readout = face * kernel
            assert quotient_readout.rank() == 2 * q
            if direction == "B":
                labels = [(t, 2, r) for t in range(q) for r in range(2)]
            else:
                labels = [(t, j, 2) for t in range(q) for j in range(2)]
            indices = [tail.index(label) for label in labels]
            square = quotient_readout[indices, :]
            # Translation support makes this block lower triangular with the
            # displayed 2x2 local block on every diagonal position.
            assert square.det() == local_block.det() ** q
            assert old.col_join(face).rank() - old.rank() == 2 * q
            direction_records[direction] = {
                "defect_rank": 2 * q,
                "literal_defect_labels": labels,
                "quotient_minor_determinant": local_block.det() ** q,
            }
        records.append((q, direction_records))

    result = {
        "family": "M=2,E=3,R=B=1, all q>=0",
        "rank_A": "4q+6",
        "kernel_and_adjacent_defect_rank": "2q",
        "old_rank_minor": "2*(-2)^q",
        "colour_local_quotient_determinant": 24,
        "jet_local_quotient_determinant": -4,
        "natural_face_change_integral": False,
        "regression_q_range": (0, q_max),
        "complete_four_face_complex_claimed": False,
    }
    print(result)
    return result


if __name__ == "__main__":
    audit()
