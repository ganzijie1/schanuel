"""Exact checks for the T2--T4 labelled contraction height lemma.

This checks the finite perturbation formula in a two-term model, the local
forward-closed block template, and the fact that support/nilpotence alone do
not bound coefficient height.  It does not manufacture the missing actual
relation-lift stencil.
"""

from __future__ import annotations

from math import log

import sympy as sp


def norm1(matrix: sp.Matrix) -> int:
    return max(
        (sum(abs(int(matrix[i, j])) for i in range(matrix.rows))
         for j in range(matrix.cols)),
        default=0,
    )


def lowering(depth: int, scale: int) -> sp.Matrix:
    """One-step labelled lowering: grade j maps only to grade j+1."""
    delta = sp.zeros(depth)
    for j in range(depth - 1):
        delta[j + 1, j] = scale * (j + 1)
    return delta


def labelled_homotopy(depth: int, denominator: int, scale: int):
    h0 = sp.eye(depth)
    d0 = denominator * sp.eye(depth)
    delta = lowering(depth, scale)
    differential = d0 + delta

    H = sp.zeros(depth)
    power = sp.eye(depth)
    for r in range(depth):
        H += (-1) ** r * denominator ** (depth - 1 - r) * h0 * power
        power = power * delta * h0

    assert delta ** depth == sp.zeros(depth)
    assert differential * H == denominator ** depth * sp.eye(depth)
    assert H * differential == denominator ** depth * sp.eye(depth)

    upper = sum(
        denominator ** (depth - 1 - r)
        * norm1(h0) ** (r + 1)
        * norm1(delta) ** r
        for r in range(depth)
    )
    assert norm1(H) <= upper
    log_upper = log(depth + 1) + depth * (
        log(denominator + 1) + log(1 + norm1(h0)) + log(1 + norm1(delta))
    )
    assert log(1 + norm1(H)) <= log_upper
    return differential, delta, H


def forward_closed_template() -> None:
    # Labels 0,1 are raw; labels 2,3,4 are the forward-closed endpoint.
    d = sp.Matrix(
        [
            [2, 0, 3, 0, 0],
            [1, 2, 0, 5, 0],
            [0, 0, 2, 0, 0],
            [0, 0, 7, 2, 0],
            [0, 0, 0, 11, 2],
        ]
    )
    P = d[:2, :2]
    C = d[:2, 2:]
    lower_left = d[2:, :2]
    R = d[2:, 2:]
    assert lower_left == sp.zeros(3, 2)
    assert d == P.row_join(C).col_join(lower_left.row_join(R))
    assert C != sp.zeros(2, 3)


def unrestricted_arrow_counterfamily() -> None:
    depth = 5
    small = lowering(depth, depth**2)
    huge_coefficient = 2 ** (2**depth)
    huge = lowering(depth, huge_coefficient)
    # Identical labelled support and nilpotence depth.
    support_small = small.applyfunc(lambda x: int(x != 0))
    support_huge = huge.applyfunc(lambda x: int(x != 0))
    assert support_small == support_huge
    assert small**depth == sp.zeros(depth)
    assert huge**depth == sp.zeros(depth)
    # But support alone permits coefficient height far beyond log-polynomial.
    assert log(1 + norm1(huge)) > depth * log(depth + 2)


def main() -> None:
    for depth in range(2, 9):
        for denominator in (2, 3, 5):
            for scale in (1, depth, depth**2 + 1):
                labelled_homotopy(depth, denominator, scale)
    forward_closed_template()
    unrestricted_arrow_counterfamily()
    print("labelled finite perturbation identity: PASS")
    print("polynomial 1-norm estimate: PASS")
    print("forward-closed R/C block emission: PASS")
    print("support-only height implication: FALSE (counterfamily verified)")
    print("actual relation-lift stencil emitted: FALSE")


if __name__ == "__main__":
    main()
