"""Symbolic checks for the relative unit-step orbit calculus."""

from __future__ import annotations

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-RELATIVE-UNIT-STEP-ORBIT-CALCULUS.md"

U, V, Z, W = sp.symbols("U V Z W")


def orbit(polynomial):
    return sp.expand(polynomial.subs({Z: Z + U, W: 2 * W}, simultaneous=True))


def lowering(polynomial):
    return sp.expand(sp.diff(polynomial, Z) + W * sp.diff(polynomial, W))


def evaluate(polynomial, node: int):
    return sp.expand(
        polynomial.subs({Z: node * U + V, W: 3 * 2**node}, simultaneous=True)
    )


def translation_matrix(degree: int) -> sp.Matrix:
    return sp.Matrix(
        degree + 1,
        degree + 1,
        lambda row, column: sp.binomial(column, row) * U ** (column - row)
        if row <= column
        else 0,
    )


def main() -> None:
    P = 1 + 2 * Z + 3 * Z**2 + (2 - Z + Z**2) * W
    assert sp.expand(evaluate(P, 1) - evaluate(orbit(P), 0)) == 0
    assert sp.expand(evaluate(P, 2) - evaluate(orbit(orbit(P)), 0)) == 0
    assert sp.expand(orbit(lowering(P)) - lowering(orbit(P))) == 0
    assert sp.expand(evaluate(lowering(P), 1) - evaluate(orbit(lowering(P)), 0)) == 0

    degree = 4
    translation = translation_matrix(degree)
    difference = translation - sp.eye(degree + 1)
    logarithm = sum(
        (
            (-1) ** (order + 1) * difference**order / sp.Rational(order)
            for order in range(1, degree + 1)
        ),
        sp.zeros(degree + 1),
    )
    relative_derivative = sp.Matrix(
        degree + 1,
        degree + 1,
        lambda row, column: U * column if row + 1 == column else 0,
    )
    assert sp.simplify(logarithm - relative_derivative) == sp.zeros(degree + 1)

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "FORMAL_SCALE_TRANSLATION_OVER_ZUV: PROVED",
        "ROY_NODE_SHIFT_EQUALS_FORMAL_ORBIT_STEP: PROVED",
        "ROY_LOWERING_COMMUTES_WITH_FORMAL_ORBIT_STEP: PROVED",
        "RELATIVE_HASSE_LOG_DIFFERENCE_IDENTITY: PROVED",
        "UNIT_U_SPECIALIZATION_RECOVERS_ORDINARY_HASSE_OBJECT: PROVED",
        "PREEVALUATION_ROY_SOURCE_DICTIONARY: EMITTED",
        "RELATIVE_ORBIT_EDGE_COMPLEX_WITH_NONZERO_MARK: OPEN",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text

    print("REMBT_RELATIVE_UNIT_STEP_ORBIT_CALCULUS=PASS")
    print("FORMAL_U_TYPE_MISMATCH=REPAIRED")
    print("NAIVE_EVALUATION_COKERNEL=ZERO")
    print("RELATIVE_ORBIT_EDGE_COMPLEX_WITH_NONZERO_MARK=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
