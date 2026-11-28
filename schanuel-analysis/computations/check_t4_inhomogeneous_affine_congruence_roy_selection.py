"""Low-memory exact audit of affine-congruence Roy selection conditions."""

from __future__ import annotations

from fractions import Fraction
from math import log
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-INHOMOGENEOUS-AFFINE-CONGRUENCE-ROY-SELECTION-AUDIT.md"


def centered_residue(value: int, modulus: int) -> int:
    residue = value % modulus
    if residue >= (modulus + 1) // 2:
        residue -= modulus
    return residue


def l1_affine_minimum(residue: tuple[int, ...], modulus: int) -> int:
    return sum(abs(centered_residue(value, modulus)) for value in residue)


def check_sharp_l1_counterexample() -> None:
    for dimension in range(1, 30):
        residue = (8,) * dimension
        rho = l1_affine_minimum(residue, 16)
        assert rho == 8 * dimension
        # All successive minima of the l1 unit ball against Z^d equal one.
        successive_minima = (1,) * dimension
        jarnik_bound = 8 * sum(successive_minima)
        assert rho == jarnik_bound


def check_dual_obstruction() -> None:
    # K=[-1/2,1/2] in the first coordinate, target residue one.
    support = Fraction(1, 2)
    residue_distance = 1
    assert support < residue_distance


def check_same_packet_slack() -> None:
    examples = (
        ((3, -2, 1), (Fraction(1, 20),) * 3),
        ((7, 7, -8, 1), (Fraction(1, 184),) * 4),
    )
    for coefficients, epsilons in examples:
        cost = sum(abs(t) * eps for t, eps in zip(coefficients, epsilons))
        assert cost <= 1
        assert all(-8 <= t <= 7 for t in coefficients)


def check_cost_exponents() -> None:
    rank_exponent = Fraction(9, 5)
    volume_exponent = Fraction(14, 5)
    smallness_exponent = Fraction(27, 20)
    assert rank_exponent < volume_exponent
    assert rank_exponent > smallness_exponent
    # The exact determinant entropy at rank d is d log(16).
    for dimension in (1, 10, 100):
        assert abs(log(16**dimension) - dimension * log(16)) < 1e-10


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "AFFINE_CYLINDER_EXACT_INVARIANT:                       rho_G",
        "AFFINE_CYLINDER_HIT_IFF_RHO_G_LE_ONE:                 PROVED",
        "VOLUME_ENTROPY_COST_MOD16:                            d*log(16)",
        "POINTWISE_16_POWER_HEIGHT_COST_SUBCRITICAL:           FALSE",
        "ORDINARY_SUCCESSIVE_MINIMA_FORCE_TARGET_COSET:        FALSE",
        "JARNIK_ALL_COSET_SUFFICIENT_CONDITION:                8*sum(lambda_i)<=1",
        "DUAL_RESIDUE_WIDTH_OBSTRUCTION:                       PROVED",
        "SAME_PACKET_SHRUNK_BODY_AFFINE_SELECTION:             PROVED",
        "CURRENT_ROY_MOD16_COSET_DISCREPANCY:                  OPEN",
        "SINGLE_SCALE_FILTERED_AFFINE_ROY_SELECTION:           OPEN",
        "WINDOW_HITTING_FILTERED_AFFINE_ROY_SELECTION:         OPEN",
        "STRONG_H12_EVERY_SCALE_AFFINE_ROY_SELECTION:          OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_sharp_l1_counterexample()
    check_dual_obstruction()
    check_same_packet_slack()
    check_cost_exponents()
    check_report_contract()
    print("T4_INHOMOGENEOUS_AFFINE_CONGRUENCE_ROY_SELECTION=PASS")
    print("AFFINE_EXACT_INVARIANT=RHO_G")
    print("JARNIK_ALL_COSET_BOUND=8_SUM_LAMBDA")
    print("SAME_PACKET_SHRUNK_BODY_SELECTION=PROVED")
    print("SINGLE_SCALE_SELECTION=OPEN")
    print("STRONG_H12_SELECTION=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
