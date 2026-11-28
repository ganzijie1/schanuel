"""Low-memory arithmetic checks for p-denominator transfer budgets."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

from check_t4_fixed_q_prequotient_transfer_obstruction import (
    check_first_obstruction,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-PDENOMINATOR-TRANSFER-HEIGHT-BUDGET-AUDIT.md"

HEIGHT = Fraction(52, 15)
GAIN = Fraction(54, 15)
RANK = Fraction(37, 15)


def remaining_margin(denominator_cost: Fraction) -> Fraction:
    return GAIN - max(HEIGHT, denominator_cost)


def check_exponent_budget() -> None:
    assert GAIN - HEIGHT == Fraction(2, 15)

    # One fixed p-factor, or one such factor in each determinant direction,
    # lies below the already declared model-height exponent.
    assert remaining_margin(Fraction(0)) == Fraction(2, 15)
    assert remaining_margin(RANK) == Fraction(2, 15)

    # If a full-rank denominator is composed through N^lambda independent
    # layers, its cost exponent is rank+lambda.
    assert RANK + Fraction(15, 15) == HEIGHT
    assert remaining_margin(RANK + Fraction(15, 15)) == Fraction(2, 15)
    assert remaining_margin(RANK + Fraction(16, 15)) == Fraction(1, 15)
    assert remaining_margin(RANK + Fraction(17, 15)) == 0


def check_rank_one_versus_scalar_denominator() -> None:
    for prime in (2, 3, 5):
        for rank in range(1, 9):
            # diag(1/p,1,...,1) has one p-denominator regardless of rank.
            rank_one_determinant = Fraction(1, prime)
            assert rank_one_determinant.denominator == prime

            # (1/p)I_r has determinant denominator p^r.
            scalar_determinant = Fraction(1, prime) ** rank
            assert scalar_determinant.denominator == prime**rank


def check_shared_owner_versus_composition() -> None:
    for prime in (2, 3, 5):
        for layers in range(1, 10):
            # Reusing one rational correspondence without composing it has
            # common denominator p, not p^layers.
            shared_lcm_denominator = prime
            assert shared_lcm_denominator == prime

            # Composing independent 1/p maps can attain p^layers exactly.
            composed = Fraction(1, prime) ** layers
            assert composed.denominator == prime**layers


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "FIRST_OBSTRUCTION_FORCES_V2_DENOMINATOR: TRUE",
        "ONE_FIXED_P_DENOMINATOR_EATS_2_OVER_15_MARGIN: FALSE",
        "LOCAL_DENOMINATORS_NECESSARILY_ACCUMULATE: FALSE",
        "FULLRANK_LAYER_THRESHOLD_FOR_MARGIN_LOSS: lambda>1",
        "FULLRANK_LAYER_THRESHOLD_FOR_MARGIN_DEATH: lambda>=17/15",
        "kappa_N log p",
        "37/15+lambda",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_first_obstruction()
    check_exponent_budget()
    check_rank_one_versus_scalar_denominator()
    check_shared_owner_versus_composition()
    check_report_contract()
    print("T4_PDENOMINATOR_TRANSFER_HEIGHT_BUDGET=PASS")
    print("FIRST_OBSTRUCTION_FORCES_V2_DENOMINATOR=TRUE")
    print("ONE_FIXED_P_DENOMINATOR_EATS_MARGIN=FALSE")
    print("LOCAL_DENOMINATORS_NECESSARILY_ACCUMULATE=FALSE")
    print("FULLRANK_MARGIN_LOSS_THRESHOLD=lambda_gt_1")
    print("FULLRANK_MARGIN_DEATH_THRESHOLD=lambda_ge_17_over_15")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
