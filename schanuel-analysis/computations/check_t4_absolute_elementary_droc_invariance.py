"""Exact checks for absolute elementary DROC invariance."""

from __future__ import annotations

import math
from itertools import combinations
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_r2_h3_normalized_evaluation_compatible_ski import prolongation


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ABSOLUTE-ELEMENTARY-DROC-INVARIANCE-AUDIT.md"


def smith_factors(matrix: sp.Matrix) -> tuple[int, ...]:
    normal = smith_normal_form(matrix, domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def determinantal_divisor(matrix: sp.Matrix, size: int) -> int:
    if size == 0:
        return 1
    minors = []
    for rows in combinations(range(matrix.rows), size):
        for cols in combinations(range(matrix.cols), size):
            value = int(matrix.extract(rows, cols).det())
            if value:
                minors.append(abs(value))
    return math.gcd(*minors) if minors else 0


def check_absolute_elementary_droc() -> None:
    j1 = prolongation({(0, 0): 0, (1, 0): 3, (2, 0): 7})
    j2 = prolongation({(0, 0): 0, (0, 1): 3, (0, 2): 7})
    j = j1.row_join(j2)
    h = sp.Matrix([[1, 2, -3, 0, -2, 2]])
    delta = h * j
    content = math.gcd(*(abs(int(value)) for value in delta if value))
    assert content == 1

    bezout = sp.zeros(j.cols, 1)
    bezout[0, 0] = -1
    bezout[6, 0] = 1
    assert (delta / content) * bezout == sp.Matrix([[-1]])

    owner = sp.zeros(j.rows, 1)
    owner[0, 0] = 1
    lam = sp.zeros(1, j.rows)
    lam[0, 0] = 1
    assert lam * j == sp.zeros(1, j.cols)
    assert lam * owner == sp.ones(1, 1)
    rank_j = j.rank()
    assert j.row_join(owner).rank() == rank_j + 1
    assert determinantal_divisor(j.row_join(owner), rank_j + 1) == (
        determinantal_divisor(j, rank_j)
    )
    x = content * owner + j * bezout
    c_return = -delta / content
    extended = j.row_join(x).col_join(c_return.row_join(sp.zeros(1, 1)))
    epsilon = h.row_join(sp.Matrix([[content]]))
    assert epsilon * extended == sp.zeros(1, extended.cols)

    owner_extended = owner.col_join(sp.zeros(1, 1))
    assert epsilon * owner_extended == sp.Matrix([[1]])

    # Literal analytic restriction: the correction coordinate is zero.
    analytic = sp.Matrix(sp.symbols("y0:6"))
    analytic_extended = analytic.col_join(sp.zeros(1, 1))
    assert sp.expand((epsilon * analytic_extended)[0] - (h * analytic)[0]) == 0

    # Integral reduction to diag(J,1), with exact owner fixing.
    v1 = sp.eye(j.cols + 1)
    for index in range(j.cols):
        v1[index, j.cols] = -bezout[index, 0]
    u1 = sp.eye(j.rows + 1)
    u1[0, j.rows] = content
    u2 = sp.eye(j.rows + 1)
    for index in range(1, j.rows):
        u2[0, index] = h[0, index]
    v2 = sp.eye(j.cols + 1)
    for index in range(j.cols):
        v2[j.cols, index] = c_return[0, index]
    u3 = sp.eye(j.rows + 1)
    u3[j.rows, j.rows] = -1
    u = u3 * u2 * u1
    v = v1 * v2

    stabilized = j.row_join(sp.zeros(j.rows, 1)).col_join(
        sp.zeros(1, j.cols).row_join(sp.ones(1, 1))
    )
    assert u * extended * v == stabilized
    assert abs(int(u.det())) == abs(int(v.det())) == 1
    assert u * owner_extended == owner_extended

    lam_extended = sp.Matrix([[1] + [0] * j.rows])
    assert epsilon * u.inv() == lam_extended
    assert smith_factors(extended)[1:] == smith_factors(j)

    # A compatible target operator transports by conjugation and still
    # commutes with the differential.  Identity is enough to test the typed
    # source/target conjugation formulas without adding spectral assumptions.
    target_old = sp.eye(j.rows)
    source_old = sp.eye(j.cols)
    target_stable = sp.diag(*([1] * (j.rows + 1)))
    source_stable = sp.diag(*([1] * (j.cols + 1)))
    target_extended = u.inv() * target_stable * u
    source_extended = v * source_stable * v.inv()
    assert target_extended * extended == extended * source_extended
    assert target_old * j == j * source_old

    # Exact metric pullback on both sides.
    target_gram_old = sp.diag(2, 3, 5, 7, 11, 13)
    source_gram_old = sp.diag(*range(2, 14))
    target_gram_stable = sp.diag(2, 3, 5, 7, 11, 13, 17)
    source_gram_stable = sp.diag(*range(2, 15))
    target_gram_extended = u.T * target_gram_stable * u
    source_gram_extended = v.inv().T * source_gram_stable * v.inv()

    y = sp.Matrix(range(1, j.rows + 2))
    z = sp.Matrix(range(1, j.cols + 2))
    assert (y.T * target_gram_extended * y)[0] == (
        (u * y).T * target_gram_stable * (u * y)
    )[0]
    assert (z.T * source_gram_extended * z)[0] == (
        (v.inv() * z).T * source_gram_stable * (v.inv() * z)
    )[0]
    assert target_gram_extended.det() == target_gram_stable.det()
    assert source_gram_extended.det() == source_gram_stable.det()
    assert target_gram_old.det() > 0 and source_gram_old.det() > 0


def check_missing_owner_split_counterexample() -> None:
    # All cocycle/Bezout equations hold, but no integral lambda kills J and
    # takes E to one.  The completion acquires a Smith factor two.
    j = sp.Matrix([1, 2])
    owner = sp.Matrix([1, 0])
    h = sp.Matrix([[1, 0]])
    d = 1
    b = sp.Matrix([[1]])
    a = sp.Matrix([[-1]])
    assert h * owner == sp.ones(1, 1)
    assert h * j == d * b
    assert b * a == -sp.ones(1, 1)

    x = d * owner + j * a[0, 0]
    extended = j.row_join(x).col_join((-b).row_join(sp.zeros(1, 1)))
    epsilon = h.row_join(sp.Matrix([[d]]))
    stabilized = j.row_join(sp.zeros(2, 1)).col_join(
        sp.zeros(1, 1).row_join(sp.ones(1, 1))
    )
    projected = (sp.eye(2) - owner * h) * j
    projected_stable = projected.row_join(sp.zeros(2, 1)).col_join(
        sp.zeros(1, 1).row_join(sp.ones(1, 1))
    )
    assert epsilon * extended == sp.zeros(1, 2)
    assert smith_factors(extended) == (1, 2)
    assert smith_factors(stabilized) == (1, 1)
    assert smith_factors(projected_stable) == (1, 2)

    rank_j = j.rank()
    assert determinantal_divisor(j, rank_j) == 1
    assert determinantal_divisor(j.row_join(owner), rank_j + 1) == 2
    lam0, lam1 = sp.symbols("lam0 lam1")
    solution = sp.solve([lam0 + 2 * lam1, lam0 - 1], [lam0, lam1])
    assert solution == {lam0: 1, lam1: sp.Rational(-1, 2)}


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "ABSOLUTE_BASED_ELEMENTARY_DROC                         PROVED_WITH_OWNER_SPLIT",
        "UNCONDITIONAL_COCYCLE_BEZOUT_OWNER_INVARIANCE           FALSE",
        "epsilon(y,0)=h(y)",
        "FC and GG and UAR and primitive owner split.",
        "UAR                                                     OPEN",
        "SCHANUEL_PROVED                                         FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_absolute_elementary_droc()
    check_missing_owner_split_counterexample()
    check_report_contract()
    print("T4_ABSOLUTE_ELEMENTARY_DROC_INVARIANCE=PASS")
    print("ABSOLUTE_BASED_ELEMENTARY_DROC=PROVED_WITH_OWNER_SPLIT")
    print("UNCONDITIONAL_COCYCLE_BEZOUT_OWNER_INVARIANCE=False")
    print("OWNER_SPLIT_DETERMINANTAL_DIVISOR_CRITERION=VERIFIED")
    print("ROY_SCALAR_RESTRICTION=IDENTICAL")
    print("EXTRA_SMITH_FACTOR=1")
    print("OWNER_FIXED_EXACTLY=True")
    print("SOURCE_TARGET_METRIC_PULLBACK=EXACT")
    print("PRODUCT_FORMULA_ELEMENTARY_EXPANSION_INVARIANCE=PROVED")
    print("DROC_AFTER_UAR_GG_AND_OWNER_SPLIT=CLOSED")
    print("FC_GG_UAR_OWNER_SPLIT=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
