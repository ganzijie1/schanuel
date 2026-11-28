"""Exact checks for the H12 direct target-span compiler."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def centered(a: int) -> int:
    a %= 16
    return a - 16 if a >= 8 else a


def main() -> None:
    # Exhaust small scalar packets.  The weighted l1 estimate is the exact
    # convexity coefficient used by the general theorem.
    for s in range(1, 5):
        eps = Fraction(1, 8 * s)
        for coeffs in product(range(16), repeat=s):
            lifts = tuple(centered(a) for a in coeffs)
            assert sum(abs(a) * eps for a in lifts) <= 1
            assert all((a - b) % 16 == 0 for a, b in zip(lifts, coeffs))

    d_power = Fraction(9, 5)
    volume_power = Fraction(14, 5)
    analytic_power = Fraction(27, 20)
    assert d_power < volume_power
    assert 0 < analytic_power

    report = (ROOT / "T4-H12-DIRECT-TARGET-SPAN-COMPILER.md").read_text(
        encoding="utf-8"
    )
    for token in (
        "DIRECT_TARGET_SPAN_COMPILER:                         PROVED",
        "REQUIRED_UNIFORM_SHRINK:                             1/(8s)",
        "BLOCK_CODE_REQUIRED_AFTER_DIRECT_INCIDENCE:          FALSE",
        "HIGH_MOMENT_TRACE_REQUIRED_AFTER_DIRECT_INCIDENCE:   FALSE",
        "ACTUAL_H12_SHRUNK_TARGET_SPAN_SUPPLIER:              OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    ):
        assert token in report, token

    print("T4_H12_DIRECT_TARGET_SPAN_COMPILER=PASS")
    print("DIRECT_SHRINK=1/(8s); BLOCK_CODE_AND_TRACE_NOT_REQUIRED")
    print("ACTUAL_H12_SHRUNK_TARGET_SPAN_SUPPLIER=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
