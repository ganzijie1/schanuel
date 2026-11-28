#!/usr/bin/env python3
"""Dual conormal completion of the production-Hasse rows.

The calculation separates three statements which are easy to conflate:

* the bare divided-Hasse row is generally not a cocycle after a relation is
  prolonged;
* the graph-conormal completion [M_f; I] has an explicit integral dual
  cocycle [I, -M_f];
* the full-Phi mixed exchange is a right action on inputs, not a left-row
  expansion in the declared ordinary Roy rows.
"""

from __future__ import annotations

from math import comb
from pathlib import Path

import sympy as sp

from check_t4_production_hasse_prefix_exchange import (
    source_degree_lowering,
    source_mode_power,
    target_degree_lowering,
    target_jet_raising,
)
from crc_wmtt_four_face_totalization import four_face_completion
from t4_production_conormal_window_embedding import (
    production_matrix,
    source_labels,
    target_labels,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-DUAL-CONORMAL-PRODUCTION-HASSE-COCYCLE-AUDIT.md"


def hasse_multiplication(coefficients: list[sp.Expr]) -> sp.Matrix:
    """Multiplication by f on divided jets, f_i=partial_U^[i]f(x)."""
    cutoff = len(coefficients) - 1
    return sp.Matrix(
        cutoff + 1,
        cutoff + 1,
        lambda row, column: coefficients[row - column] if row >= column else 0,
    )


def universal_graph_conormal_check(max_cutoff: int = 7) -> None:
    for cutoff in range(max_cutoff + 1):
        coefficients = list(sp.symbols(f"f0:{cutoff + 1}"))
        multiplication = hasse_multiplication(coefficients)
        graph = multiplication.col_join(sp.eye(cutoff + 1))
        cocycles = sp.eye(cutoff + 1).row_join(-multiplication)
        assert cocycles * graph == sp.zeros(cutoff + 1)
        assert cocycles[:, : cutoff + 1] == sp.eye(cutoff + 1)

        # Leading prefixes are literal leading submatrices, so the completion
        # is compatible with increasing the Hasse cutoff.
        if cutoff:
            previous = hasse_multiplication(coefficients[:-1])
            assert multiplication[:cutoff, :cutoff] == previous
            assert cocycles[:cutoff, :cutoff].row_join(
                cocycles[:cutoff, cutoff + 1 : 2 * cutoff + 1]
            ) == sp.eye(cutoff).row_join(-previous)


def parabola_relation_check(max_cutoff: int = 7) -> None:
    # f=V-U^2 at (U,V)=(3,9), with divided U-Hasse coefficients.
    for cutoff in range(1, max_cutoff + 1):
        coefficients = [sp.Integer(0), sp.Integer(-6)]
        coefficients += [sp.Integer(-1)] if cutoff >= 2 else []
        coefficients += [sp.Integer(0)] * (cutoff + 1 - len(coefficients))
        multiplication = hasse_multiplication(coefficients)

        # The first positive row is the minimal obstruction and survives over
        # Q.  It is not a height or torsion phenomenon.
        first = sp.eye(cutoff + 1)[1, :]
        obstruction = first.T.T * multiplication
        assert obstruction == sp.Matrix([[-6] + [0] * cutoff])
        assert obstruction.rank() == 1

        graph = multiplication.col_join(sp.eye(cutoff + 1))
        completed = first.T.T.row_join(-obstruction)
        assert completed * graph == sp.zeros(1, cutoff + 1)

        # Every higher completion has bandwidth two and coefficients 6,1.
        for order in range(2, cutoff + 1):
            row = sp.eye(cutoff + 1)[order, :].T.T
            defect = row * multiplication
            expected = sp.zeros(1, cutoff + 1)
            expected[0, order - 2] = -1
            expected[0, order - 1] = -6
            assert defect == expected
            assert row.row_join(-defect) * graph == sp.zeros(1, cutoff + 1)


def split_four_face_check() -> None:
    # F_1 -> F_0 has a constant homology coordinate and a split contractible
    # coordinate.  epsilon is its constant-face augmentation.
    coefficients = [sp.Integer(0), sp.Integer(-6), sp.Integer(-1)]
    multiplication = hasse_multiplication(coefficients)
    graph = multiplication.col_join(sp.eye(3))
    cocycle = sp.eye(3)[2, :].T.T.row_join(-(sp.eye(3)[2, :].T.T * multiplication))

    face_differential = sp.Matrix([[0], [1]])
    epsilon = sp.Matrix([[1, 0]])
    assert epsilon * face_differential == sp.zeros(1, 1)

    # Degree-one differential of Tot(graph complex tensor face complex).
    total_relation = sp.kronecker_product(graph, sp.eye(2))
    total_face = sp.kronecker_product(sp.eye(graph.rows), face_differential)
    total_cocycle = sp.kronecker_product(cocycle, epsilon)
    assert total_cocycle * total_relation == sp.zeros(1, total_relation.cols)
    assert total_cocycle * total_face == sp.zeros(1, total_face.cols)

    # Without the conormal identity arrow, the constant-face retract retains
    # the nonzero relation obstruction.
    bare = sp.eye(3)[1, :].T.T
    assert sp.kronecker_product(bare, epsilon) * sp.kronecker_product(
        multiplication, sp.eye(2)
    ) != sp.zeros(1, 6)


def actual_split_four_face_no_go_check() -> None:
    """The complete split four-face has no hidden degree-zero correction."""
    face_d1, _face_d2, projection, *_rest = four_face_completion()
    constant = sp.Matrix([[1] + [0] * (face_d1.rows - 1)])
    left_kernel = face_d1.T.nullspace()
    assert len(left_kernel) == 1
    assert left_kernel[0].T == constant
    assert projection == constant.T * constant

    multiplication = hasse_multiplication([sp.Integer(0), sp.Integer(-6)])
    total_d1 = sp.kronecker_product(face_d1, sp.eye(2)).row_join(
        sp.kronecker_product(sp.eye(face_d1.rows), multiplication)
    )
    desired = sp.Matrix([[0, 1]])

    # Solve simultaneously for a total degree-zero cocycle and for its
    # prescribed restriction to the constant face.  The system is
    # inconsistent already over Q.
    variables = sp.symbols(f"x0:{total_d1.rows}")
    row = sp.Matrix([variables])
    equations = list(row * total_d1)
    equations += [row[0, i] - desired[0, i] for i in range(2)]
    solution = sp.linsolve(equations, variables)
    assert solution is sp.EmptySet or solution == sp.EmptySet

    # The reason is structural: killing the face columns forces
    # row=epsilon tensor g, after which the relation defect is unchanged.
    forced = sp.kronecker_product(constant, desired)
    assert forced * sp.kronecker_product(face_d1, sp.eye(2)) == sp.zeros(
        1, face_d1.cols * 2
    )
    assert forced * sp.kronecker_product(
        sp.eye(face_d1.rows), multiplication
    ) != sp.zeros(1, face_d1.rows * 2)


def production_row(rows, order: int, node: int = 3) -> sp.Matrix:
    return sp.Matrix([[
        comb(degree, order) * node ** (degree - order)
        if colour == 0 and jet == 0 and degree >= order
        else 0
        for degree, colour, jet in rows
    ]])


def ordinary_roy_row(rows, order: int, node: int = 3) -> sp.Matrix:
    return sp.Matrix([[
        node**degree if colour == 0 and jet == order else 0
        for degree, colour, jet in rows
    ]])


def row_span_and_mixed_exchange_check() -> None:
    q, ordinary_order = 6, 4
    rows = target_labels(q, ordinary_order, colours=2)
    labels = source_labels(q, modes=3, orders=4)
    phi = production_matrix(rows, labels)
    roy = sp.Matrix.vstack(
        *(ordinary_roy_row(rows, order) for order in range(ordinary_order + 1))
    )

    for order in range(1, ordinary_order + 1):
        hasse = production_row(rows, order)
        # Even over Q, the production-Hasse row is outside the span of all
        # declared fixed-node ordinary-jet rows.  Restriction to jet block 0
        # already proves this, and rank supplies an exact finite witness.
        assert roy.rank() == ordinary_order + 1
        assert roy.col_join(hasse).rank() == ordinary_order + 2

        lowering = target_degree_lowering(rows, order)
        lambda_three = ordinary_roy_row(rows, 0)
        assert hasse == lambda_three * lowering

        # Full mixed exchange, followed by lambda_3.  All positive target-jet
        # branches die, leaving a right action A_order on source vectors.
        mixed = sp.zeros(phi.rows, phi.cols)
        for source_order in range(order + 1):
            mixed += (
                target_jet_raising(rows, order - source_order)
                * phi
                * source_degree_lowering(labels, source_order)
                * source_mode_power(labels, order - source_order)
            )
        assert lowering * phi == mixed
        right_action = phi * source_degree_lowering(labels, order)
        assert hasse * phi == lambda_three * right_action

        # This does not become a left-row expansion: the exact row-span
        # obstruction above remains unchanged.


def coefficient_budget_check() -> None:
    # The mixed-exchange source lowering has one coefficient per column and
    # max binomial coefficient at most 2^q.  With s0=32/25<u=27/20 this is
    # subcritical on q=N^(s0+o(1)).  Check the exact elementary inequality.
    for q in range(1, 65):
        assert max(comb(q, k) for k in range(q + 1)) <= 2**q
    assert sp.Rational(32, 25) < sp.Rational(27, 20)

    # The fixed parabola correction has uniformly bounded l1 norm.
    for cutoff in range(2, 16):
        coefficients = [0, -6, -1] + [0] * (cutoff - 2)
        matrix = hasse_multiplication(list(map(sp.Integer, coefficients)))
        for order in range(cutoff + 1):
            assert sum(abs(x) for x in matrix.row(order)) <= 7


def report_contract_check() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for anchor in (
        "BARE_POSITIVE_HASSE_COCYCLE: FALSE",
        "MINIMAL_PARABOLA_OBSTRUCTION_CLASS: -6 e_0",
        "GRAPH_CONORMAL_DUAL_COCYCLES: PROVED_ALL_ORDER",
        "SPLIT_FOUR_FACE_EXTENSION_AFTER_GRAPH_COMPLETION: PROVED",
        "EXISTING_SPLIT_FOUR_FACE_HIDDEN_CORRECTION: IMPOSSIBLE",
        "DECLARED_ROY_LEFT_ROW_EXPANSION: IMPOSSIBLE_IN_LITERAL_ENDPOINT",
        "MIXED_EXCHANGE_RIGHT_ACTION: PROVED_NOT_A_LEFT_ROW_EXPANSION",
        "CONDITIONAL_COEFFICIENT_BUDGET: SUBCRITICAL",
        "ACTUAL_ENDPOINT_GRAPH_CONORMAL_ARROW: OPEN",
        "SAME_OBJECT_ANALYTIC_ATTACHMENT: OPEN",
        "SCHANUEL_PROVED: FALSE",
        "Masullo manuscript is not used",
    ):
        assert anchor in text, anchor


def main() -> None:
    universal_graph_conormal_check()
    parabola_relation_check()
    split_four_face_check()
    actual_split_four_face_no_go_check()
    row_span_and_mixed_exchange_check()
    coefficient_budget_check()
    report_contract_check()
    print("T4_DUAL_CONORMAL_PRODUCTION_HASSE_COCYCLE_AUDIT=PASS")
    print("all-order graph-conormal cocycles [I,-M_f]: exact")
    print("minimal parabola obstruction: -6 e_0, nonzero over Q")
    print("mixed exchange: right input action, not declared-Roy left row span")


if __name__ == "__main__":
    main()
