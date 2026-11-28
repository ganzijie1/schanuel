"""Exact checks for the Roy-smallness/primitive-content separation gate."""

from __future__ import annotations

from fractions import Fraction
from functools import reduce
from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "ROY-MULTINODE-SMALLNESS-PRIMITIVE-CONTENT-GATE.md"


def determinantal_divisor(matrix: sp.Matrix, rank: int) -> int:
    values = []
    for rows in combinations(range(matrix.rows), rank):
        for cols in combinations(range(matrix.cols), rank):
            value = abs(int(matrix.extract(rows, cols).det()))
            if value:
                values.append(value)
    assert values
    return reduce(gcd, values)


def kernel_return_gcd(boundary: sp.Matrix, row: sp.Matrix) -> int:
    basis = boundary.nullspace()
    assert basis
    denominators = [value.q for vector in basis for value in vector]
    common = sp.ilcm(*denominators) if denominators else 1
    integral = [vector * common for vector in basis]
    values = [abs(int((row * vector)[0])) for vector in integral]
    # The bounded examples below have a saturated displayed kernel basis.
    return reduce(gcd, (value for value in values if value))


def check_adjacent_identity() -> None:
    examples = (
        (sp.Matrix([[0, 1]]), sp.Matrix([[7, 0]])),
        (sp.Matrix([[1, 2, 0], [0, 0, 1]]), sp.Matrix([[3, 5, 5]])),
        (sp.Matrix([[1, 0, 1], [0, 1, 1]]), sp.Matrix([[4, 7, 2]])),
    )
    for boundary, row in examples:
        augmented = row.col_join(boundary)
        rank = boundary.rank()
        left = determinantal_divisor(augmented, rank + 1)
        transverse = determinantal_divisor(boundary, rank)
        returned = kernel_return_gcd(boundary, row)
        assert left == transverse * returned


def check_strict_separation() -> None:
    for value in (1, 2, 3, 17, 101):
        boundary = sp.Matrix([[0, 1]])
        row = sp.Matrix([[value, 0]])
        augmented = row.col_join(boundary)
        selected = sp.Matrix([1, 0])
        observations = sp.Matrix([[0, 1]] * 9)
        assert observations * selected == sp.zeros(9, 1)
        assert determinantal_divisor(boundary, 1) == 1
        assert determinantal_divisor(augmented, 2) == value


def check_exponents() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    s0 = Fraction(32, 25)
    s1 = Fraction(33, 50)
    u = Fraction(27, 20)
    contact = t0 + t1 - s0
    assert contact == Fraction(13, 25)
    assert 1 + contact == Fraction(38, 25)
    assert 1 + contact - u == Fraction(17, 100)
    assert u - (t1 + s1) == Fraction(9, 100)
    assert (t0 + t1) - u == Fraction(9, 20)
    assert u - t0 == Fraction(3, 20)
    assert 2 * u - (t0 + t1) == Fraction(9, 10)
    assert u - t1 == Fraction(3, 4)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "ADJACENT CONTENT / RETURN-IDEAL IDENTITY:             PROVED",
        "MULTINODE SMALLNESS ALONE CONTROLS CONTENT:            FALSE",
        "ACTIVE RECTANGULAR REPEATED-HEIGHT EXPONENT:           38/25",
        "CONDITIONAL ROY-SELECTED SUBCRITICAL BOUND:            PROVED",
        "ACTUAL SELECTED-P_N SAME-OBJECT DIVISIBILITY (0.3):    OPEN",
    ):
        assert marker in text, marker


def main() -> None:
    check_adjacent_identity()
    check_strict_separation()
    check_exponents()
    check_report_contract()
    print("ROY_MULTINODE_SMALLNESS_PRIMITIVE_CONTENT_GATE_CHECK=PASS")


if __name__ == "__main__":
    main()
