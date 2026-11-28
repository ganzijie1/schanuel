from fractions import Fraction
from math import gcd
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-R2-ANCHORED-JET-DETERMINANT-MODEL-METRIC-AUDIT.md"


def check_h3_character_low_memory():
    a, b, c, d = sp.symbols("a b c d")
    det_j = a * d - b * c
    sym2 = sp.Matrix(
        [
            [a**2, a * b, b**2],
            [2 * a * c, a * d + b * c, 2 * b * d],
            [c**2, c * d, d**2],
        ]
    )
    assert sp.factor(sym2.det()) == det_j**3
    assert sp.factor(det_j * sym2.det()) == det_j**4
    assert 1 * 1 * 1 * 2 * 1 * 2 == 4


def check_exponent_and_atom_ledgers():
    rank = Fraction(37, 15)
    roy = Fraction(17, 15)
    height = Fraction(15, 15)
    gain = rank + roy
    model_cost = rank + height
    margin = gain - model_cost

    assert gain == Fraction(54, 15)
    assert model_cost == Fraction(52, 15)
    assert margin == Fraction(2, 15)

    gamma_good = Fraction(1, 15)
    gamma_boundary = Fraction(2, 15)
    assert gain - gamma_good > model_cost
    assert gain - gamma_boundary == model_cost


def check_acyclic_metric_anomaly():
    m, v = sp.symbols("m v", positive=True)
    # det(exp(-v) I_m)=exp(-m v), so the logarithmic anomaly is m v.
    determinant = sp.exp(-m * v)
    anomaly = -sp.log(determinant)
    assert sp.simplify(anomaly) == m * v


def check_primitive_lattice_does_not_bound_evaluation():
    p, q = 5, 7
    assert gcd(p, q) == 1
    epsilon = sp.symbols("epsilon", nonzero=True)
    tau = sp.Rational(p, q) + epsilon
    value = sp.expand(p - q * tau)
    assert value == -q * epsilon
    # The coefficient vector remains primitive independently of epsilon.
    assert gcd(abs(p), abs(q)) == 1


def report_contract():
    text = REPORT.read_text(encoding="utf-8")
    required = [
        "FULL_DETERMINANT_ROY_GAIN_EXPONENT                    54/15",
        "FULL_DETERMINANT_MODEL_HEIGHT_EXPONENT                52/15",
        "MINIMUM_ATOM_WEIGHT_DECAY_EXPONENT                    GAMMA_LESS_THAN_2/15",
        "MODEL_COMPLEXITY_UNIFORMLY_BOUNDS_POINT_DEFECT         FALSE",
        "DECLARED_ROY_METRIC_ANOMALY_EXPONENT                  54/15",
        "AnchoredGreenDefectLemma",
        "ActualRoyJetDivisorSeparation(N,p):",
        "UNIVERSAL_POLYNOMIAL_POINT_TO_MODEL_BOUND              IMPOSSIBLE",
        "ANCHORED_JET_DETERMINANT_DESCENT                       OPEN",
        "SHARED_OWNER_DETERMINANT_FRAME                         OPEN",
        "SCHANUEL_PROVED                                        FALSE",
    ]
    for marker in required:
        assert marker in text, marker


if __name__ == "__main__":
    check_h3_character_low_memory()
    check_exponent_and_atom_ledgers()
    check_acyclic_metric_anomaly()
    check_primitive_lattice_does_not_bound_evaluation()
    report_contract()
    print("T4-R2 anchored jet determinant model-metric audit: PASS")
    print("DETERMINANT_GAIN=54/15")
    print("MODEL_HEIGHT=52/15")
    print("ATOM_DECAY_THRESHOLD=GAMMA_LT_2/15")
    print("DECLARED_ROY_METRIC_ANOMALY=54/15")
    print("ACTUAL_ROY_DIVISOR_SEPARATION=OPEN")
    print("SCHANUEL_PROVED=FALSE")
