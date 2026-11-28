#!/usr/bin/env python3
"""Folded production face and Smith obstruction for the linear-prime track."""

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from t4_actual_production_schur_equations import (
    adjacent_blocks,
    row_hnf_lift,
    smith_factors,
)


def rank_mod2(matrix):
    a = [[int(matrix[i, j]) & 1 for j in range(matrix.cols)] for i in range(matrix.rows)]
    row = 0
    for col in range(matrix.cols):
        pivot = next((i for i in range(row, matrix.rows) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        for i in range(matrix.rows):
            if i != row and a[i][col]:
                a[i] = [x ^ y for x, y in zip(a[i], a[row])]
        row += 1
        if row == matrix.rows:
            break
    return row


def unit_smith_count(matrix):
    normal = smith_normal_form(matrix, domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    ]


def evaluation_row(labels, u0=3, j0=0, r0=0):
    return sp.Matrix([[
        sp.Integer(u0) ** t if (j, r) == (j0, r0) else 0
        for t, j, r in labels
    ]])


def check_actual_face_obstruction():
    records = {}
    for direction, tail_count in (("B", 8), ("R", 14)):
        old_rows, tail_rows, old_cols, _, a, b, _, _ = adjacent_blocks(
            2, 2, 3, 1, 1, direction
        )
        full = a.col_join(b)
        assert a.shape == (16, 18) and a.rank() == 14
        assert len(tail_rows) == tail_count and full.rank() == 18
        assert row_hnf_lift(a, b) is None
        assert smith_factors(a) == (1,) * 13 + (2,)
        assert smith_factors(full) == (1,) * 15 + (2, 2, 2)
        assert rank_mod2(a) == 13
        assert rank_mod2(full) == 15
        assert sum(x % 2 == 0 for x in smith_factors(a)) == 1
        assert sum(x % 2 == 0 for x in smith_factors(full)) == 3

        # The selected constant row is primitive.
        constant = old_rows.index((0, 0, 0))
        assert sp.gcd_list([int(x) for x in a[constant, :]]) == 1
        lam_old = evaluation_row(old_rows)
        lam_tail = evaluation_row(tail_rows)
        assert lam_old[0, constant] == 1
        assert lam_tail * b == sp.zeros(1, b.cols)

        # Direct unit stabilization cannot alter the nonunit invariant factors.
        stabilized = sp.diag(full, sp.eye(5))
        stable_factors = unit_smith_count(stabilized)
        assert sorted(x for x in stable_factors if x != 1) == [2, 2, 2]
        records[direction] = (a, b)
    return records


def check_synchronized_companions():
    for direction in ("B", "R"):
        _, _, _, _, a, b, c, d = adjacent_blocks(
            2, 2, 3, 1, 1, direction, synchronized_source=True
        )
        z_lift = row_hnf_lift(a.T, c.T)
        assert z_lift is not None and z_lift[1] == 1
        z = z_lift[0].T
        assert a * z == c
        assert row_hnf_lift(a, b) is None
        # Any target shear [B,D]=Y[A,C] would restrict to B=YA on old columns.
        assert b.rank() > 0 and d.cols == c.cols


def check_saturated_denominators():
    for direction, expected in (("B", 6), ("R", 24)):
        _, _, _, _, a, b, _, _ = adjacent_blocks(1, 3, 3, 1, 3, direction)
        lift = row_hnf_lift(a, b)
        assert lift is not None
        y, denominator, _ = lift
        assert denominator == expected
        assert y * a == b
        assert denominator % 2 == 0
        assert 3 % denominator != 0


def check_unit_relation_and_spencer_blocks():
    # Q multiplication in an X,Q total-degree window.
    degree = 5
    c0 = [(i, j) for j in range(degree + 1) for i in range(degree - j + 1)]
    c1 = [(i, j) for j in range(degree) for i in range(degree - j)]
    i0 = {x: i for i, x in enumerate(c0)}
    drel = sp.zeros(len(c0), len(c1))
    for col, (i, j) in enumerate(c1):
        drel[i0[i, j + 1], col] = 1
    assert unit_smith_count(drel) == [1] * len(c1)

    # Direct sum of actual typed R-S-C coherence vectors.
    cells = 12
    dsp = sp.zeros(3 * cells, cells)
    for j in range(cells):
        dsp[3 * j, j] = 1
        dsp[3 * j + 1, j] = -1
        dsp[3 * j + 2, j] = -1
    assert unit_smith_count(dsp) == [1] * cells


def main():
    check_actual_face_obstruction()
    check_synchronized_companions()
    check_saturated_denominators()
    check_unit_relation_and_spencer_blocks()
    print("roy linear-prime folded-face Smith audit: all exact checks passed")


if __name__ == "__main__":
    main()
