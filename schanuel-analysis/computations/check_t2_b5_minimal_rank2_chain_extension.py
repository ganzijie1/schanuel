#!/usr/bin/env python3
"""Exact B=5 rank-two chain extension and bottom-index audit."""

from __future__ import annotations

from functools import reduce
from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t2_fixed_b5_second_plucker_direction import (
    defect_pair,
    old_packet,
    weighted_gram,
)
from t2_boundary_signed_cone import boundary_data


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T2-B5-MINIMAL-RANK2-CHAIN-EXTENSION-AUDIT.md"
PAIRS = tuple(combinations(range(10), 2))


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def primitive_bottom_row() -> tuple[sp.Matrix, int, int]:
    covectors = boundary_data(5)["bottom_covectors"]
    beta_rational = sp.Matrix(
        [[
            covectors[0, i] * covectors[1, j]
            - covectors[0, j] * covectors[1, i]
            for i, j in PAIRS
        ]]
    )
    denominator = reduce(
        sp.ilcm, (sp.denom(value) for value in beta_rational), 1
    )
    integral = (denominator * beta_rational).applyfunc(int)
    content = abs(int(sp.gcd_list(list(integral))))
    primitive = integral.applyfunc(lambda value: int(value) // content)
    assert denominator == 243 and content == 2
    assert abs(int(sp.gcd_list(list(primitive)))) == 1
    assert max(abs(int(value)) for value in primitive) == 109_312
    return primitive, int(denominator), content


def integral_left_inverse(P: sp.Matrix) -> sp.Matrix:
    """Construct L P=I from a Bezout combination of maximal minors."""
    assert P.shape == (45, 2)
    left_inverse = sp.zeros(2, 45)
    divisor = 0
    for i, j in combinations(range(P.rows), 2):
        square = P[[i, j], :]
        minor = int(square.det())
        if not minor:
            continue
        old_scale, new_scale, new_divisor = map(
            int, sp.gcdex(divisor, minor)
        )
        if new_divisor < 0:
            old_scale, new_scale, new_divisor = (
                -old_scale, -new_scale, -new_divisor
            )
        selector = sp.zeros(2, 45)
        selector[0, i] = 1
        selector[1, j] = 1
        left_inverse = (
            old_scale * left_inverse
            + new_scale * square.adjugate() * selector
        )
        divisor = new_divisor
        if divisor == 1:
            break
    assert divisor == 1
    assert left_inverse * P == sp.eye(2)
    assert all(sp.denom(value) == 1 for value in left_inverse)
    return left_inverse


def check_bottom(P: sp.Matrix) -> dict[str, object]:
    beta, denominator, content = primitive_bottom_row()
    restriction = beta * P
    expected = sp.Matrix([[
        92870746128082648078624681843378474556399010528,
        -990880947720,
    ]])
    assert restriction == expected
    restriction_content = gcd(
        abs(int(restriction[0, 0])), abs(int(restriction[0, 1]))
    )
    assert restriction_content == 72

    x, y, divisor = map(
        int, sp.gcdex(int(restriction[0, 0]), int(restriction[0, 1]))
    )
    assert divisor == 72
    target_second_row = sp.Matrix([[-y, x]])
    assert target_second_row == sp.Matrix([[
        571769745001634505115864357772747310671123717,
        -6100475881,
    ]])
    literal_return = sp.Matrix.vstack(restriction, target_second_row)
    assert literal_return.det() == 72
    assert smith_factors(literal_return) == (1, 72)

    left_inverse = integral_left_inverse(P)
    second_row = target_second_row * left_inverse
    assert second_row * P == target_second_row
    assert all(sp.denom(value) == 1 for value in second_row)

    saturated_first_target = restriction.applyfunc(lambda value: int(value) // 72)
    assert saturated_first_target == sp.Matrix([[
        1289871474001147889980898358935812146616652924,
        -13762235385,
    ]])
    saturated_beta = saturated_first_target * left_inverse
    saturated_return = sp.Matrix.vstack(saturated_beta, second_row)
    assert all(sp.denom(value) == 1 for value in saturated_return)
    assert saturated_return * P == sp.Matrix.vstack(
        saturated_first_target, target_second_row
    )
    assert (saturated_return * P).det() == 1
    assert smith_factors(saturated_return * P) == (1, 1)
    assert (beta - 72 * saturated_beta) * P == sp.zeros(1, 2)
    assert (sp.Matrix.vstack(beta, second_row) * P).det() == 72

    max_digits = max(
        len(str(abs(int(value))))
        for value in saturated_return
        if value
    )
    assert max_digits == 703
    return {
        "ambient_beta_denominator": denominator,
        "ambient_beta_content_before_primitive": content,
        "selected_restriction_content": restriction_content,
        "literal_return_smith": (1, 72),
        "saturated_return_smith": (1, 1),
        "witness_max_decimal_digits": max_digits,
    }


def check_chain_and_interfaces(P: sp.Matrix) -> None:
    data = boundary_data(5)
    assert data["defect_color"] == 3
    assert data["recovered_post_defect"] is None
    # At B=5, the next colour is the bottom colour B-1=4.  Hence no regular
    # post-defect changing-mode map occurs.
    assert data["defect_color"] + 1 == 5 - 1

    node_matrix = sp.Matrix([[1, 3], [1, 6]])
    assert smith_factors(node_matrix) == (1, 3)
    assert abs(int(node_matrix.det())) == 3
    assert 72 // abs(int(node_matrix.det())) == 24
    assert P.rank() == 2


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "B5_POST_DEFECT_CHANGING_MODE_STEPS: ZERO",
        "B5_RANK2_DEFECT_IMAGE_NONVANISHING: PROVED",
        "B5_ACTUAL_BOTTOM_RESTRICTION_CONTENT: 72",
        "B5_LITERAL_BETA_PLUS_ANY_ROW_PRIMITIVE_RETURN: IMPOSSIBLE",
        "B5_SHARP_LITERAL_BOTTOM_RETURN_SMITH: (1,72)",
        "B5_SATURATED_BOTTOM_RETURN_SMITH: (1,1)",
        "B5_BOTTOM_SATURATION_INDEX: 72",
        "B5_LOCAL_WEIGHTED_CHAIN_GRAM: POSITIVE_DEFINITE",
        "T4_TWO_NODE_RETURN_SMITH: (1,3)",
        "T2_T4_RETURN_RELATIVE_DETERMINANT_FACTOR: 24",
        "Q1_GAMMA_TO_T2_TOP_LABEL_MAP: NOT_CONSTRUCTED",
        "ACTUAL_T4_GRADES_TO_T2_TOP_LABEL_MAP: NOT_CONSTRUCTED",
        "MINIMAL_COMPLETE_EXTENSION: ONE_TOP_LINE_PLUS_BOTTOM_INDEX_72_AND_ONE_ROW",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    p = old_packet()
    P, _standard_gram, source_denominator = defect_pair(p)
    local_gram = weighted_gram(P)
    bottom = check_bottom(P)
    check_chain_and_interfaces(P)
    check_report_contract()
    assert source_denominator == 49_298
    assert local_gram.det() > 0
    print("B=5 post-defect changing-mode steps: 0")
    print("rank-two defect image and local weighted Gram: nonzero/positive")
    print(f"actual beta restriction content: {bottom['selected_restriction_content']}")
    print(f"sharp literal return Smith: {bottom['literal_return_smith']}")
    print(f"saturated return Smith: {bottom['saturated_return_smith']}")
    print("T4 {3,6} return Smith: (1,3); relative determinant factor: 24")
    print("Gamma/actual-grade/T2 top label interface: not constructed")
    print("T2_B5_MINIMAL_RANK2_CHAIN_EXTENSION: PASS")


if __name__ == "__main__":
    main()
