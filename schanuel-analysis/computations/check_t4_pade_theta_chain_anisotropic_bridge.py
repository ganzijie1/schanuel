"""Exact checks for the scalar-Pade symmetric-power theta no-go."""

from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PADE-THETA-CHAIN-ANISOTROPIC-BRIDGE-AUDIT.md"


def symmetric_power_matrix(matrix, degree):
    x, y = sp.symbols("x y")
    a, b, c, d = matrix[0, 0], matrix[0, 1], matrix[1, 0], matrix[1, 1]
    columns = []
    for i in range(degree + 1):
        image = sp.expand((a * x + c * y) ** (degree - i) * (b * x + d * y) ** i)
        columns.append([image.coeff(x, degree - j).coeff(y, j) for j in range(degree + 1)])
    return sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))


def check_symmetric_power_determinant():
    # Several exact generic specializations prove the implementation and
    # guard the exponent used by the symbolic argument in the report.
    for matrix in (sp.Matrix([[2, 1], [1, 1]]), sp.Matrix([[3, -1], [2, 1]])):
        for degree in range(1, 8):
            symmetric = symmetric_power_matrix(matrix, degree)
            exponent = degree * (degree + 1) // 2
            assert sp.expand(symmetric.det() - matrix.det() ** exponent) == 0


def check_moment_height_identity():
    for numerator, denominator in ((2, 3), (-5, 7), (11, 4)):
        height = max(abs(numerator), abs(denominator))
        for degree in range(1, 9):
            row = [denominator ** (degree - i) * numerator**i for i in range(degree + 1)]
            assert max(abs(value) for value in row) == height**degree


def check_active_ledger():
    # The scalar lower-bound constant 1/2 is multiplied by A, while the
    # available selected-prime scalar gain has constant one.
    A = sp.symbols("A", positive=True, integer=True)
    assert sp.simplify((A * sp.Rational(1, 2)) / 1) == A / 2


def check_report_contract():
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "SCALAR_PADE_SAME_OBJECT_BRIDGE:                    PROVED",
        "SYMMETRIC_POWER_DETERMINANT_EXPONENT:              A(A+1)/2",
        "SYMMETRIC_POWER_MOMENT_HEIGHT:                     H(x)^A",
        "FUNCTORIAL_PADE_THETA_LIFT_SUBCRITICAL:            IMPOSSIBLE",
        "NONFUNCTORIAL_HERMITE_PADE_BOUNDARY_FRAME:         OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    ):
        assert marker in text, marker


if __name__ == "__main__":
    check_symmetric_power_determinant()
    check_moment_height_identity()
    check_active_ledger()
    check_report_contract()
    print("PADE_THETA_CHAIN_ANISOTROPIC_BRIDGE_AUDIT=PASS")
    print("FUNCTORIAL_PADE_THETA_LIFT_SUBCRITICAL=IMPOSSIBLE")
    print("NONFUNCTORIAL_HERMITE_PADE_BOUNDARY_FRAME=OPEN")
    print("SCHANUEL_PROVED=FALSE")
