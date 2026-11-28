"""Low-memory marker audit for the target-coset Gaussian literature report."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-TARGET-COSET-GAUSSIAN-LITERATURE-AUDIT.md"


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "FIXED_TARGET_THETA_RATIO_TO_CVP_INTERFACE:          PROVED",
        "SHORT_DUAL_PHASE_DISTRIBUTION_TO_THETA_LOWER_BOUND: NOT_FOUND_2023_TO_2026",
        "RANDOM_LATTICE_SMOOTH_COVERING_APPLIES_TO_A_S:      FALSE",
        "FINITE_QUOTIENT_MIN_ENTROPY_GIVES_ENDPOINT_MASS:    FALSE",
        "Theorem 4.19",
        "Theorem 1.7",
        "Theorem 4.5",
        "displayed statement in the current source has",
        "deterministic, distinguished-character non-cancellation theorem",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in required:
        assert marker in text, marker
    print("PASS: target-coset Gaussian literature audit markers")


if __name__ == "__main__":
    main()
