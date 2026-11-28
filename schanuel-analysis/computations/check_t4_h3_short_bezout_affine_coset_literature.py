"""Marker checks for the short-Bezout and affine-coset literature audit."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-SHORT-BEZOUT-AFFINE-COSET-LITERATURE-AUDIT.md"

MARKERS = (
    "SHORT_BEZOUT_GENERIC_O_S2_HEIGHT:                    NOT_FOUND",
    "BANASZCZYK_REDUCES_TO_DUAL_MINIMUM:                  EXACT_INTERFACE",
    "BOMBIERI_VAALER_PRESCRIBED_ENDPOINT:                 NOT_PROVIDED",
    "ARITHMETIC_NULLSTELLENSATZ_UNIT_ENDPOINT:             NO_DIRECT_GAIN",
    "VESELOV_AFFINE_BOUND:                                VALID_BUT_SUPERCRITICAL",
    "SMITH_MULTIPLIER_DESIGNATED_COLUMN:                  UNCONTROLLED",
    "NEW_STRUCTURED_MARKED_COSET_THEOREM:                 REQUIRED",
)

SOURCES = (
    "https://doi.org/10.1007/BF01445125",
    "https://arxiv.org/abs/0806.4966",
    "https://arxiv.org/abs/math/0409375",
    "https://arxiv.org/abs/1707.05941",
    "https://arxiv.org/abs/math/9911094",
    "https://arxiv.org/abs/2111.09949",
)


def main() -> None:
    text = REPORT.read_text(encoding="utf-8")
    assert all(marker in text for marker in MARKERS)
    assert all(source in text for source in SOURCES)
    assert len(SOURCES) == len(set(SOURCES)) == 6

    # Even polynomial-size normalized entries yield the generic Hadamard
    # exponent m log(s) with m=floor(s^2/2), which is not o(s^2).
    ratios = []
    for s in (16, 32, 64, 128):
        m = s * s // 2
        generic_log_bound = m * (s.bit_length() - 1)
        ratios.append(generic_log_bound / (s * s))
    assert ratios[-1] > ratios[0]

    print("T4_H3_SHORT_BEZOUT_AFFINE_COSET_LITERATURE=PASS")
    print("PRIMARY_SOURCES=6")
    print("GENERIC_O_S2_AFFINE_HEIGHT=NOT_FOUND")


if __name__ == "__main__":
    main()
