#!/usr/bin/env python3
"""Exact Schur-complement checks for the corrected unsplit G-cone."""

from __future__ import annotations

import math
from fractions import Fraction

import sympy as sp

from check_t4_h3_unsplit_curve_krylov_mapping_cone import (
    U, V, coefficient_matrix, cone_relations, dense_polynomial,
    det_divisor, independent_rows, lattice_data, monomial, multiplier_grid,
    q_grid, reduce_curve,
)


def log_fraction(q: Fraction) -> float:
    return math.log(q.numerator) - math.log(q.denominator)


def entry_matrix(polys, mons):
    data = [monomial(p) for p in polys]
    return sp.Matrix([[d.get(mon, 0) for d in data] for mon in mons])


def decomposition(P, M: int, K: int, E: int):
    raw = [sp.expand(h * q) for h in multiplier_grid(E) for q in q_grid(P, M, K)]
    rel = cone_relations(raw)
    reduced = [reduce_curve(p) for p in raw]

    high = sorted({mon for p in raw for mon in monomial(p) if mon[1] >= 2})
    low = sorted(
        {mon for p in raw + rel + reduced for mon in monomial(p) if mon[1] < 2},
        key=lambda t: (sum(t), t),
    )
    XL = entry_matrix(raw, low)
    XH = entry_matrix(raw, high)
    RL0 = entry_matrix(rel, low)
    RH = entry_matrix(rel, high)
    # Local monomial multiples of G have a unitriangular high block.  The
    # integral unimodular relation-column preconditioner RH^{-1} replaces
    # them by the canonical graph basis (R_L; I_H).
    assert abs(int(RH.det())) == 1
    RHinv = RH.inv()
    assert all(x.q == 1 for x in RHinv)
    RL = RL0 * RHinv
    Q = XL - RL * XH
    assert Q == entry_matrix(reduced, low)
    return Q, XH, RL


def row_sets(Q, low):
    c = low.index((0, 0))
    nonconstant = [i for i in range(Q.rows) if i != c]
    B0 = Q[nonconstant, :]
    piv = list(B0.T.rref()[1])
    Bidx = [nonconstant[i] for i in piv]
    A0 = Q[Bidx + [c], :]
    assert A0.rank() == len(Bidx) + 1
    return Bidx, Bidx + [c]


def audit(P, M: int, K: int, E: int):
    raw = [sp.expand(h * q) for h in multiplier_grid(E) for q in q_grid(P, M, K)]
    rel = cone_relations(raw)
    reduced = [reduce_curve(p) for p in raw]
    high = sorted({mon for p in raw for mon in monomial(p) if mon[1] >= 2})
    low = sorted(
        {mon for p in raw + rel + reduced for mon in monomial(p) if mon[1] < 2},
        key=lambda t: (sum(t), t),
    )
    Q, XH, RL = decomposition(P, M, K, E)
    Bidx, Aidx = row_sets(Q, low)
    D = sp.eye(XH.rows) + XH * XH.T
    W = (sp.eye(XH.cols) + XH.T * XH).inv()

    results = {}
    for name, idx in (("B", Bidx), ("A", Aidx)):
        Qs = Q[idx, :]
        XL = Q + RL * XH
        Cs = XL[idx, :].row_join(RL[idx, :]).col_join(
            XH.row_join(sp.eye(XH.rows))
        )
        lhs = sp.factor((Cs * Cs.T).det())
        rhs = sp.factor(D.det() * (Qs * W * Qs.T).det())
        assert lhs == rhs
        results[name] = (Cs, Qs, lhs)

    CB, QB, _ = results["B"]
    CA, QA, _ = results["A"]
    assert Fraction(det_divisor(CA), det_divisor(CB)) == Fraction(
        det_divisor(QA), det_divisor(QB)
    )

    cone_sq = Fraction(int((CB * CB.T).det()), int((CA * CA.T).det())) * Fraction(
        det_divisor(CA) ** 2, det_divisor(CB) ** 2
    )
    intrinsic_sq = Fraction(int((QB * QB.T).det()), int((QA * QA.T).det())) * Fraction(
        det_divisor(QA) ** 2, det_divisor(QB) ** 2
    )
    penalty_sq = cone_sq / intrinsic_sq
    frob_xh_sq = sum(int(x) ** 2 for x in XH)
    assert penalty_sq >= 1
    assert penalty_sq <= 1 + frob_xh_sq

    # Duplicating the primitive relation block N times is an integer-only
    # realization of relation weight N; it preserves the generated lattice.
    N = 16
    weighted = {}
    for name, idx in (("B", Bidx), ("A", Aidx)):
        XL = Q + RL * XH
        top = XL[idx, :].row_join(sp.Matrix.hstack(*([RL[idx, :]] * N)))
        bottom = XH.row_join(sp.Matrix.hstack(*([sp.eye(XH.rows)] * N)))
        CN = top.col_join(bottom)
        Qs = Q[idx, :]
        WN = N * (N * sp.eye(XH.cols) + XH.T * XH).inv()
        assert sp.factor((CN * CN.T).det()) == sp.factor(
            (N * sp.eye(XH.rows) + XH * XH.T).det()
            * (Qs * WN * Qs.T).det()
        )
        weighted[name] = CN
    CBN, CAN = weighted["B"], weighted["A"]
    cone_n_sq = Fraction(int((CBN * CBN.T).det()), int((CAN * CAN.T).det())) * Fraction(
        det_divisor(CAN) ** 2, det_divisor(CBN) ** 2
    )
    penalty_n_sq = cone_n_sq / intrinsic_sq
    assert penalty_n_sq >= 1
    assert penalty_n_sq <= Fraction(N + frob_xh_sq, N)

    # Evaluation lift e=(e_L,-R_L^t e_L) has squared norm e_L^t M e_L.
    # The uniform exact upper bound uses lambda_max(M)<=1+||R_L||_F^2.
    frob_rl_sq = sum(int(x) ** 2 for x in RL)
    return penalty_sq, penalty_n_sq, 1 + frob_xh_sq, 1 + frob_rl_sq


def main():
    print("A B M K E | log penalty N=1/N=16 | XH upper N=1 | evaluation-lift upper")
    for params in [
        (1, 1, 1, 2, 0),
        (1, 1, 1, 3, 0),
        (2, 1, 1, 2, 0),
        (2, 1, 1, 3, 0),
        (2, 2, 1, 3, 0),
        (3, 1, 1, 3, 0),
    ]:
        A, B, M, K, E = params
        penalty_sq, penalty_n_sq, xh_bound, rl_bound = audit(dense_polynomial(A, B), M, K, E)
        print(
            *params, "|",
            f"{0.5 * log_fraction(penalty_sq):.8f}/{0.5 * log_fraction(penalty_n_sq):.8f}", "|",
            f"{0.5 * math.log(xh_bound):.8f}", "|",
            f"{0.5 * math.log(rl_bound):.8f}",
        )


if __name__ == "__main__":
    main()
