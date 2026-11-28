#!/usr/bin/env python3
"""Exact small checks for the production-collar attachment criterion."""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PRODUCTION-COLLAR-ATTACHMENT-LATTICE-CRITERION.md"
sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_t4_actual_endpoint_finite_ski_audit import (  # noqa: E402
    COEFFICIENTS,
    build_endpoint,
)
from check_t4_actual_r2_b3_direct_target_relative_droc import (  # noqa: E402
    certificate,
    direct_b3_rows,
    row_ledger,
)


def combined_system(
    grammar: sp.Matrix,
    grammar_rhs: sp.Matrix,
    h0: sp.Matrix,
    h_basis: tuple[sp.Matrix, ...],
    boundary: sp.Matrix,
    owner: sp.Matrix,
    lam: sp.Matrix,
) -> tuple[sp.Matrix, sp.Matrix]:
    """Return K,r for grammar, owner normalization, and qD=3t."""
    n = grammar.cols
    source_rank = boundary.cols
    assert len(h_basis) == n
    zero_grammar_t = sp.zeros(grammar.rows, source_rank)

    owner_coefficients = sp.Matrix(
        [[int((row * owner)[0]) for row in h_basis]]
    )
    owner_rhs = sp.Matrix([[1 - int((h0 * owner)[0])]])

    residual_columns = sp.zeros(source_rank, n)
    for index, row in enumerate(h_basis):
        residual_columns[:, index] = (row * boundary).T
    residual0 = ((h0 - lam) * boundary).T

    matrix = grammar.row_join(zero_grammar_t)
    matrix = matrix.col_join(
        owner_coefficients.row_join(sp.zeros(1, source_rank))
    )
    matrix = matrix.col_join(
        residual_columns.row_join(-3 * sp.eye(source_rank))
    )
    rhs = grammar_rhs.col_join(owner_rhs).col_join(-residual0)
    return matrix, rhs


def check_abstract_criterion_and_collar() -> None:
    boundary = sp.Matrix([[3, 0, 0], [0, 1, 3]])
    old = boundary[:, :2]
    collar = boundary[:, 2:]
    owner = sp.Matrix([1, 0])
    lam = sp.Matrix([[1, 0]])
    h0 = lam.copy()
    direction = sp.Matrix([[0, 1]])

    grammar = sp.Matrix([[1]])
    positive_matrix, positive_rhs = combined_system(
        grammar,
        sp.Matrix([3]),
        h0,
        (direction,),
        boundary,
        owner,
        lam,
    )
    # x=3 and t=(0,1,3) solve every condition integrally.
    witness = sp.Matrix([3, 0, 1, 3])
    assert positive_matrix * witness == positive_rhs
    q = 3 * direction
    assert q * old == sp.Matrix([[0, 3]])
    assert q * collar == sp.Matrix([[9]])

    negative_matrix, negative_rhs = combined_system(
        grammar,
        sp.Matrix([1]),
        h0,
        (direction,),
        boundary,
        owner,
        lam,
    )
    rational_solution = sp.linsolve(
        (negative_matrix, negative_rhs)
    )
    solution = next(iter(rational_solution))
    assert solution[0] == 1
    assert solution[2] == sp.Rational(1, 3)
    assert not all(value.q == 1 for value in solution)


def check_shortest_lift_and_rank_separation() -> None:
    boundary = sp.Matrix([[3, 0, 0], [0, 1, 3]])
    owner = sp.Matrix([1, 0])
    lam = sp.Matrix([[1, 0]])
    direction = sp.Matrix([[0, 1]])
    zero_direction = sp.zeros(1, 2)

    # The grammar x-6k=3 leaves an affine solution lattice.  Congruence is
    # automatic on it, but selecting the smallest correction is extra work.
    matrix, rhs = combined_system(
        sp.Matrix([[1, -6]]),
        sp.Matrix([3]),
        lam,
        (direction, zero_direction),
        boundary,
        owner,
        lam,
    )
    candidates = []
    for k in range(-8, 9):
        x = 3 + 6 * k
        t = sp.Matrix([0, x // 3, x])
        vector = sp.Matrix([x, k, *t])
        assert matrix * vector == rhs
        candidates.append((max(abs(int(value)) for value in t), x, k))
    assert min(height for height, _, _ in candidates) == 3
    assert {x for height, x, _ in candidates if height == 3} == {-3, 3}

    # Arithmetic attachment data do not determine analytic packet rank.
    rank_one_packet = sp.Matrix([[1, 2], [2, 4]])
    full_rank_packet = sp.eye(2)
    assert rank_one_packet.rank() == 1
    assert full_rank_packet.rank() == 2


def check_actual_finite_rows() -> None:
    rows, labels, _, _, _, endpoint = build_endpoint(1)
    constant_index = rows.index((0, 0, 0))
    owner = sp.SparseMatrix(endpoint.rows, 1, {(constant_index, 0): 1})
    z = certificate(endpoint.cols)
    assert endpoint * z == 3 * owner

    h = sp.zeros(1, endpoint.rows)
    for index, coefficient in enumerate(COEFFICIENTS):
        h[0, index] = coefficient
    lam = sp.zeros(1, endpoint.rows)
    lam[0, constant_index] = 1
    q = h - lam
    residual = sp.Matrix(q * endpoint)
    assert all(int(value) % 3 == 0 for value in residual)
    t = residual / 3
    assert row_ledger(t) == (40, 18, 232)
    assert t * z == sp.zeros(1, 1)

    packet, raw = direct_b3_rows(labels, endpoint.cols)
    repaired_q = sp.Matrix([[0, 2, -3, 0, -2, 1]])
    repaired_residual = sp.Matrix(repaired_q * packet)
    assert all(int(value) % 3 == 0 for value in repaired_residual)
    repaired_t = repaired_residual / 3
    assert row_ledger(repaired_t) == (24, 108, 640)
    assert raw.rank() == 3


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "COMBINED PRODUCTION-COLLAR LATTICE CRITERION          NECESSARY_AND_SUFFICIENT",
        "INTEGER FEASIBILITY TEST                              SMITH_OR_HERMITE_MEMBERSHIP",
        "SHORTEST INTEGRAL LIFT                               SEPARATE_AFFINE_LATTICE_OPTIMIZATION",
        "ANALYTIC PACKET RANK                                 SEPARATE_DETERMINANTAL_GATE",
        "FIXED GLOBAL RESOLUTION ALONE CLOSES CRITERION        FALSE",
        "ARBITRARY-WINDOW ACTUAL ATTACHMENT                    OPEN",
        "SCHANUEL PROVED                                       FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_abstract_criterion_and_collar()
    check_shortest_lift_and_rank_separation()
    check_actual_finite_rows()
    check_report_contract()
    print("T4_PRODUCTION_COLLAR_ATTACHMENT_LATTICE_CRITERION=PASS")
    print("COMBINED_INTEGER_SYSTEM=GRAMMAR_PLUS_OWNER_PLUS_qD_EQUALS_3t")
    print("COLLAR_CONDITION=qA_zero_mod_3")
    print("SHORTEST_LIFT=SEPARATE_AFFINE_LATTICE_OPTIMIZATION")
    print("ANALYTIC_RANK=SEPARATE_DETERMINANTAL_GATE")
    print("ACTUAL_LITERAL_WINDOW_1_LEDGER=(40,18,232)")
    print("ACTUAL_DIRECT_B3_WINDOW_1_RANK=3")
    print("ACTUAL_DIRECT_B3_WINDOW_1_MAX_HEIGHT=108")
    print("ARBITRARY_WINDOW_THEOREM=False")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
