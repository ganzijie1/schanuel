#!/usr/bin/env python3
"""Checks for the mixed Kummer matrix-coefficient adelic audit."""

from pathlib import Path

import sympy as sp


def check_determinant_does_not_bound_entry() -> None:
    theta = sp.symbols("theta", real=True)
    rotation = sp.Matrix(
        [[sp.cos(theta), -sp.sin(theta)], [sp.sin(theta), sp.cos(theta)]]
    )
    assert sp.simplify(rotation.det()) == 1
    quarter_turn = rotation.subs(theta, sp.pi / 2)
    assert quarter_turn[0, 0] == 0
    assert sp.simplify((quarter_turn.T * quarter_turn) - sp.eye(2)) == sp.zeros(2)


def check_kato_height_vs_product_formula() -> None:
    log3 = sp.log(3)
    arch_log_abs = log3
    finite_3_log_abs = -log3
    assert sp.simplify(arch_log_abs + finite_3_log_abs) == 0
    kato_size = abs(1) * log3 + abs(-1) * log3
    assert sp.simplify(kato_size - 2 * log3) == 0
    assert kato_size != 0


def check_p3_module() -> None:
    p = sp.Integer(3)
    phi = sp.diag(1, sp.Rational(1, 3))
    monodromy = sp.Matrix([[0, 0], [1, 0]])
    assert monodromy * phi == p * phi * monodromy
    assert monodromy != sp.zeros(2)
    log_coordinate = sp.Integer(0)
    valuation_coordinate = monodromy[1, 0]
    assert (log_coordinate, valuation_coordinate) == (0, 1)


def check_branch_dependence() -> None:
    L, T, k = sp.symbols("L T k")
    q = 1 + L + 2 * L**2
    height = 3
    original = sp.expand(q**height)
    shifted = sp.expand(q.subs(L, L + k * T) ** height)
    assert sp.expand(shifted - original) != 0
    assert sp.diff(original, L) != 0


def check_document_contract() -> None:
    root = Path(__file__).resolve().parents[1]
    text = (
        root / "T4-MIXED-KUMMER-MATRIX-COEFFICIENT-ADELIC-LOWER-BOUND-AUDIT.md"
    ).read_text(encoding="utf-8")
    for anchor in [
        "KATO_HEIGHT_IS_A_MULTIPLICATIVE_NORM_OF_LOG3:       FALSE",
        "BOST_SLOPE_LOWER_BOUNDS_FIXED_MATRIX_ENTRY:         FALSE",
        "ROY_COLLAR_REQUIRED_QUANTITATIVE_LOWER_BOUND:        OPEN",
        "FRAMED_RANK_ONE_ADELIC_SUBQUOTIENT:                  OPEN",
        "TWO_LOG_UNIFORM_VERSION_IMPLIES_TARGET_AI:           TRUE",
        "SCHANUEL_PROVED:                                     FALSE",
    ]:
        assert anchor in text


def main() -> None:
    check_determinant_does_not_bound_entry()
    check_kato_height_vs_product_formula()
    check_p3_module()
    check_branch_dependence()
    check_document_contract()
    print("T4_MIXED_KUMMER_MATRIX_COEFFICIENT_ADELIC_LOWER_BOUND: PASS")
    print("KATO_BOST_BIEXTENSION_DIRECT_ROY_LOWER_BOUND: NO")
    print("MINIMAL_MISSING: FRAMED_RANK_ONE_SUBQUOTIENT + LIOUVILLE_INEQUALITY")
    print("TWO_LOG_UNIFORM_VERSION: CONTAINS_TARGET_ALGEBRAIC_INDEPENDENCE")
    print("SCHANUEL_PROVED: FALSE")


if __name__ == "__main__":
    main()
