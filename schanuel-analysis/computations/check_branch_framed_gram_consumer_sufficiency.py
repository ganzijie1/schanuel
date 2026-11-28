#!/usr/bin/env python3
import math
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "BRANCH-FRAMED-GRAM-CONSUMER-SUFFICIENCY-AUDIT.md"


def main() -> None:
    J = sp.eye(2)
    q = sp.Matrix([1, 0])
    assert J.T * J == sp.eye(2)
    assert (q.T * q)[0] == 1

    for denominator in (10, 100, 1000, 10000):
        delta = 1.0 / denominator
        functional = sp.Matrix([[delta, math.sqrt(1.0 - delta * delta)]])
        norm_squared = float((functional * functional.T)[0])
        value = float((functional * J * q)[0])
        assert abs(norm_squared - 1.0) < 1e-12
        assert abs(value - delta) < 1e-15

    generic_row = sp.Matrix([[2, 3, 5]])
    assert generic_row.rank() == 1
    assert len(generic_row.nullspace()) == 2

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "POSITIVE/COERCIVE GRAM IMPLIES EVALUATION SEPARATION       FALSE",
        "FULL ROY LATTICE SCALAR FRAME                              IMPOSSIBLE",
        "CORRECT ACTUAL INPUT                                      C_N^cert (rank one)",
        "BranchFramedCommonRoySeparation",
        "NORMALIZED PERIOD/EVALUATION ANGLE LOWER BOUND             OPEN",
        "GATE I / SCHANUEL                                          OPEN",
    ):
        assert token in text, token

    print("BRANCH_FRAMED_GRAM_CONSUMER_SUFFICIENCY: PASS")
    print("GRAM_IMPLIES_EVALUATION_SEPARATION: FALSE")
    print("CORRECTED_ENDPOINT: C_N^cert")


if __name__ == "__main__":
    main()
