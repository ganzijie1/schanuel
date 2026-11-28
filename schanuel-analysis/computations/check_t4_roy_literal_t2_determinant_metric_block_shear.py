#!/usr/bin/env python3
"""Low-memory exact checks for the Schur--Smith determinant metric audit."""

import sympy as sp


def schur(G: sp.Matrix, k: int) -> sp.Matrix:
    G00 = G[:k, :k]
    G0q = G[:k, k:]
    Gq0 = G[k:, :k]
    Gqq = G[k:, k:]
    return sp.simplify(Gqq - Gq0 * G00.inv() * G0q)


def main() -> None:
    # Positive Gram and a nontrivial flag-preserving block shear.
    G = sp.Matrix(
        [
            [6, 1, 1, 0],
            [1, 5, 0, 1],
            [1, 0, 4, 1],
            [0, 1, 1, 5],
        ]
    )
    A0 = sp.Matrix([[1, 2], [0, 1]])
    shear = sp.Matrix([[3, -2], [4, 1]])
    D = sp.Matrix([[2, 1], [1, 2]])
    U = A0.row_join(shear).col_join(sp.zeros(2).row_join(D))
    Gp = U.T * G * U
    S = schur(G, 2)
    Sp = schur(Gp, 2)
    assert Sp == D.T * S * D
    assert sp.det(Sp) == sp.det(D) ** 2 * sp.det(S)
    assert sp.det(Sp) / sp.det(D) ** 2 == sp.det(S)

    # Endpoint leverage is exactly covariant if map and Gram move together.
    P = sp.Matrix([[1, 0, 2, -1], [0, 1, 1, 1]])
    Pp = P * U
    lhs = sp.simplify(Pp * Gp.inv() * Pp.T)
    rhs = sp.simplify(P * G.inv() * P.T)
    assert lhs == rhs

    # Actual B=5 matrices from the emitted comparison audit.
    C = sp.Matrix([[1, 3], [1, 6]])
    Atop = sp.Matrix([[1, -1], [0, 1]])
    R = sp.Matrix(
        [
            [92870746128082648078624681843378474556399010528, -990880947720],
            [571769745001634505115864357772747310671123717, -6100475881],
        ]
    )
    B = sp.Matrix(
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
    assert R * Atop == B * C
    assert Atop.det() == 1
    assert C.det() == 3
    assert R.det() == 72
    assert B.det() == 24
    assert R.det() * Atop.det() == B.det() * C.det()

    # Determinant-line top invariance and bottom Smith--Gram once payment.
    Gtop = sp.Matrix([[7, 2], [2, 5]])
    Hbottom = sp.Matrix([[5, 1], [1, 3]])
    assert (Atop.T * Gtop * Atop).det() == Gtop.det()
    pulled_bottom = B.T * Hbottom * B
    assert pulled_bottom.det() == B.det() ** 2 * Hbottom.det()
    assert pulled_bottom.det() / (abs(B.det()) ** 2) == Hbottom.det()

    # The failure of flag preservation is genuine: a lower-left block can
    # change the old quotient Schur determinant by more than det(D)^2.
    U_bad = sp.Matrix(
        [
            [1, 0, 0, 0],
            [0, 1, 0, 0],
            [1, 0, 1, 0],
            [0, 0, 0, 1],
        ]
    )
    S_bad = schur(U_bad.T * G * U_bad, 2)
    assert S_bad != S

    print("T4_ROY_LITERAL_T2_DETERMINANT_METRIC_BLOCK_SHEAR=PASS")
    print("BLOCK_SCHUR_COVARIANCE=PASS")
    print("SCHUR_SMITH_ONCE_PAYMENT=PASS")
    print("BASED_ENDPOINT_GRAM_COVARIANCE=PASS")
    print("B5_ACTUAL_RA_EQ_BC_AND_DETERMINANTS=PASS")
    print("B5_NORMALIZED_BOTTOM_GRAM=PASS")
    print("GLOBAL_ROY_WEIGHTED_T2_METRIC_BRIDGE=OPEN")


if __name__ == "__main__":
    main()
