#!/usr/bin/env python3
from pathlib import Path

import sympy as sp

from check_commonroy_hypsalt_lite_finite_subrecord import build_record
from check_commonroy_q2_quotient_stabilization import smith_factors


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-Q2-DESCENDED-LOWERING-MULTILEVEL-NOGO.md"


def main() -> None:
    record = build_record()
    S = record.descended_lowering
    T = record.source_lowering
    expected = sp.zeros(10)
    expected[3, 7] = -2
    expected[9, 7] = -2
    expected[4, 8] = -4

    assert S == expected
    assert S.rank() == 2
    assert len(S.nullspace()) == 8
    assert S**2 == sp.zeros(10)
    assert smith_factors(S) == (2, 4)
    assert all(int(entry) % 2 == 0 for entry in S)
    assert 2 * 4 == 8 and sp.factorint(8)[2] == 3

    for column in S.columnspace():
        assert S * column == sp.zeros(10, 1)

    a, b = sp.symbols("a b")
    polynomial_operator = a * sp.eye(10) + b * S
    assert sp.factor(polynomial_operator.det()) == a**10

    assert T.rank() == 4
    assert smith_factors(T) == (1, 2, 2, 4)
    assert (T**2).rank() == 1
    assert smith_factors(T**2) == (4,)
    assert T**3 == sp.zeros(12)

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "Smith nonzero factors                              (2,4)",
        "one-step v_2 content on saturated image             3",
        "S^2                                                  0",
        "rank(T), rank(T^2), T^3                         4,1,0",
        "CURRENT S SUPPLIES MULTILEVEL L4                     FALSE",
        "CURRENT FINITE RECORD SUPPLIES UNBOUNDED L4           FALSE",
        "GATE I / SCHANUEL                                    OPEN",
    ):
        assert token in text, token

    print("COMMONROY_Q2_DESCENDED_LOWERING_MULTILEVEL_NOGO: PASS")
    print("ONE_STEP_V2_CONTENT: 3")
    print("NONZERO_ITERATED_CHAIN_LENGTH: 1")
    print("SOURCE_NONZERO_ITERATED_CHAIN_LENGTH: 2")
    print("L4_FROM_CURRENT_S: FALSE")


if __name__ == "__main__":
    main()
