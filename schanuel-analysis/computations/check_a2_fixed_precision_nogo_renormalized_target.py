"""Checks the fixed-precision valuation-drift obstruction."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "A2-FIXED-PRECISION-NOGO-RENORMALIZED-VALUATION-TARGET.md"


def q_power(exponent: int, precision: int) -> int:
    return 0 if exponent >= precision else 1 << exponent


def first_zero_return(precision: int, valuation: int, drift: int) -> int:
    assert precision > valuation >= 0 and drift > 0
    return (precision - valuation + drift - 1) // drift


def main() -> None:
    for precision in range(2, 20):
        for valuation in range(precision):
            for drift in range(1, 5):
                cutoff = first_zero_return(precision, valuation, drift)
                assert q_power(valuation + cutoff * drift, precision) == 0
                if cutoff:
                    assert q_power(valuation + (cutoff - 1) * drift, precision) != 0

    assert first_zero_return(5, 4, 1) == 1
    assert q_power(4, 5) == 16
    assert q_power(5, 5) == 0

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "fixed-precision vanishing-time lemma                    PROVED",
        "precision-five residue-two instance                     PROVED",
        "all fixed precisions for the actual orbit                CONDITIONAL ON DRIFT",
        "RenormalizedBoundaryReturn interface                    DEFINED",
        "Masullo 940-page material                    EXCLUDED_FALSE_PROOF",
        "Schanuel                                             NOT CLAIMED",
    ):
        assert token in text

    print({
        "abstract_fixed_precision_nogo": "PASS",
        "precision5_rho2_first_zero_return": 1,
        "renormalized_boundary_return": "DEFINED_OPEN",
        "A2_FIXED_PRECISION_NOGO": "PASS",
    })


if __name__ == "__main__":
    main()
