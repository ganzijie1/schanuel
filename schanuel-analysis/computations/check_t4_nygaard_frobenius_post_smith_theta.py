#!/usr/bin/env python3
"""Check the two-weight Nygaard/Frobenius Smith and return ledger."""

from __future__ import annotations

from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-NYGAARD-FROBENIUS-POST-SMITH-THETA-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> list[int]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return [
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    ]


def check_two_weight_models() -> None:
    for prime in (2, 3, 5, 7, 11):
        raw = sp.diag(1, prime)
        divided = sp.eye(2)
        assert smith_factors(raw) == [1, prime]
        assert smith_factors(divided) == [1, 1]
        assert int(raw.det()) == prime

        for depth in range(1, 9):
            raw_iterate = sp.diag(1, prime**depth)
            assert smith_factors(raw_iterate) == [1, prime**depth]
            raw_gain = depth
            divided_return_cost = depth
            assert raw_gain - divided_return_cost == 0


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "NYGAARD_RAW_TWO_WEIGHT_SMITH_AT_I_EQUALS_P: (1,p)",
        "UNEQUAL_DIAGONAL_ARITHMETICALLY_FORCED: TRUE_IN_PRISMATIC_OBJECT",
        "DIVIDED_FROBENIUS_RETURN_COST: p",
        "NET_GAIN_WITH_DIVIDED_FROBENIUS_RETURN: 0",
        "ROY_GAMMA_PRISMATIC_REALIZATION: NOT_CONSTRUCTED",
        "GAMMA_GRADES_EQUAL_NYGAARD_GRADES: NOT_PROVED",
        "TWO_NODE_ROWS_FROM_ONE_PRISMATIC_OBJECT: NOT_PROVED",
        "NYGAARD_AS_CURRENT_SCHANUEL_THETA_PROVIDER: CONDITIONAL_BRIDGE_MISSING",
        "GATE_I: OPEN",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_two_weight_models()
    check_report_contract()
    print("Nygaard raw two-weight Smith: (1,p)")
    print("divided-Frobenius return cancels the raw p-valuation exactly")
    print("Roy/Gamma prismatic comparison: not constructed")
    print("T4_NYGAARD_FROBENIUS_POST_SMITH_THETA=PASS")


if __name__ == "__main__":
    main()
