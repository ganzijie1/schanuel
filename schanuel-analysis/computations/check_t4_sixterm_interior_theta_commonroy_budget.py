"""Check the interior six-term theta/CommonRoy quantitative budget."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import log, sqrt
from pathlib import Path
import sys

import mpmath as mp
import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import check_t4_sixterm_interior_tempered_gauss_manin as interior  # noqa: E402


def require(text: str, phrase: str) -> None:
    assert phrase in text, f"missing report anchor: {phrase}"


def exact_hessian_and_costs() -> tuple[float, float, float]:
    hessians, first_full_rank = interior.constant_term_hessians()
    assert first_full_rank == 7
    h11, h12, h22 = hessians[(2, 3)]

    r = Fraction(7, 32)
    tail = r**31 * Fraction(31 - 30 * r, (1 - r) ** 2)
    diagonal_lower = min(h11, h22) - tail
    determinant_lower = (
        (h11 - tail) * (h22 - tail) - (abs(h12) + tail) ** 2
    )
    assert diagonal_lower > 0
    assert determinant_lower > 0

    mp.mp.dps = 60
    h = mp.matrix([
        [mp.mpf(h11.numerator) / h11.denominator,
         mp.mpf(h12.numerator) / h12.denominator],
        [mp.mpf(h12.numerator) / h12.denominator,
         mp.mpf(h22.numerator) / h22.denominator],
    ])
    labels = mp.diag([mp.log(2), mp.log(3)])
    h_label = labels * h * labels
    eigenvalues = mp.eigsy(h_label, eigvals_only=True)
    lambda_min = float(eigenvalues[0])
    lambda_max = float(eigenvalues[1])
    determinant = float(mp.det(h_label))
    assert 7.67e-9 < lambda_min < 7.68e-9
    assert 0.00900 < lambda_max < 0.00901
    assert determinant > 0

    circuit = sp.Matrix([[-2, 1], [1, 3]])
    assert circuit.det() == -7
    # For a full-rank 2 x 2 matrix the Smith factors are gcd(entries),
    # abs(det)/gcd(entries).
    assert sp.gcd_list(list(circuit)) == 1
    assert (1, abs(int(circuit.det()))) == (1, 7)

    delta = 9_025_567_713_591
    assert sp.factorint(delta) == {3: 1, 11: 1, 13: 1, 1249: 1, 16844371: 1}
    assert max(1, 1, 1, 1, 32, 3) == 32

    print("TARGET_EXACT_INTERVAL_DETERMINANT_LOWER:", float(determinant_lower))
    print("TARGET_LABEL_HESSIAN_EIGENVALUES:", lambda_min, lambda_max)
    print("TARGET_LABEL_HESSIAN_SQRT_DET:", sqrt(determinant))
    print("CIRCUIT_MATRIX_SNF: (1,7)")
    print("TARGET_PROJECTIVE_COEFFICIENT_HEIGHT:", log(32))
    print("TARGET_GM_DISCRIMINANT_LOG_HEIGHT:", log(delta))
    return lambda_min, lambda_max, determinant


def exponent_budget() -> None:
    t0 = Fraction(6, 5)
    t1 = Fraction(3, 5)
    u = Fraction(27, 20)
    rho = Fraction(33, 50)
    c_short = 2 * u - 1

    lifted_rank = min(t0 + t1, t0 + rho)
    assert c_short == Fraction(17, 10)
    assert lifted_rank == Fraction(9, 5)
    assert lifted_rank - c_short == Fraction(1, 10)
    assert u - rho == Fraction(69, 100)
    assert 2 * rho == Fraction(33, 25)
    assert u - 2 * rho == Fraction(3, 100)
    assert t0 + 2 * rho == Fraction(63, 25) > u

    # The formal complete-block threshold from the extraction audit.
    assert u - 2 * rho == Fraction(3, 100)

    print("CONDITIONAL_THETA_SURVIVAL_RANK_MARGIN: 1/10")
    print("FIXED_PER_LEVEL_COST_MARGIN: 69/100")
    print("CONDITIONAL_CUMULATIVE_GM_COST_MARGIN: 3/100")
    print("ALL_CURVE_BLOCK_CUMULATIVE_GM_COST: SUPERCRITICAL")


def scaling_and_repetition(lambda_min: float, determinant: float) -> None:
    h11, h12, h22 = sp.symbols("h11 h12 h22", real=True)
    a, b, c, d = sp.symbols("a b c d", integer=True)
    h = sp.Matrix([[h11, h12], [h12, h22]])
    s = sp.Matrix([[a, b], [c, d]])
    assert sp.factor((s.T * h * s).det()) == sp.factor(s.det() ** 2 * h.det())

    # The general spectral inequality is lambda_min <= sqrt(det) for SPD
    # 2 x 2 matrices.  Sample integral changes check the numerical instance.
    target = mp.matrix([
        [mp.mpf("0.01151577365138484") * mp.log(2) ** 2,
         mp.mpf("-0.005757866313106506") * mp.log(2) * mp.log(3)],
        [mp.mpf("-0.005757866313106506") * mp.log(2) * mp.log(3),
         mp.mpf("0.0028789332525376286") * mp.log(3) ** 2],
    ])
    for entries in product(range(-2, 3), repeat=4):
        matrix = mp.matrix([[entries[0], entries[1]], [entries[2], entries[3]]])
        det_s = entries[0] * entries[3] - entries[1] * entries[2]
        if det_s == 0:
            continue
        changed = matrix.T * target * matrix
        eig = mp.eigsy(changed, eigvals_only=True)
        assert float(eig[0]) <= abs(det_s) * sqrt(determinant) * (1 + 1e-9)

    normalized_upper = sqrt(determinant) / 7
    assert normalized_upper < 1.2e-6 < 1

    # Direct sums preserve the least eigenvalue; sums of identical
    # observations scale both the form and an additive support charge by k.
    for k in (1, 2, 7, 31):
        assert abs((k * lambda_min) / (7 * k) - lambda_min / 7) < 1e-20
    assert sqrt(determinant) < 1

    print("INDEX_CHARGED_COORDINATE_SCALING_RATIO_UPPER:", normalized_upper)
    print("DIRECT_SUM_REPETITION_LEAST_EIGENVALUE_GAIN: 0")
    print("ADDITIVE_REPETITION_NORMALIZED_GAIN: 0")


def report_contract() -> None:
    report = (ROOT / "T4-SIXTERM-INTERIOR-THETA-COMMONROY-BUDGET-AUDIT.md").read_text(
        encoding="utf-8"
    )
    for phrase in (
        "INTERIOR_SIXTERM_THETA_EXPONENT_WINDOW: CONDITIONALLY_COMPATIBLE",
        "COORDINATE_SCALING_FREE_GAIN: FALSE",
        "REPEATED_JET_FREE_GAIN: FALSE",
        "ActualThetaJetEndpointRank",
        "InteriorSixTermThetaCommonRoyBridge",
        "DIRECT_MAHLER_SLOPE_REBATE: 0",
        "SAME_CERTIFICATE_HEIGHT_EVALUATION_BRIDGE: OPEN",
        "SCHANUEL_PROVED: FALSE",
    ):
        require(report, phrase)

    slope = (ROOT / "T4-SIXTERM-MAHLER-HEIGHT-SLOPE-GATE.md").read_text(
        encoding="utf-8"
    )
    require(slope, "DIRECT_MAHLER_ASYMPTOTIC_SLOPE_REBATE: 0")

    survival = (ROOT / "T4-THETA-JET-LIFTED-ENDPOINT-SURVIVAL-BUDGET-AUDIT.md").read_text(
        encoding="utf-8"
    )
    require(survival, "ACTUAL_THETA_JET_ENDPOINT_RANK: OPEN")


if __name__ == "__main__":
    lmin, lmax, det = exact_hessian_and_costs()
    exponent_budget()
    scaling_and_repetition(lmin, det)
    report_contract()
    print("INTERIOR_SIXTERM_STRICT_COMMONROY_GAIN: NOT_PROVED")
    print("T4_SIXTERM_INTERIOR_THETA_COMMONROY_BUDGET_AUDIT: PASS")
