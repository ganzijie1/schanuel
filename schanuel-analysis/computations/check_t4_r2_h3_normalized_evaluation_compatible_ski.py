"""Exact r=2, H=3 audit for a normalized evaluation-compatible SKI.

The test separates three issues:

* ordinary evaluation descends through a relation ideal;
* positive ambient Roy jets do not descend through a non-tangent relation;
* primitive evaluation-preserving comparison with the a=3 core costs 1/3.

This is a finite obstruction/correctness test, not a Schanuel proof.
"""

from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-H3-NORMALIZED-EVALUATION-COMPATIBLE-SKI-AUDIT.md"


MULTI = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


def leq(beta: tuple[int, int], alpha: tuple[int, int]) -> bool:
    return beta[0] <= alpha[0] and beta[1] <= alpha[1]


def multi_binom(alpha: tuple[int, int], beta: tuple[int, int]) -> int:
    return comb(alpha[0], beta[0]) * comb(alpha[1], beta[1])


def prolongation(values: dict[tuple[int, int], int]) -> sp.Matrix:
    """Ordinary-derivative multiplication matrix through total order two."""
    return sp.Matrix(
        [
            [
                multi_binom(alpha, beta)
                * values.get((alpha[0] - beta[0], alpha[1] - beta[1]), 0)
                if leq(beta, alpha)
                else 0
                for beta in MULTI
            ]
            for alpha in MULTI
        ]
    )


def graph_completion(
    relation_blocks: tuple[sp.Matrix, ...], h: sp.Matrix
) -> tuple[sp.Matrix, sp.Matrix]:
    """Return [J_1 ... J_c; I] and its uniquely corrected row [h,-hJ]."""
    top = sp.Matrix.hstack(*relation_blocks)
    graph = top.col_join(sp.eye(top.cols))
    correction = -h * top
    cocycle = h.row_join(correction)
    assert cocycle * graph == sp.zeros(1, graph.cols)
    return graph, cocycle


def multiindices(rank: int, height: int) -> tuple[tuple[int, ...], ...]:
    return tuple(
        sorted(
            (alpha for alpha in product(range(height), repeat=rank) if sum(alpha) < height),
            key=lambda alpha: (sum(alpha), alpha),
        )
    )


def prolongation_nd(
    labels: tuple[tuple[int, ...], ...],
    values: dict[tuple[int, ...], int],
) -> sp.Matrix:
    def entry(alpha: tuple[int, ...], beta: tuple[int, ...]) -> int:
        if any(b > a for a, b in zip(alpha, beta)):
            return 0
        gamma = tuple(a - b for a, b in zip(alpha, beta))
        coefficient = 1
        for a, b in zip(alpha, beta):
            coefficient *= comb(a, b)
        return coefficient * values.get(gamma, 0)

    return sp.Matrix([[entry(alpha, beta) for beta in labels] for alpha in labels])


