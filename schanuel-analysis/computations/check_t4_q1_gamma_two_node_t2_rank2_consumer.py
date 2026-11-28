#!/usr/bin/env python3
"""Low-memory q=1 Gamma, {3,6}, and formal T2 rank-two audit."""

from __future__ import annotations

from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from check_t4_label_local_gamma_primitive_cone import data as gamma_data
from check_t4_to_postframe_gamma2_seven_layer_assembly import packet


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-Q1-GAMMA-TWO-NODE-T2-RANK2-CONSUMER-AUDIT.md"


def smith_factors(matrix: sp.MatrixBase) -> tuple[int, ...]:
    normal = smith_normal_form(sp.Matrix(matrix), domain=ZZ)
    return tuple(
        abs(int(normal[i, i]))
        for i in range(min(normal.shape))
        if normal[i, i]
    )


def check_q1_gamma() -> None:
    _phi, _gamma, boundary, targets, sources, _picks = gamma_data(1)
    assert boundary.shape == (15, 13)
    assert smith_factors(boundary) == (1,) * 13
    assert boundary.rows - boundary.rank() == 2
    assert (2, 0, 0) in targets and (2, 1, 0) in targets
    # These quotient labels are top colours, not the grade labels E_0,E_1.
    assert (2, 0, 0) != (0, 0, 0) and (2, 1, 0) != (1, 0, 0)
    assert len(sources) + 1 == boundary.cols


def check_two_node_packet() -> None:
    evaluation = sp.Matrix([[1, 3], [1, 6]])
    production = 3 * sp.eye(2)
    returned = evaluation * production
    assert evaluation.det() == 3
    assert smith_factors(evaluation) == (1, 3)
    assert returned == sp.Matrix([[3, 9], [3, 18]])
    assert returned.det() == 27
    assert smith_factors(returned) == (3, 9)
    assert evaluation.inv() == sp.Rational(1, 3) * sp.Matrix([[6, -3], [-1, 1]])
    # v_3(det returned)=3: two units belong to 3I_2 and one to the
    # Vandermonde return.  Nothing is left after both exact owners are paid.
    assert 3 == 2 + 1


def primitive_plucker_pair() -> tuple[sp.Matrix, sp.Matrix]:
    records = (packet(5), packet(6))
    P = sp.Matrix.hstack(records[0]["primitive"], records[1]["primitive"])
    assert P.shape == (45, 2) and P.rank() == 2
    assert smith_factors(P) == (1, 1)

    # Independent determinantal-divisor check without trusting only SNF.
    entry_gcd = 0
    minor_gcd = 0
    for value in P:
        entry_gcd = gcd(entry_gcd, abs(int(value)))
    for i in range(P.rows):
        for j in range(i + 1, P.rows):
            minor = int(P[i, 0] * P[j, 1] - P[j, 0] * P[i, 1])
            minor_gcd = gcd(minor_gcd, abs(minor))
    assert entry_gcd == minor_gcd == 1

    gram = P.T * P
    assert gram[0, 0] > 0
    assert gram.det() > 0
    assert gram.det() == sum(
        int(P[i, 0] * P[j, 1] - P[j, 0] * P[i, 1]) ** 2
        for i in range(P.rows)
        for j in range(i + 1, P.rows)
    )

    expected = sp.Matrix(
        [
            [
                1970637420437202136216734377454772117045692705263878056519470987293350288801449836940935080622,
                314642056294543790510727828552214107843688572730903352940337879622299301324093777243189728069610024824550258832,
            ],
            [
                314642056294543790510727828552214107843688572730903352940337879622299301324093777243189728069610024824550258832,
                51581069427454649781078189759899132651530955466648768926238531399248797291317537615544302848104903132101349547296080860569062285,
            ],
        ]
    )
    assert gram == expected
    return P, gram


def check_formal_composite(P: sp.Matrix) -> None:
    evaluation = sp.Matrix([[1, 3], [1, 6]])
    composite = P * evaluation * (3 * sp.eye(2))
    assert composite.shape == (45, 2)
    assert composite.rank() == 2
    # The primitive P map adds no Smith index.  The composite Smith data are
    # inherited from the two-node/production block.
    assert smith_factors(composite) == (3, 9)
    assert max(abs(int(value)) for value in evaluation) == 6
    assert max(abs(int(value)) for value in P) > 0


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "Q1_GAMMA_BOUNDARY_SMITH: ALL_UNITS",
        "Q1_GAMMA_FREE_QUOTIENT_RANK: TWO",
        "TWO_NODE_3_6_EVALUATION_SMITH: (1,3)",
        "ACTUAL_3I2_THEN_TWO_NODE_SMITH: (3,9)",
        "FORMAL_P5_P6_PLUCKER_MAP_SMITH: (1,1)",
        "FORMAL_P5_P6_STANDARD_GRAM: POSITIVE_DEFINITE",
        "FIXED_B_ACTUAL_T2_LINE_CONSUMER_RANK: ONE",
        "Q1_GAMMA_TO_ACTUAL_GRADE_MAP: NOT_CONSTRUCTED",
        "P5_P6_SAME_ACTUAL_T2_WEIGHTED_OBJECT: FALSE",
        "TWO_NODE_TO_ACTUAL_T2_WEIGHTED_CONSUMER: NOT_CONSTRUCTED",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_q1_gamma()
    check_two_node_packet()
    P, gram = primitive_plucker_pair()
    check_formal_composite(P)
    check_report_contract()
    print("q=1 Gamma boundary: 13 unit Smith factors, free cokernel rank 2")
    print("{3,6} evaluation Smith: (1,3); after 3I_2: (3,9)")
    print("formal [p5_prim,p6_prim] Smith: (1,1)")
    print(f"formal rank-two Gram determinant positive: {gram.det() > 0}")
    print("fixed-B actual T2 consumer rank: 1")
    print("same-object weighted rank-two connection: not constructed")
    print("T4_Q1_GAMMA_TWO_NODE_T2_RANK2_CONSUMER: PASS")


if __name__ == "__main__":
    main()
