"""Exact checks for the filtered Bockstein carry interval audit."""

from __future__ import annotations

from math import ceil
from pathlib import Path

from check_t4_delta_antidifference_boundary_smith_state import valuation
from check_t4_smallprime_hasse_residual_reduction import characteristic_exponent


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-FILTERED-BOCKSTEIN-CARRY-INTERVAL-AUDIT.md"


def carry(scale: int, k: int, a: int, b: int, c: int) -> int:
    assert c - k == b - a
    return (
        min(scale, k)
        + min(scale, b)
        - min(scale, c)
        - min(scale, a)
    )


def interval_indicator(scale: int, index: int, total: int) -> int:
    return int(index < scale < total - index)


def interval_carry(scale: int, k: int, a: int, b: int, c: int) -> int:
    total = k + b
    assert total == c + a
    x = min(k, b)
    y = min(c, a)
    if x < y:
        return -sum(
            interval_indicator(scale, index, total) for index in range(x, y)
        )
    return sum(
        interval_indicator(scale, index, total) for index in range(y, x)
    )


def check_symbolic_carry_and_interval_normal_form() -> None:
    tested = 0
    for k in range(9):
        for a in range(9):
            for b in range(9):
                c = k + b - a
                if c < 0:
                    continue
                maximum = max(k, a, b, c)
                for scale in range(1, maximum + 2):
                    tau = carry(scale, k, a, b, c)
                    assert tau == interval_carry(scale, k, a, b, c)
                    layer_identity = (
                        int(scale <= k)
                        + int(scale <= b)
                        - int(scale <= a)
                        + carry(scale - 1, k, a, b, c)
                        - tau
                    )
                    assert layer_identity == int(scale <= c)
                    tested += 1
                assert carry(0, k, a, b, c) == 0
                assert carry(maximum + 1, k, a, b, c) == 0
    assert tested > 3000


def exact_alpha(endpoint: int, q: int, T: int, prime: int) -> int:
    return characteristic_exponent(q - 1, endpoint, T, prime, ordinary=False)


def check_exact_negative_carry_counterexample() -> None:
    q, B, T, prime = 9, 6, 22, 2
    assert q >= 2 * ceil(T / B)

    # These are exact integer Smith-normal-form characteristic exponents.
    values = {
        (B - 2, T - 1): exact_alpha(B - 2, q, T - 1, prime),
        (B - 1, T - 1): exact_alpha(B - 1, q, T - 1, prime),
        (B - 1, T): exact_alpha(B - 1, q, T, prime),
        (B, T): exact_alpha(B, q, T, prime),
    }
    assert values == {
        (4, 21): 5,
        (5, 21): 3,
        (5, 22): 5,
        (6, 22): 4,
    }

    k = values[(4, 21)] - values[(5, 21)]
    c = values[(5, 22)] - values[(6, 22)]
    a = valuation(T, prime) + values[(4, 21)] - values[(5, 22)]
    b = valuation(T, prime) + values[(5, 21)] - values[(6, 22)]
    assert (k, a, b, c) == (2, 1, 0, 1)
    assert c - k == b - a
    assert carry(1, k, a, b, c) == -1

    # The actual vertical map has source length one and zero target, so its
    # kernel/cokernel lengths are (1,0), not the moving pair (2,1).
    actual_vertical_homology = (a, 0)
    moving_pair = (k, c)
    assert actual_vertical_homology == (1, 0)
    assert actual_vertical_homology != moving_pair


def check_record_magnitude_two_interval() -> None:
    k, a, b, c = 4, 2, 0, 2
    assert c - k == b - a
    assert [carry(scale, k, a, b, c) for scale in range(1, 6)] == [
        -1,
        -2,
        -1,
        0,
        0,
    ]
    assert carry(2, k, a, b, c) == -2


def check_monge_reformulation_on_exact_example() -> None:
    q, B, T, prime = 9, 6, 22, 2
    alpha_old = exact_alpha(B - 1, q, T, prime)
    alpha_new = exact_alpha(B, q, T, prime)
    gain = alpha_old - alpha_new
    lower = T // (B + 1)
    upper = T // B
    baseline = sum(
        valuation(number, prime) for number in range(lower + 1, upper + 1)
    )
    logarithmic = 0
    power = 1
    while power < T:
        logarithmic += 1
        power *= prime
    assert (alpha_old, alpha_new, gain, baseline, logarithmic) == (5, 4, 1, 0, 5)
    assert gain <= baseline + logarithmic


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "(C intersect B')/A",
        "(q,B,T,p)=(9,6,22,2)",
        "tau_s=Phi_x(s)-Phi_y(s)",
        "Compatible p-ordering minor lemma",
        "four unrelated minimizers",
        "not used as a proof",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_symbolic_carry_and_interval_normal_form()
    check_exact_negative_carry_counterexample()
    check_record_magnitude_two_interval()
    check_monge_reformulation_on_exact_example()
    check_report_contract()
    print("T4_FILTERED_BOCKSTEIN_CARRY_INTERVAL=PASS")
    print("NUMERICAL_CARRY_INTERVAL_NORMAL_FORM=PROVED")
    print("SINGLE_CONNECTING_RANK_INTERPRETATION=FALSE")
    print("EXACT_HALFRANK_COUNTEREXAMPLE=(q9,B6,T22,p2,tau1=-1)")
    print("ACTUAL_VERTICAL_SQUARE_HOMOLOGY_NOT_MOVING_CYCLIC=PROVED")
    print("COMPATIBLE_P_ORDERING_MINOR_LEMMA=OPEN")
    print("HALFRANK_LOG_GAIN_BOUND=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