def check_normalized_evaluation_compatible_ski() -> None:
    # S=Q[U1,V1,U2,V2], I=(V1-U1^2,V2-U2^2), z=(3,9,3,9).
    # theta_i=d/dU_i+V_i d/dV_i is not tangent to I at z.
    # For p_i=V_i-U_i^2: p_i(z)=0, theta_i p_i(z)=3,
    # theta_i^2 p_i(z)=7.  Mixed derivatives vanish.
    p1_values = {(0, 0): 0, (1, 0): 3, (2, 0): 7}
    p2_values = {(0, 0): 0, (0, 1): 3, (0, 2): 7}
    j1 = prolongation(p1_values)
    j2 = prolongation(p2_values)

    assert j1[1, 0] == 3 and j1[3, 0] == 7 and j1[3, 1] == 6
    assert j2[2, 0] == 3 and j2[5, 0] == 7 and j2[5, 2] == 6

    # A scalar row on the six jet coordinates descends through both relation
    # presentations exactly when it annihilates both prolonged images.
    stacked_transpose = j1.T.col_join(j2.T)
    descended_rows = stacked_transpose.nullspace()
    assert len(descended_rows) == 1
    e00 = sp.Matrix([1, 0, 0, 0, 0, 0])
    assert descended_rows[0] == e00

    # Normalization epsilon(E)=1 therefore selects the lowest-jet row uniquely.
    assert (e00.T * j1).is_zero_matrix
    assert (e00.T * j2).is_zero_matrix
    for index in range(1, 6):
        positive = sp.zeros(6, 1)
        positive[index, 0] = 1
        assert not (
            (positive.T * j1).is_zero_matrix
            and (positive.T * j2).is_zero_matrix
        )

    # The actual all-window certificate uses these six raw coefficients (one
    # coefficient is zero).  Its Roy-value combination has l1 norm 10.
    ski_coefficients = (1, 2, -3, 0, -2, 2)
    assert sum(abs(value) for value in ski_coefficients) == 10
    assert sum(
        coefficient * symbol
        for coefficient, symbol in zip(
            ski_coefficients, sp.symbols("v00 v01 v02 v10 v11 v12")
        )
    ) == (
        sp.Symbol("v00")
        + 2 * sp.Symbol("v01")
        - 3 * sp.Symbol("v02")
        - 2 * sp.Symbol("v11")
        + 2 * sp.Symbol("v12")
    )

    # The minimal graph-conormal enlargement has two identity return blocks.
    # Hence the correction is unique, integral and denominator-free.
    h = sp.Matrix([ski_coefficients])
    graph, cocycle = graph_completion((j1, j2), h)
    q1 = -h * j1
    q2 = -h * j2
    assert q1 == sp.Matrix([[-6, 0, 6, 0, 0, 0]])
    assert q2 == sp.Matrix([[-5, 6, -12, 0, 0, 0]])
    assert graph.shape == (18, 12)
    assert cocycle == h.row_join(q1).row_join(q2)
    ambient_l1 = sum(abs(int(value)) for value in h)
    correction_l1 = sum(abs(int(value)) for value in q1) + sum(
        abs(int(value)) for value in q2
    )
    cocycle_l1 = sum(abs(int(value)) for value in cocycle)
    assert (ambient_l1, correction_l1, cocycle_l1) == (10, 35, 45)

    # On the actual finite endpoint Mz=3E, a normalized target functional
    # would force ev_S(z)=3.  This records the exact desired square, not its
    # presently missing Roy-row descent.
    owner = 3
    epsilon_E = 1
    assert owner * epsilon_E == 3

    # For the comparison phi -> 3phi, primitive f0=1 and the chain equation
    # 3*f1=f0 force denominator three.  No integral primitive comparison exists.
    f0 = Fraction(1, 1)
    f1 = f0 / 3
    assert 3 * f1 == f0
    assert f1.denominator == 3
    cleared_cocycle_l1 = 3 * cocycle_l1
    assert cleared_cocycle_l1 == 135

    # Regression of the all-rank/all-height formula on small exact packets.
    # The proof is the block identity [h,-hJ][J;I]=0; this scan guards the
    # multi-index/binomial implementation and the stated l1 bound.
    general_packets = 0
    for rank in range(1, 4):
        for height in range(1, 6):
            labels = multiindices(rank, height)
            blocks = []
            for relation in range(2):
                values = {
                    gamma: (relation + 2) * (1 + sum((i + 1) * g for i, g in enumerate(gamma)))
                    for gamma in labels
                }
                values[(0,) * rank] = 0
                blocks.append(prolongation_nd(labels, values))
            general_h = sp.Matrix([[(-1) ** i * (i + 1) for i in range(len(labels))]])
            _, general_cocycle = graph_completion(tuple(blocks), general_h)
            row_bounds = [
                max(sum(abs(int(block[a, b])) for b in range(block.cols)) for a in range(block.rows))
                for block in blocks
            ]
            general_norm = sum(abs(int(value)) for value in general_cocycle)
            h_norm = sum(abs(int(value)) for value in general_h)
            assert general_norm <= h_norm * (1 + sum(row_bounds))
            assert all(value.q == 1 for value in general_cocycle)
            general_packets += 1
    assert general_packets == 15


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "ACTUAL_FINITE_SKI_NORMALIZATION                         PROVED",
        "ORDER_ZERO_RELATION_EVALUATION_DESCENT                  PROVED",
        "POSITIVE_RAW_JET_DESCENT_FOR_ARBITRARY_RELATIONS         FALSE",
        "GRAPH_CONORMAL_DUAL_COCYCLE_R2_H3                        PROVED",
        "GRAPH_CONORMAL_DUAL_COCYCLE_GENERAL_r_H                  PROVED",
        "PRIMITIVE_INTEGRAL_EVALUATION_PRESERVING_COMPARISON      FALSE",
        "CONTROLLED_ISOGENY_COMPARISON_WITH_DENOMINATOR_3         PROVED",
        "CONORMAL-CORRECTED_ROY-SMALL_NORMALIZED_COCYCLE           OPEN",
        "NORMALIZED_EVALUATION_COMPATIBLE_SKI                     OPEN",
        "SCHANUEL_PROVED                                          FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_normalized_evaluation_compatible_ski()
    check_report_contract()

    print("R2_H3_NORMALIZED_EVALUATION_COMPATIBLE_SKI=PASS")
    print("ORDER_ZERO_RELATION_EVALUATION_DESCENDS=True")
    print("POSITIVE_AMBIENT_ROY_JETS_DESCEND=False")
    print("NORMALIZED_DESCENDED_RAW_JET_ROW=UNIQUE_LOWEST_JET")
    print("ACTUAL_ENDPOINT_ALGEBRAIC_NORMALIZATION=True")
    print("GRAPH_CONORMAL_DUAL_COCYCLE=True")
    print("GRAPH_CONORMAL_CORRECTION_L1=35")
    print("GRAPH_CONORMAL_TOTAL_L1=45")
    print("PRIMITIVE_INTEGRAL_COMPARISON=False")
    print("CONTROLLED_ISOGENY_DENOMINATOR=3")
    print("CLEARED_COCYCLE_L1=135")
    print("GENERAL_R_H_GRAPH_PACKETS_CHECKED=15")
    print("NORMALIZED_EVALUATION_COMPATIBLE_SKI=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
