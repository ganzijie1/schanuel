"""Exact checks for the adjacent metric bound of a monic mapping cone."""

from __future__ import annotations

from fractions import Fraction
from math import gcd, sqrt
from functools import reduce
from itertools import combinations
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "MONIC-CONE-ADJACENT-METRIC-SCHUR-BOUND.md"


def determinantal_divisor(matrix: sp.Matrix) -> int:
    rank = matrix.rows
    values = []
    for columns in combinations(range(matrix.cols), rank):
        values.append(abs(int(matrix[:, columns].det())))
    nonzero = [value for value in values if value]
    return reduce(gcd, nonzero)


def check_example() -> None:
    # Low rows include the distinguished constant row first.
    x_low = sp.Matrix([[2, -1, 3], [1, 4, -2], [0, 3, 5]])
    x_high = sp.Matrix([[1, 2, -1], [3, -2, 2]])
    r_low = sp.Matrix([[1, -1], [2, 0], [-1, 3]])
    identity_high = sp.eye(2)
    identity_columns = sp.eye(3)
    raw = x_low.col_join(x_high).row_join(r_low.col_join(identity_high))

    transform = sp.eye(5)
    transform[:3, 3:] = -r_low
    cone = transform * raw
    quotient = x_low - r_low * x_high
    expected = quotient.col_join(x_high).row_join(sp.zeros(3, 2).col_join(identity_high))
    assert cone == expected
    assert transform.det() == 1

    cone_plus = cone[1:, :]
    quotient_plus = quotient[1:, :]
    assert determinantal_divisor(cone) == determinantal_divisor(quotient)
    assert determinantal_divisor(cone_plus) == determinantal_divisor(quotient_plus)

    high_gram = identity_high + x_high * x_high.T
    metric = (identity_columns + x_high.T * x_high).inv()
    assert sp.simplify(
        (cone * cone.T).det()
        - high_gram.det() * (quotient * metric * quotient.T).det()
    ) == 0
    assert sp.simplify(
        (cone_plus * cone_plus.T).det()
        - high_gram.det() * (quotient_plus * metric * quotient_plus.T).det()
    ) == 0

    delta = Fraction(determinantal_divisor(cone), determinantal_divisor(cone_plus))
    cone_covol_sq = Fraction(
        int((cone_plus * cone_plus.T).det()),
        int((cone * cone.T).det()),
    ) * delta**2
    quotient_covol_sq = Fraction(
        int((quotient_plus * quotient_plus.T).det()),
        int((quotient * quotient.T).det()),
    ) * delta**2
    ratio = sqrt(float(cone_covol_sq / quotient_covol_sq))
    # SymPy's matrix 2-norm is the largest singular value. The theorem uses
    # sqrt(1+sigma_max^2).
    singular_bound = sqrt(1.0 + max(float(v) for v in x_high.singular_values()) ** 2)
    assert ratio >= 1.0 - 1e-12
    assert ratio <= singular_bound + 1e-12


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "GRAPH_CONE_AND_QUOTIENT_SMITH_INDEX:                EQUAL",
        "ADJACENT_HIGH_BLOCK_DETERMINANT:                    CANCELS_EXACTLY",
        "GRAPH_CONE_METRIC_PENALTY_ADDITIVE_ENTRY_HEIGHT:    PROVED",
        "ARBITRARY_RAW_RELATION_BASIS_SAME_METRIC:           FALSE",
        "INTRINSIC_CURVE_QUOTIENT_PRIMITIVE_BOUND:           OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    ):
        assert marker in text, marker


def main() -> None:
    check_example()
    check_report_contract()
    print("MONIC_CONE_ADJACENT_METRIC_SCHUR_CHECK=PASS")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
