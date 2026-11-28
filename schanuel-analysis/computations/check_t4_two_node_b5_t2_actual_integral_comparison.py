#!/usr/bin/env python3
"""Actual-matrix T4 two-node / B=5 T2 integral comparison audit."""

from __future__ import annotations

from itertools import permutations, product
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t2_b5_minimal_rank2_chain_extension import (
    integral_left_inverse,
    primitive_bottom_row,
)
from check_t2_fixed_b5_second_plucker_direction import defect_pair, old_packet


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-TWO-NODE-B5-T2-ACTUAL-INTEGRAL-COMPARISON-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def valuation(value: int, prime: int) -> int:
    value = abs(value)
    exponent = 0
    while value and value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def actual_returns() -> tuple[sp.Matrix, sp.Matrix, sp.Matrix, sp.Matrix]:
    packet = old_packet()
    target, _, _ = defect_pair(packet)
    beta, _, _ = primitive_bottom_row()
    b = beta * target
    x, y, divisor = map(int, sp.gcdex(int(b[0, 0]), int(b[0, 1])))
    assert divisor == 72
    second_target = sp.Matrix([[-y, x]])
    literal = sp.Matrix.vstack(b, second_target)
    assert literal.det() == 72

    left_inverse = integral_left_inverse(target)
    beta_sat = b.applyfunc(lambda z: int(z) // 72) * left_inverse
    ell = second_target * left_inverse
    saturated = sp.Matrix.vstack(beta_sat, ell) * target
    assert saturated.det() == 1
    assert (beta - 72 * beta_sat) * target == sp.zeros(1, 2)
    assert beta - 72 * beta_sat != sp.zeros(1, beta.cols)
    return target, beta, literal, saturated


def signed_permutation_matrices() -> list[sp.Matrix]:
    result = []
    for perm in permutations(range(2)):
        for signs in product((-1, 1), repeat=2):
            matrix = sp.zeros(2)
            for column, row in enumerate(perm):
                matrix[row, column] = signs[column]
            result.append(matrix)
    return result


def check_literal_diagram(literal: sp.Matrix) -> None:
    node = sp.Matrix([[1, 3], [1, 6]])
    direct = literal * node.inv()
    assert any(sp.denom(z) == 3 for z in direct)
    assert not all(sp.denom(z) == 1 for z in direct)

    # No label-preserving signed permutation repairs integrality.
    for top in signed_permutation_matrices():
        bottom = literal * top * node.inv()
        assert not all(sp.denom(z) == 1 for z in bottom)

    # The exact mod-3 integrality condition is b+d=0 for the second column
    # (b,d) of top.  The following shear is the smallest unit example.
    top = sp.Matrix([[1, -1], [0, 1]])
    assert int(top[0, 1] + top[1, 1]) % 3 == 0
    bottom = literal * top * node.inv()
    assert all(sp.denom(z) == 1 for z in bottom)
    assert literal * top == bottom * node
    assert top.det() == 1
    assert bottom == sp.Matrix(
        [
            [
                216698407632192845516790924301216440961891340472,
                -123827661504110197438166242457837966405492329944,
            ],
            [
                1334129405003813845270350168136410393599447300,
                -762359660002179340154485810363663082928323583,
            ],
        ]
    )
    assert smith_factors(node) == (1, 3)
    assert smith_factors(literal) == (1, 72)
    assert smith_factors(bottom) == (1, 24)
    assert abs(int(bottom.det())) == 24

    # Determinant balance proves minimality for every unimodular top map.
    assert abs(int(literal.det())) == abs(int(bottom.det() * node.det()))
    assert {
        p: (valuation(int(node.det()), p), valuation(int(bottom.det()), p),
            valuation(int(literal.det()), p))
        for p in (2, 3)
    } == {2: (0, 3, 3), 3: (1, 1, 2)}


def check_saturated_diagram(saturated: sp.Matrix) -> None:
    node = sp.Matrix([[1, 3], [1, 6]])
    top = sp.diag(1, 3)
    bottom = saturated * top * node.inv()
    assert all(sp.denom(z) == 1 for z in bottom)
    assert saturated * top == bottom * node
    assert smith_factors(saturated) == (1, 1)
    assert smith_factors(top) == (1, 3)
    assert smith_factors(bottom) == (1, 1)
    assert bottom == sp.Matrix(
        [
            [
                2579742948002295779961796717871624306995541233,
                -1289871474001147889980898358935812160378888309,
            ],
            [
                1143539490003269010231728715545494627442723315,
                -571769745001634505115864357772747316771599598,
            ],
        ]
    )
    # det(S)=1 and det(C)=3 forbid both vertical maps being unimodular.
    assert abs(int(top.det())) == 3
    assert abs(int(bottom.det())) == 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "ACTUAL_LITERAL_COMMUTING_DIAGRAM_AFTER_GL2_SHEAR: CONSTRUCTED",
        "IDENTITY_LABEL_COMPARISON_INTEGRAL: FALSE",
        "SIGNED_PERMUTATION_LABEL_COMPARISON_INTEGRAL: FALSE",
        "MINIMAL_RELATIVE_COMPARISON_SMITH: (1,24)",
        "RELATIVE_2_PRIMARY_INDEX: 8",
        "RELATIVE_3_PRIMARY_INDEX: 3",
        "LITERAL_INDEX_FACTORIZATION: 72=3*24",
        "SATURATED_BOTTOM_PRIMITIVE_COMPARISON: CONSTRUCTED",
        "SATURATED_TOP_COMPARISON_SMITH: (1,3)",
        "SATURATED_BOTTOM_COMPARISON_SMITH: (1,1)",
        "SATURATION_PRESERVES_LITERAL_BETA5_OWNERSHIP: FALSE",
        "LABEL_PRESERVING_E_T_T2_CHAIN_MAP: NOT_CONSTRUCTED",
        "FIRST_REMAINING_OBSTRUCTION: LABEL_OWNERSHIP",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    target, beta, literal, saturated = actual_returns()
    assert target.shape == (45, 2) and beta.shape == (1, 45)
    check_literal_diagram(literal)
    check_saturated_diagram(saturated)
    check_report_contract()
    print("identity/signed-permutation labelled comparisons: nonintegral")
    print("unimodular top shear: exact commuting diagram")
    print("literal relative comparison Smith: (1,24) = (1,2^3*3)")
    print("primary ledger: v2 0+3=3; v3 1+1=2")
    print("saturated bottom comparison: primitive; top Smith: (1,3)")
    print("saturation preserves literal ambient beta5: false")
    print("T4_TWO_NODE_B5_T2_ACTUAL_INTEGRAL_COMPARISON: PASS")


if __name__ == "__main__":
    main()
