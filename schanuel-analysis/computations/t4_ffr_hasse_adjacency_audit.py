"""Low-memory audit of the missing FFR--Hasse adjacent-window claim.

This checker uses only the displayed production formula.  It distinguishes
fixed-target q-growth from joint growth of the target cutoffs B and R.
It also checks the norm-one contraction once literal based equality is
actually supplied; it does not infer that equality from ranks or support.
"""

from __future__ import annotations

from math import comb

import sympy as sp


def falling(value: int, order: int) -> int:
    result = 1
    for offset in range(order):
        result *= value - offset
    return result


def phi_entry(row: tuple[int, int, int], column: tuple[int, int, int]) -> int:
    t, colour, ordinary = row
    degree, mode, euler = column
    shift = t - degree
    if shift < 0 or shift > ordinary:
        return 0
    remainder = ordinary - shift
    if remainder > euler:
        return 0
    return (
        2 ** (mode * colour)
        * comb(ordinary, shift)
        * mode**shift
        * falling(euler, remainder)
        * colour ** (euler - remainder)
    )


def columns(q: int, modes: int, levels: int):
    return [
        (degree, mode, euler)
        for degree in range(q + 1)
        for mode in range(modes)
        for euler in range(levels)
    ]


def rows(q: int, ordinary_cutoff: int, colour_cutoff: int):
    return [
        (t, colour, ordinary)
        for t in range(q + ordinary_cutoff + 1)
        for colour in range(colour_cutoff + 1)
        for ordinary in range(ordinary_cutoff + 1)
    ]


def check_q_zero_extension(q: int, modes: int, levels: int, ordinary: int, colour: int):
    old_rows = set(rows(q, ordinary, colour))
    new_rows = set(rows(q + 1, ordinary, colour))
    added_rows = new_rows - old_rows
    for column in columns(q, modes, levels):
        assert all(phi_entry(row, column) == 0 for row in added_rows)


def check_cone_contraction() -> None:
    # Cone(id_C) for C_1 --d--> C_0, in the convention used by the audit.
    d = sp.Matrix([[2, -1]])
    c1, c0 = d.cols, d.rows
    cone_d2 = sp.Matrix.vstack(-d, sp.eye(c1))
    cone_d1 = sp.Matrix.hstack(sp.eye(c0), d)
    h0 = sp.Matrix.vstack(sp.eye(c0), sp.zeros(c1, c0))
    h1 = sp.Matrix.hstack(sp.zeros(c1, c0), sp.eye(c1))
    assert cone_d1 * cone_d2 == sp.zeros(c0, c1)
    assert cone_d1 * h0 == sp.eye(c0)
    assert h0 * cone_d1 + cone_d2 * h1 == sp.eye(c0 + c1)
    assert h1 * cone_d2 == sp.eye(c1)
    assert max(abs(x) for x in list(h0) + list(h1)) == 1


def main() -> None:
    # Fixed B,R: the new q-target rows are zero on every old source column.
    for q in range(6):
        for modes in range(1, 4):
            for levels in range(1, 5):
                for ordinary in range(3):
                    for colour in range(3):
                        check_q_zero_extension(q, modes, levels, ordinary, colour)

    # Minimal B-growth witness: q=0, M=E=1, R=0, B:0->1.
    b_column = (0, 0, 0)
    b_new_row = (0, 1, 0)
    assert phi_entry(b_new_row, b_column) == 1

    # Minimal R-growth witness with M=1: q=0, E=2, B=0, R:0->1.
    r_column = (0, 0, 1)
    r_new_row = (0, 0, 1)
    assert phi_entry(r_new_row, r_column) == 1

    check_cone_contraction()

    print(
        {
            "fixed_B_R_q_zero_extension_verified": True,
            "B_growth_minimal_witness": {
                "old_parameters": [0, 1, 1, 0, 0],
                "new_B": 1,
                "column_s_m_k": b_column,
                "new_row_t_j_r": b_new_row,
                "entry": 1,
            },
            "R_growth_minimal_witness": {
                "old_parameters": [0, 1, 2, 0, 0],
                "new_R": 1,
                "column_s_m_k": r_column,
                "new_row_t_j_r": r_new_row,
                "entry": 1,
            },
            "literal_zero_extension_under_joint_growth": False,
            "complete_actual_four_face_matrices_available": False,
            "actual_common_based_subcomplex_verified": False,
            "cone_id_conditional_contraction_norm": 1,
            "cyclic_evaluation_metric_consumers_verified": False,
            "FFR_HASSE_ADJACENCY_AUDIT": "PASS",
        }
    )


if __name__ == "__main__":
    main()
