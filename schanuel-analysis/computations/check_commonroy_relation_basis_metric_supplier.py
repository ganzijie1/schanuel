"""Low-memory exact audit for the Common--Roy relation-basis metric report."""

from fractions import Fraction
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "COMMONROY-RELATION-BASIS-METRIC-SUPPLIER-AUDIT.md"


def bidiagonal(d: int, m: int) -> sp.Matrix:
    u = sp.eye(d)
    for i in range(d - 1):
        u[i, i + 1] = m
    return u


def check_bidiagonal_family() -> None:
    for d in range(2, 9):
        for m in (2, 3, 7):
            u = bidiagonal(d, m)
            assert u.det() == 1
            inv = u.inv()
            assert inv[0, d - 1] == (-m) ** (d - 1)
            assert max(abs(int(x)) for x in inv) == m ** (d - 1)


def check_coordinate_section() -> None:
    # A coordinate section has orthonormal columns.  Divided-power row scaling
    # has diagonal entries >=1 and can only increase its Gram form.
    q = sp.zeros(8, 4)
    rows = (0, 2, 5, 7)
    for j, i in enumerate(rows):
        q[i, j] = 1
    d = sp.diag(1, 1, 2, 6, 24, 120, 720, 5040)
    assert q.T * q == sp.eye(4)
    gram = (d * q).T * (d * q)
    assert gram - sp.eye(4) == sp.diag(0, 3, 14399, 25401599)


def check_epsilon_budget() -> None:
    # The bidiagonal accumulation exponent 1+2e is strictly above Roy's
    # u=1+3e/8 for every positive epsilon.
    for eps in (Fraction(1, 100), Fraction(1, 10), Fraction(1, 4)):
        assert eps < Fraction(8, 29)
        assert 1 + 2 * eps > 1 + Fraction(3, 8) * eps


def check_report_anchors() -> None:
    text = REPORT.read_text(encoding="utf-8")
    anchors = (
        "GENERIC_INTEGER_DETERMINANT_BOUND                 = PROVED, RANK-MULTIPLICATIVE",
        "SATURATION_SMITH_PRIMITIVE_EXTERIOR_MAX_TYPE      = FALSE IN GENERAL",
        "MONIC_STANDARD_MONOMIAL_RELATION_SECTION          = rho_Q=0",
        "ACTUAL_ARBITRARY_PRIME_Q_N^dp_MATRIX              = NOT EMITTED",
        "EPSILON_TRACK_MAX_TYPE_RELATION_METRIC             = OPEN",
        "COMMONROY_GATE_I                                  = OPEN",
        "SCHANUEL                                           = NOT CLAIMED",
        "RB2  an explicit integral matrix Q_N with row and column labels",
    )
    for anchor in anchors:
        assert anchor in text, anchor


if __name__ == "__main__":
    check_bidiagonal_family()
    check_coordinate_section()
    check_epsilon_budget()
    check_report_anchors()
    print("COMMONROY_RELATION_BASIS_METRIC_SUPPLIER=PASS")
