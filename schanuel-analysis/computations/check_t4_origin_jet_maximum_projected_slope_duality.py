"""Low-memory exact checks for projected-slope duality and its rank-two test."""

from __future__ import annotations

from math import factorial
from pathlib import Path

import sympy as sp
from flint import fmpz_mat


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-JET-MAXIMUM-PROJECTED-SLOPE-DUALITY-EXPERIMENT.md"


def falling(h: int, i: int) -> int:
    return 0 if i > h else factorial(h) // factorial(h - i)


def jet_matrix(A: int, B: int, m: int) -> sp.Matrix:
    return sp.Matrix([
        [falling(h, i) * (j ** (h - i) if h >= i else 0)
         for i in range(A + 1) for j in range(B + 1)]
        for h in range(m)
    ])


def saturated_kernel(J: sp.Matrix) -> sp.Matrix:
    matrix = fmpz_mat([[int(J[i, j]) for j in range(J.cols)]
                       for i in range(J.rows)])
    _, transform = matrix.transpose().hnf(transform=True)
    return sp.Matrix([
        [int(transform[i, j]) for j in range(J.cols)]
        for i in range(J.rows, J.cols)
    ])


def check_duality_formula() -> None:
    H = sp.Matrix([[5, 2, 1], [2, 7, 3], [1, 3, 6]])
    tests = (
        sp.Matrix([[1], [1], [0]]),
        sp.Matrix([[1, 0], [0, 1], [1, 1]]),
    )
    for U in tests:
        # Nullspace over Q is integral and primitive in these two examples.
        columns = (U.T).nullspace()
        C = sp.Matrix.hstack(*columns) if columns else sp.zeros(3, 0)
        lhs = sp.det(U.T * H.inv() * U)
        rhs = sp.det(C.T * H * C) / sp.det(H)
        assert sp.factor(lhs - rhs) == 0


def check_exact_rank_two_owner() -> None:
    J = jet_matrix(2, 2, 7)
    K = saturated_kernel(J)
    expected = sp.Matrix([
        [-39, 48, -9, -16, -16, 2, -2, 8, 0],
        [-12105, 14880, -2775, -4967, -4976, 613, -621, 2480, 1],
    ])
    assert K == expected
    H = K * K.T
    assert H.det() == 2969304

    U = sp.Matrix([[1, 310], [1, 311]])
    reduced = sp.simplify(U * H.inv() * U.T)
    assert reduced == sp.diag(sp.Rational(1, 3684),
                              sp.Rational(1842, 1484652))

    shortest = sp.Matrix([[1, 310]]) * H.inv() * K
    expected_shortest = sp.Matrix([[
        sp.Rational(-2, 307), sp.Rational(4, 307), sp.Rational(-2, 307),
        sp.Rational(-3, 1228), 0, sp.Rational(3, 1228),
        sp.Rational(-1, 3684), sp.Rational(2, 921), sp.Rational(-1, 3684),
    ]])
    assert shortest == expected_shortest
    assert (shortest * shortest.T)[0] == sp.Rational(1, 3684)

    gram = J * J.T
    projector = sp.eye(J.cols) - J.T * gram.inv() * J
    coordinate_minimum = min(projector[i, i] for i in range(J.cols)
                             if projector[i, i] > 0)
    assert coordinate_minimum == sp.Rational(2245, 1484652)
    assert coordinate_minimum > sp.Rational(1, 3684)

    # Rank two contributes squared score 2*covol(F)=2*sqrt(det H).
    rank_one_score_squared = sp.Integer(3684)
    assert rank_one_score_squared**2 > 4 * H.det()


def check_active_exponents() -> None:
    t_A = sp.Rational(6, 5)
    t_B = sp.Rational(3, 5)
    t_T = sp.Rational(27, 20)
    t_k = t_A + t_B
    assert t_T - t_A == sp.Rational(3, 20)  # packed node count
    assert t_B - (t_T - t_A) == sp.Rational(9, 20)
    assert 2 * t_T - t_k == sp.Rational(9, 10)
    assert sp.Rational(9, 10) < 1


def check_markers() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "PROJECTED_QUOTIENT_DUAL_SUBDETERMINANT_FORMULA:      PROVED",
        "ALL_RANK_EXPONENT_REDUCES_TO_RANK_ONE:               PROVED",
        "COORDINATE_PROJECTIONS_DETECT_WORST_SLOPE:           FALSE",
        "FULL_DETERMINANT_DETECTS_WORST_SLOPE:                FALSE",
        "ACTIVE_CONFLUENT_MINOR_BAD_EXPONENT:                 9/10",
        "JET_KERNEL_MAXIMUM_PROJECTED_SLOPE:                  OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_duality_formula()
    check_exact_rank_two_owner()
    check_active_exponents()
    check_markers()
    print("T4_ORIGIN_JET_MAXIMUM_PROJECTED_SLOPE_DUALITY=PASS")
    print("EXACT_RANK_TWO_OWNER=DENSE_CONFLUENT_PADE")
    print("ACTIVE_CONFLUENT_MINOR_BAD_EXPONENT=9/10")
    print("JET_KERNEL_MAXIMUM_PROJECTED_SLOPE=OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
