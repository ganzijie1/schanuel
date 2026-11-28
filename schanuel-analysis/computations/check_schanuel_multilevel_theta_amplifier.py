from __future__ import annotations

from pathlib import Path
from math import isqrt


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "SCHANUEL-MULTILEVEL-THETA-MULTIPLICITY-AMPLIFIER.md"


def check_contract(text: str) -> None:
    required = [
        "TMA-1 Seed",
        "TMA-2 Chain",
        "TMA-3 Label preservation",
        "TMA-4 Nonvanishing",
        "TMA-5 Arithmetic gain",
        "TMA-6 Cost",
        "TMA-7 Return identity",
        "TMA-8 Active consumer",
        "Schanuel theorem                                       NOT PROVED",
        "x <= m^2 <= 4x",
        "Gain_N - Cost_N - product_formula_budget_N -> +infinity",
    ]
    missing = [item for item in required if item not in text]
    assert not missing, f"missing contract fields: {missing}"


def check_square_root_amplification() -> None:
    # For every positive integer x, m = ceil(sqrt(x)) satisfies x <= m^2 <= 4x.
    # Hence m * remainder <= error implies remainder <= error / sqrt(x).
    for x in range(1, 100_001):
        m = isqrt(x)
        if m * m < x:
            m += 1
        assert x <= m * m <= 4 * x
        # Integer cross multiplication for the normalized inequality 1/m <= 1/sqrt(x).
        assert m * m >= x


def main() -> None:
    text = DOC.read_text(encoding="utf-8")
    check_contract(text)
    check_square_root_amplification()
    print("PASS: typed theta amplifier contract and square-root scaling")


if __name__ == "__main__":
    main()

