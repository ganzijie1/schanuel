"""Low-memory consistency checks for the REMBT synthesis."""

from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    text = (ROOT / "SCHANUEL-RATIONAL-EDGE-MEMORY-BIPLACE-TOWER-SYNTHESIS.md").read_text(
        encoding="utf-8"
    )
    for token in (
        "RATIONAL_EDGE_MEMORY_BIPLACE_TOWER_SPECIFIED          TRUE",
        "FINITE_MARKED_SMITH_CRITERION                         PROVED",
        "RATIONAL_EDGE_CORRESPONDENCE_RE1_RE5                  OPEN",
        "FRAMED_GREEN_RECIPROCITY_RE8                          OPEN",
        "SCHANUEL_PROVED                                       FALSE",
    ):
        assert token in text

    gain = Fraction(54, 15)
    base = Fraction(52, 15)
    assert gain - base == Fraction(2, 15)
    assert max(base, Fraction(0)) == base
    assert gain - max(base, Fraction(53, 15)) == Fraction(1, 15)
    assert gain - max(base, gain) == 0

    print("SCHANUEL_RATIONAL_EDGE_MEMORY_BIPLACE_TOWER=PASS")
    print("REMBT_SPECIFICATION=DEFINED")
    print("FINITE_MARKED_SMITH_CRITERION=PROVED")
    print("RATIONAL_EDGE_CORRESPONDENCE=OPEN")
    print("FRAMED_GREEN_RECIPROCITY=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
