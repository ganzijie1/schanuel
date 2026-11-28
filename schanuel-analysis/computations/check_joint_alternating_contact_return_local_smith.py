"""Exact checks for local Smith contact sharing and its obstructions."""

from __future__ import annotations

from itertools import combinations
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]


def polynomial_gcd(values: list[sp.Expr], variable: sp.Symbol) -> sp.Expr:
    nonzero = [sp.Poly(v, variable) for v in values if v != 0]
    assert nonzero
    answer = nonzero[0]
    for value in nonzero[1:]:
        answer = sp.gcd(answer, value)
    return sp.monic(answer).as_expr()


def maximal_minors(matrix: sp.Matrix, row_count: int) -> list[sp.Expr]:
    assert matrix.rows == row_count
    return [
        sp.expand(matrix[:, cols].det())
        for cols in combinations(range(matrix.cols), row_count)
    ]


def shared_target_once_paid() -> None:
    T = sp.symbols("T")
    blocks = [sp.Matrix([[1, a], [0, T]]) for a in (0, 2, 5, 9)]
    joint = sp.Matrix.hstack(*blocks)
    minors = maximal_minors(joint, 2)
    assert polynomial_gcd(minors, T) == T
    assert joint.subs(T, 0).rank() == 1

    # The same blocks with private targets multiply their contact factors.
    direct = sp.diag(*blocks)
    assert sp.expand(direct.det() - T ** len(blocks)) == 0
    assert direct.subs(T, 0).rank() == len(blocks)
    assert direct.rows - direct.subs(T, 0).rank() == len(blocks)


def shared_operator_is_not_enough() -> None:
    T = sp.symbols("T")
    for rank in range(1, 7):
        scalar_shared = T * sp.eye(rank)
        assert sp.expand(scalar_shared.det() - T**rank) == 0
        assert scalar_shared.subs(T, 0).rank() == 0

        once_paid = sp.diag(*([1] * (rank - 1) + [T]))
        assert sp.expand(once_paid.det() - T) == 0
        assert once_paid.subs(T, 0).rank() == max(0, rank - 1)

    # Corank one does not control lifting depth.
    depth = 7
    deep = sp.diag(1, 1, T**depth)
    assert deep.subs(T, 0).rank() == 2
    assert sp.degree(deep.det(), T) == depth


def simultaneous_rank_selection() -> None:
    # S=Q^3, r=2.  Each contact map has rank two.  The displayed integral
    # plane has full image at both contacts, whereas coordinate choices can
    # fail at one of them.
    L1 = sp.Matrix([[1, 0, 0], [0, 1, 0]])
    L2 = sp.Matrix([[0, 1, 0], [0, 0, 1]])
    X = sp.Matrix([[1, 0], [0, 1], [1, 1]])
    assert L1.rank() == L2.rank() == 2
    assert X.rank() == 2
    assert (L1 * X).det() == 1
    assert (L2 * X).det() == -1

    bad = sp.Matrix([[1, 0], [0, 0], [0, 1]])
    assert bad.rank() == 2
    assert (L1 * bad).rank() == 1
    assert (L2 * bad).rank() == 1


def status_markers() -> None:
    text = (
        ROOT / "JOINT-ALTERNATING-CONTACT-RETURN-LOCAL-SMITH-AUDIT.md"
    ).read_text(encoding="utf-8")
    markers = (
        "LOCAL_SMITH_LENGTH_CRITERION:                    PROVED",
        "SHARED_TARGET_CORANK_ONE_ONCE_PAID_MECHANISM:    PROVED",
        "SHARED_CURVE_ALONE_SUFFICIENT:                   FALSE",
        "SHARED_SAMPLING_OPERATOR_ALONE_SUFFICIENT:       FALSE",
        "INDEPENDENT_AUXILIARY_POLYNOMIALS_SUFFICIENT:    FALSE",
        "ACTUAL_ROY_SHORT_SPACE_LOCAL_RANK:               OPEN",
        "JOINT_ALTERNATING_CONTACT_RETURN:                OPEN",
        "SCHANUEL_PROVED:                                 FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    shared_target_once_paid()
    shared_operator_is_not_enough()
    simultaneous_rank_selection()
    status_markers()
    print("PASS: joint alternating contact-return local Smith audit")


if __name__ == "__main__":
    main()
