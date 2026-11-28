"""Finite arithmetic checks for the cyclic derivative/Tor criterion."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-CYCLIC-DERIVATIVE-STRICT-TOR-CRITERION.md"


def tor_exponent(source_length: int, target_length: int, scalar_order: int) -> int:
    return scalar_order + source_length - target_length


def simultaneous_strict_tor(
    source_length: int, target_length: int, scalar_order: int
) -> bool:
    return scalar_order == 0 and tor_exponent(
        source_length, target_length, scalar_order
    ) == 0


def main() -> None:
    for source_length in range(1, 8):
        for target_length in range(1, 8):
            for scalar_order in range(0, 8):
                assert simultaneous_strict_tor(
                    source_length, target_length, scalar_order
                ) == (scalar_order == 0 and source_length == target_length)

    assert simultaneous_strict_tor(4, 4, 0)
    assert not simultaneous_strict_tor(2, 1, 1)

    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "CYCLIC_DERIVATIVE_MARK_SCALAR_FORMULA: PROVED",
        "CYCLIC_DERIVATIVE_TOR_SCALAR_FORMULA: PROVED",
        "STRICT_MARK_AND_TOR_IFF_EQUAL_LENGTH_UNIT_SCALAR: PROVED",
        "ADJACENT_Z16_EDGE_SATISFIES_CRITERION: TRUE",
        "PAIR_20_21_SATISFIES_CRITERION: FALSE",
        "INFINITE_CONCATENATED_UNIT_DERIVATIVE_CHAIN: OPEN",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text

    print("REMBT_CYCLIC_DERIVATIVE_STRICT_TOR=PASS")
    print("STRICT_MARK_AND_TOR=EQUAL_LENGTH_PLUS_UNIT_SCALAR")
    print("INFINITE_CONCATENATED_UNIT_DERIVATIVE_CHAIN=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
