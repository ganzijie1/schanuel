#!/usr/bin/env python3
"""Exact linear-algebra checks for prescribed-label exterior survival."""

from __future__ import annotations

from itertools import combinations

import sympy as sp


def intersection_dimension(X: sp.Matrix, Y: sp.Matrix) -> int:
    """Dimension of the intersection of the column spaces of X and Y."""
    return X.rank() + Y.rank() - X.row_join(Y).rank()


def annihilator_columns(S: sp.Matrix) -> sp.Matrix:
    """Column basis for Ann(im S), using the standard dual coordinates."""
    basis = S.T.nullspace()
    return sp.Matrix.hstack(*basis) if basis else sp.zeros(S.rows, 0)


def restriction_defect(A: sp.Matrix, S: sp.Matrix) -> int:
    return intersection_dimension(A.T, annihilator_columns(S))


def rado_hall(groups: list[sp.Matrix]) -> bool:
    """Rado condition for one independent output selected from each group."""
    m = len(groups)
    for size in range(1, m + 1):
        for inds in combinations(range(m), size):
            joined = sp.Matrix.hstack(*(groups[i] for i in inds))
            if joined.rank() < size:
                return False
    return True


def self_check() -> None:
    # Exact dual identity rank(A|S)=rank(A)-dim(row(A) intersect Ann(S)).
    A = sp.Matrix([[1, 2, 0, 1, 0], [0, 1, 1, 0, 1]])
    S = sp.Matrix([
        [1, 0, 0],
        [0, 1, 0],
        [1, 1, 0],
        [0, 0, 1],
        [1, 0, 1],
    ])
    assert (A * S).rank() == A.rank() - restriction_defect(A, S)

    # Sharp dimension counterexample.  The full endpoint is the identity and
    # an adaptive pair of rows survives, but the prescribed first two rows do
    # not see the codimension-three short space at all.
    T = sp.eye(8)
    short = sp.Matrix.hstack(*[sp.eye(8).col(i) for i in range(3, 8)])
    fixed = T[[0, 1], :]
    adaptive = T[[3, 4], :]
    assert fixed.rank() == 2
    assert (fixed * short).rank() == 0
    assert (adaptive * short).rank() == 2
    assert (T * short).rank() == 5

    # A polynomial unipotent theta orbit can cross the bad Schubert locus.
    t = sp.symbols("t")
    source = sp.Matrix.hstack(sp.eye(4).col(2), sp.eye(4).col(3))
    rows = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
    theta = sp.eye(4)
    theta[0, 2] = 1
    theta[1, 3] = t
    minor = sp.factor((rows * theta * source).det())
    assert minor == t
    assert (rows * theta.subs(t, 0) * source).rank() == 1
    assert (rows * theta.subs(t, 1) * source).rank() == 2

    # Merely adding levels does nothing when the orbit stays in the bad locus.
    theta_bad = sp.eye(4)
    theta_bad[2, 3] = t
    assert rows * theta_bad * source == sp.zeros(2, 2)

    # Several rank-one layers can span all prescribed rows, or remain aligned.
    aligned = [sp.Matrix([[1], [0], [0]]) for _ in range(3)]
    transverse = [sp.eye(3).col(i) for i in range(3)]
    assert sp.Matrix.hstack(*aligned).rank() == 1
    assert sp.Matrix.hstack(*transverse).rank() == 3
    assert not rado_hall(aligned)
    assert rado_hall(transverse)

    # High individual ranks and many layers still fail if every image is the
    # same prescribed-row hyperplane.
    hyperplane = sp.Matrix([[1, 0], [0, 1], [0, 0]])
    repeated = [hyperplane for _ in range(6)]
    assert all(block.rank() == 2 for block in repeated)
    assert sp.Matrix.hstack(*repeated).rank() == 2


def scan() -> None:
    print("prescribed-row survival checks")
    print("dual rank identity: PASS")
    print("large-short-space fixed-row counterexample: PASS")
    print("polynomial theta minor det=t: PASS")
    print("theta orbit trapped in bad locus: PASS")
    print("Rado-Hall aligned/transverse layer tests: PASS")
    print("repeated rank-(r-1) layers do not make rank r: PASS")


if __name__ == "__main__":
    self_check()
    scan()
