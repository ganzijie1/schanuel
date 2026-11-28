"""Low-memory exact budget audit for the GESD HCIZ trace-cap no-go."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "REMBT-GESD-HCIZ-TRACE-CAP-NOGO.md"


def check_original_trace_cap() -> None:
    # With equal block multiplicities the rearrangement maximum is exact.
    for r in range(1, 7):
        for s in range(1, 8):
            x = sorted([j for j in range(s) for _ in range(r)], reverse=True)
            y = sorted([j for j in range(s) for _ in range(r)], reverse=True)
            maximum = sum(a * b for a, b in zip(x, y))
            closed_form = r * s * (s - 1) * (2 * s - 1) // 6
            assert maximum == closed_form


def check_unequal_multiplicity_cap() -> None:
    # u is omitted from both sides.  The endpoint cap is uniform in how the
    # unequal repeated blocks meet under the decreasing rearrangement.
    for r, s, R, H in ((2, 3, 3, 2), (3, 4, 2, 6), (4, 3, 6, 2), (6, 5, 3, 10)):
        n = r * s
        assert n == R * H
        x = sorted([m for m in range(R) for _ in range(H)], reverse=True)
        y = sorted([j for j in range(s) for _ in range(r)], reverse=True)
        maximum = sum(a * b for a, b in zip(x, y))
        assert maximum <= n * (R - 1) * (s - 1)
        if R > 1 and s > 1:
            assert maximum < n * R * s


def check_power_budget() -> None:
    r = Fraction(6, 5)
    s = Fraction(3, 5)
    n = r + s
    R = Fraction(33, 50)
    H = Fraction(57, 50)
    target = Fraction(52, 15)

    factorial_deficit = 2 * n
    original_trace = r + 3 * s
    redistributed_trace = n + R + s
    original_coefficient = (r - s) / 2
    redistributed_coefficient = (r - R) / 2

    assert R + H == n
    assert factorial_deficit == Fraction(18, 5)
    assert original_trace == 3
    assert redistributed_trace == Fraction(153, 50)
    assert original_coefficient == Fraction(3, 10)
    assert redistributed_coefficient == Fraction(27, 100)
    assert original_trace < redistributed_trace < target < factorial_deficit

    # Every error in (3.3) is lower-power than the deficit.
    error_powers = (
        2 * n,       # n^2, without the leading log
        n + H,       # n H log H
        s + 2 * r,   # s r^2 log r
        n + R + s,   # trace cap n R s
    )
    assert error_powers == (
        Fraction(18, 5),
        Fraction(147, 50),
        3,
        Fraction(153, 50),
    )
    assert all(power <= factorial_deficit for power in error_powers)
    assert all(power < factorial_deficit for power in error_powers[1:])


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "HCIZ_IS_HAAR_PROBABILITY_EXPECTATION:                 PROVED",
        "POSITIVE_SCHUR_SUM_TRACE_CAP:                         PROVED",
        "ORIGINAL_WINDOW_MAX_TRACE_POWER:                     3",
        "MAX_ROY_WINDOW_MAX_TRACE_POWER:                      153/50",
        "ORIGINAL_WINDOW_INVERSE_LOG_LOWER_POWER:             18/5",
        "MAX_ROY_WINDOW_INVERSE_LOG_LOWER_POWER:              18/5",
        "FULL_POSITIVE_SCHUR_CAN_REACH_52_OVER_15:             FALSE",
        "SADDLE_IMPROVEMENT_CAN_CHANGE_18_OVER_5_POWER:        FALSE",
        "HCIZ_FACTORIAL_SAME_OBJECT_CANCELLATION:              OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
        "1 <= I_n(X,Y) <= exp(M(X,Y))",
        "log(1/D) >= (27/100+o(1)) N^(18/5) log N",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_original_trace_cap()
    check_unequal_multiplicity_cap()
    check_power_budget()
    check_report_contract()
    print("REMBT_GESD_HCIZ_TRACE_CAP_NOGO=PASS")
    print("FULL_POSITIVE_SCHUR_GAIN_POWER_MAX=153/50")
    print("INVERSE_LOG_COST_POWER_LOWER_BOUND=18/5")
    print("FINAL_52_OVER_15_ALLOWANCE_REACHED=FALSE")
    print("HCIZ_FACTORIAL_SAME_OBJECT_CANCELLATION=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
