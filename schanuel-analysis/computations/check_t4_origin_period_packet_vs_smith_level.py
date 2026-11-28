"""Checks that imaginary period cells are not distinct Smith levels."""

import cmath
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-ORIGIN-PERIOD-PACKET-VERSUS-SMITH-LEVEL-AUDIT.md"


def exponential_parameters():
    for n in range(-20, 21):
        assert abs(cmath.exp(2j * cmath.pi * n) - 1) < 1e-12
        assert 3**n != 1 or n == 0


def one_return_polynomial():
    # P(Z,W)=p0(Z)+p1(Z)W+p2(Z)W^2; all period cells read P(Z,1).
    def p0(z):
        return 2 - 3 * z + z * z

    def p1(z):
        return -5 + 4 * z

    def p2(z):
        return 7 - z + 2 * z * z

    def p(z, w):
        return p0(z) + p1(z) * w + p2(z) * w * w

    def q(z):
        return p0(z) + p1(z) + p2(z)

    for n in range(-8, 9):
        z = 2j * cmath.pi * n
        assert abs(p(z, cmath.exp(z)) - q(z)) < 1e-8 * max(1, abs(q(z)))


def exponent_ledger():
    u = Fraction(27, 20)
    s1 = Fraction(33, 50)
    rho_limit = Fraction(3, 4)
    assert u + 2 * s1 == Fraction(267, 100)
    assert 2 * u == Fraction(270, 100)
    assert u + 2 * s1 < 2 * u
    # The tempting replacement would reverse the inequality, which is why
    # distinguishing the two notions of level is mathematically material.
    assert u + 2 * rho_limit > 2 * u


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "ORIGIN_PERIOD_PACKET_DISTINCT_EXPONENTIAL_LEVELS:    1",
        "ORIGIN_PERIOD_PACKET_SMITH_OWNER:                    R_1(K)",
        "REAL_GRID_DISTINCT_SMITH_OWNERS:                     R_(3^n)(K)",
        "REPLACE_s1_BY_3/4_IN_JOINT_SMITH_INDEX:              INVALID",
        "MULTILEVEL_SMITH_PIGEONHOLE_DEFICIT_3/100_REMOVED:   FALSE",
        "ImaginaryRealReturnCorrelation",
        "SCHANUEL_PROVED:                                      FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    exponential_parameters()
    one_return_polynomial()
    exponent_ledger()
    report_contract()
    print("PASS: imaginary period cells factor through one c=1 Smith owner")
