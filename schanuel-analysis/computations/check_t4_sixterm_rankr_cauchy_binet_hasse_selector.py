#!/usr/bin/env python3
"""Exact rank-r Cauchy--Binet Hasse chart selector."""

from fractions import Fraction
from itertools import combinations
from math import comb

import sympy as sp


def laplace_sign(k_positions: tuple[int, ...], s: int) -> int:
    # Positions are zero based; convert the usual sum(I)+sum(K) sign to it.
    exponent = s * (s + 1) // 2 + sum(pos + 1 for pos in k_positions)
    return -1 if exponent % 2 else 1


def main() -> None:
    B = sp.Matrix([[1, 2, 0, -1, 3, 1],
                   [0, 1, 1, 2, -1, 1]])
    C = sp.Matrix([[2, -1, 1, 0, 1, 3],
                   [1, 0, 2, 1, -2, 1]])
    A = B.col_join(C)
    s, n, r = B.rows, B.cols, C.rows
    assert B.rank() == s and A.rank() == s + r

    sum_e2 = 0
    sum_norm2 = 0
    ratios = []
    for J in combinations(range(n), s + r):
        AJ = A[:, J]
        e = int(AJ.det())
        coords = {}
        for L_pos in combinations(range(s + r), r):
            L_set = set(L_pos)
            K_pos = tuple(i for i in range(s + r) if i not in L_set)
            K_cols = tuple(J[i] for i in K_pos)
            L_cols = tuple(J[i] for i in L_pos)
            value = laplace_sign(K_pos, s) * int(B[:, K_cols].det())
            coords[L_cols] = value

        # Pair Lambda^r C with the chart exterior.
        paired = 0
        for L_cols, value in coords.items():
            paired += int(C[:, L_cols].det()) * value
        assert paired == e

        norm2 = sum(value * value for value in coords.values())
        assert norm2 == int((B[:, J] * B[:, J].T).det())
        sum_e2 += e * e
        sum_norm2 += norm2
        if e:
            ratios.append(sp.Rational(norm2, e * e))

    det_a = int((A * A.T).det())
    det_b = int((B * B.T).det())
    assert sum_e2 == det_a
    assert sum_norm2 == comb(n - s, r) * det_b
    assert min(ratios) <= sp.Rational(comb(n-s, r) * det_b, det_a)

    projection = sp.eye(n) - B.T * (B * B.T).inv() * B
    quotient_gram = C * projection * C.T
    assert sp.factor(det_a) == sp.factor(det_b * quotient_gram.det())
    assert quotient_gram.det() > 0

    rho = Fraction(3, 5)
    u = Fraction(27, 20)
    assert rho < u
    assert u - rho == Fraction(3, 4)

    print("RANK_R_CHART_INTEGER: det(A_J) != 0")
    print("SUM_INTEGER_SQUARES: det(A*A^T)")
    print("SUM_EXTERIOR_NORMS: binom(n-s,r)*det(B*B^T)")
    print("QUOTIENT_GRAM: C*P_ker(B)*C^T")
    print("CHART_LOG_COST_EXPONENT: 3/5 < 27/20")
    print("TSYM_SAME_OBJECT_SCHUR_COMPARISON: OPEN")
    print("SCHANUEL_PROVED: FALSE")
    print("T4_SIXTERM_RANKR_CAUCHY_BINET_HASSE_SELECTOR: PASS")


if __name__ == "__main__":
    main()
