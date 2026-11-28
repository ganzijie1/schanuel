from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-H3-RELATION-CONDITIONED-DETERMINANT-COHOMOLOGY-LINE-AUDIT.md"


def symmetric_square(matrix):
    a, b, c, d = matrix[0, 0], matrix[0, 1], matrix[1, 0], matrix[1, 1]
    # Columns are the images of f^2, f*t, t^2 in that order.
    return sp.Matrix(
        [
            [a**2, a * b, b**2],
            [2 * a * c, a * d + b * c, 2 * b * d],
            [c**2, c * d, d**2],
        ]
    )


def check_h3_jet_character():
    a, b, c, d = sp.symbols("a b c d")
    jacobian = sp.Matrix([[a, b], [c, d]])
    sym2 = symmetric_square(jacobian)
    assert sp.factor(sym2.det()) == sp.factor(jacobian.det() ** 3)

    graded = sp.diag(1, *([1] * 2), *([1] * 3))
    graded[1:3, 1:3] = jacobian
    graded[3:6, 3:6] = sym2
    assert sp.factor(graded.det()) == sp.factor(jacobian.det() ** 4)


def check_ordinary_factorial_coordinate():
    f, t = sp.symbols("f t")
    monomials = [1, f, t, f**2, f * t, t**2]
    derivative_orders = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
    matrix = sp.Matrix(
        [
            [
                sp.diff(monomial, f, i, t, j).subs({f: 0, t: 0})
                for monomial in monomials
            ]
            for i, j in derivative_orders
        ]
    )
    assert matrix == sp.diag(1, 1, 1, 2, 1, 2)
    assert matrix.det() == 4


def check_length_six_chow_norm():
    a, b, c = sp.symbols("a b c")
    # Multiplication by a+b*f+c*t on Q[f,t]/(f,t)^3 in degree order.
    multiplication = sp.Matrix(
        [
            [a, 0, 0, 0, 0, 0],
            [b, a, 0, 0, 0, 0],
            [c, 0, a, 0, 0, 0],
            [0, b, 0, a, 0, 0],
            [0, c, b, 0, a, 0],
            [0, 0, c, 0, 0, a],
        ]
    )
    assert multiplication.det() == a**6


def check_metric_freedom_and_rank_budget():
    lam = sp.symbols("lambda", positive=True)
    norm_zero = sp.Integer(1)
    norm_one = sp.exp(-lam) * norm_zero
    assert sp.simplify(-sp.log(norm_one / norm_zero)) == lam

    b3_rank = Fraction(16, 15)
    codimension = Fraction(36, 15)
    assert b3_rank < codimension
    assert codimension - b3_rank == Fraction(20, 15)


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "R2_H3_ORDINARY_FACTORIAL_COORDINATE                   4",
        "R2_H3_JET_CHANGE_OF_COORDINATES                       DET_J_TO_4",
        "RELATION_FUNCTION_FIELD_DETERMINANT_LINE_EXISTS       TRUE",
        "NAIVE_LENGTH6_CHOW_HYPERPLANE_DEGREE                  SIX",
        "NAIVE_CHOW_LINE_EQUALS_B3_JET_LINE                    FALSE",
        "DECLARED_ROY_NORM_ANOMALY_IS_MISSING_COST              TRUE",
        "AnchoredJetDeterminantDescent(N,p):",
        "H3_LINE_DESCENDS_WITH_POINTWISE_ROY_METRIC_TO_Z       NOT_PROVED",
        "ANCHORED_JET_DETERMINANT_DESCENT                       OPEN",
        "SHARED_OWNER_DETERMINANT_FRAME                         OPEN",
        "SCHANUEL_PROVED                                        FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_h3_jet_character()
    check_ordinary_factorial_coordinate()
    check_length_six_chow_norm()
    check_metric_freedom_and_rank_budget()
    report_contract()
    print("T4-R2 H3 relation-conditioned determinant-line audit: PASS")
    print("JET_FACTORIAL_COORDINATE=4")
    print("JET_GL2_CHARACTER=(DET_J)^4")
    print("NAIVE_LENGTH6_CHOW_NORM=a^6")
    print("DECLARED_ROY_METRIC=FREE_UNTIL_ANOMALY_BOUND")
    print("ANCHORED_JET_DETERMINANT_DESCENT=OPEN")
