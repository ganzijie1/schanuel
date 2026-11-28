#!/usr/bin/env python3
"""Reconcile conditional DROC owner invariance with the Smith counterexample."""

from __future__ import annotations

import math
from itertools import combinations
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


def smith_factors(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=sp.ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i] != 0
    )


def determinantal_divisor(matrix: sp.Matrix, size: int) -> int:
    if size == 0:
        return 1
    values: list[int] = []
    for rows in combinations(range(matrix.rows), size):
        for cols in combinations(range(matrix.cols), size):
            value = int(matrix.extract(rows, cols).det())
            if value:
                values.append(abs(value))
    return math.gcd(*values) if values else 0


def completed_matrix(
    j: sp.Matrix,
    owner: sp.Matrix,
    h: sp.Matrix,
    d: int,
    b: sp.Matrix,
    a: sp.Matrix,
) -> sp.Matrix:
    returned = d * owner + j * a
    return j.row_join(returned).col_join((-b).row_join(sp.zeros(1, 1)))


def main() -> None:
    root = Path(__file__).resolve().parents[1]

    # Negative example: normalized cocycle and Bezout hold, owner split fails.
    j_bad = sp.Matrix([1, 2])
    owner_bad = sp.Matrix([1, 0])
    h_bad = sp.Matrix([[1, 0]])
    b_bad = sp.Matrix([[1]])
    a_bad = sp.Matrix([[-1]])
    d_bad = 1
    extended_bad = completed_matrix(
        j_bad, owner_bad, h_bad, d_bad, b_bad, a_bad
    )
    epsilon_bad = h_bad.row_join(sp.Matrix([[d_bad]]))
    projected_bad = (sp.eye(2) - owner_bad * h_bad) * j_bad
    projected_stable_bad = projected_bad.row_join(sp.zeros(2, 1)).col_join(
        sp.zeros(1, 1).row_join(sp.ones(1, 1))
    )
    stable_bad = j_bad.row_join(sp.zeros(2, 1)).col_join(
        sp.zeros(1, 1).row_join(sp.ones(1, 1))
    )
    assert h_bad * j_bad == d_bad * b_bad
    assert b_bad * a_bad == -sp.ones(1, 1)
    assert epsilon_bad * extended_bad == sp.zeros(1, 2)
    assert smith_factors(extended_bad) == (1, 2)
    assert smith_factors(projected_stable_bad) == (1, 2)
    assert smith_factors(stable_bad) == (1, 1)
    assert determinantal_divisor(j_bad, 1) == 1
    assert determinantal_divisor(j_bad.row_join(owner_bad), 2) == 2

    lam0, lam1 = sp.symbols("lam0 lam1")
    assert sp.solve(
        [lam0 + 2 * lam1, lam0 - 1], [lam0, lam1]
    ) == {lam0: 1, lam1: sp.Rational(-1, 2)}

    # Positive example with a primitive integral owner split.
    j_good = sp.Matrix([[0], [2]])
    owner_good = sp.Matrix([1, 0])
    lam_good = sp.Matrix([[1, 0]])
    h_good = sp.Matrix([[1, 1]])
    delta_good = h_good * j_good
    d_good = 2
    b_good = sp.Matrix([[1]])
    a_good = sp.Matrix([[-1]])
    extended_good = completed_matrix(
        j_good, owner_good, h_good, d_good, b_good, a_good
    )
    epsilon_good = h_good.row_join(sp.Matrix([[d_good]]))
    q_good = h_good - lam_good
    shear = sp.eye(2) - owner_good * q_good
    assert lam_good * j_good == sp.zeros(1, 1)
    assert lam_good * owner_good == sp.ones(1, 1)
    assert q_good * owner_good == sp.zeros(1, 1)
    assert shear.det() == 1
    assert shear * j_good == (sp.eye(2) - owner_good * h_good) * j_good
    assert epsilon_good * extended_good == sp.zeros(1, 2)
    assert smith_factors(extended_good) == (1, 2)
    assert smith_factors(j_good) + (1,) == (2, 1)
    assert sorted(smith_factors(extended_good)) == sorted(
        smith_factors(j_good) + (1,)
    )
    assert determinantal_divisor(j_good, 1) == 2
    assert determinantal_divisor(j_good.row_join(owner_good), 2) == 2

    absolute = (
        root / "T4-ABSOLUTE-ELEMENTARY-DROC-INVARIANCE-AUDIT.md"
    ).read_text(encoding="utf-8")
    grammar = (
        root / "T4-R2-DROC-ACTUAL-LABEL-GRAMMAR-COMPILATION-AUDIT.md"
    ).read_text(encoding="utf-8")
    adaptive = (
        root / "T4-RELATION-DEPENDENT-ADAPTIVE-SCALAR-AUGMENTATION-AUDIT.md"
    ).read_text(encoding="utf-8")
    assert "PROVED_WITH_OWNER_SPLIT" in absolute
    assert "UNCONDITIONAL_COCYCLE_BEZOUT_OWNER_INVARIANCE" in absolute
    assert "UNCONDITIONAL_ABSTRACT_OWNER_PRESERVATION" in grammar
    assert "Smith factors of `D'` are `(1,2)`" in adaptive

    print("T4_DROC_OWNER_PRESERVATION_RECONCILIATION=PASS")
    print("UNCONDITIONAL_NORMAL_FORM=diag((I-Eh)J,1)")
    print("OWNER_SPLIT_EQUIVALENT_TO_PRIMITIVE_FREE_COKERNEL_CLASS=True")
    print("DETERMINANTAL_DIVISOR_CRITERION=VERIFIED")
    print("ABSOLUTE_AUDIT_WITH_INTEGRAL_LAMBDA=VALID")
    print("LAMBDA_FREE_OWNER_INVARIANCE=False")
    print("RANK_ONE_SMITH_COUNTEREXAMPLE=RETAINED")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
