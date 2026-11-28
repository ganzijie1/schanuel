"""Checks for the half-rank moving-cyclic scale-layer audit."""

from __future__ import annotations

from math import ceil
from pathlib import Path

from check_t4_delta_antidifference_boundary_smith_state import (
    alpha,
    epsilon,
    floor_log,
    valuation,
)
from search_t4_saturated_exchange_counterexample_dvr import (
    factorial_quotient_valuation,
    primes_through,
    saturated_characteristic_exponents,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-HALFRANK-MOVING-CYCLIC-SCALE-LAYER-AUDIT.md"


def smith_layer(exponents: tuple[int, ...], scale: int) -> int:
    return sum(exponent >= scale for exponent in exponents)


def cyclic_layer(length: int, scale: int) -> int:
    return int(scale <= length)


def factorial_layer(B: int, T: int, prime: int, scale: int) -> int:
    power = prime**scale
    return (T // B) // power - (T // (B + 1)) // power


def local_scale_correction(
    B: int, T: int, prime: int, scale: int, epsilon_old: int, epsilon_new: int
) -> int:
    return (
        cyclic_layer(epsilon_new, scale)
        - cyclic_layer(epsilon_old, scale)
        + factorial_layer(B - 1, T - 1, prime, scale)
        - factorial_layer(B, T, prime, scale)
    )


def filtered_carry(
    scale: int, gain: int, previous_gain: int, epsilon_new: int, epsilon_old: int
) -> int:
    return (
        min(scale, previous_gain)
        + min(scale, epsilon_new)
        - min(scale, gain)
        - min(scale, epsilon_old)
    )


def enough_scales(*values: int, prime: int) -> range:
    maximum = max(values, default=0)
    scale = 0
    power = 1
    while power <= maximum:
        scale += 1
        power *= prime
    return range(1, max(maximum, scale) + 2)


def check_abstract_smith_and_cyclic_layers() -> None:
    samples = (
        (),
        (1,),
        (3,),
        (1, 2, 4),
        (2, 2, 5, 7),
    )
    for exponents in samples:
        layers = [smith_layer(exponents, scale) for scale in range(1, 10)]
        assert sum(layers) == sum(exponents)
        assert layers == sorted(layers, reverse=True)
        for scale, dimension in enumerate(layers, 1):
            assert dimension == sum(exponent >= scale for exponent in exponents)
    for length in range(10):
        assert sum(cyclic_layer(length, scale) for scale in range(1, 12)) == length


def check_legendre_and_pointwise_gain_formula() -> None:
    tested = 0
    for q in range(3, 9):
        for B in range(2, 8):
            for prime in primes_through(B):
                for T in range(2, B * (q // 2) + 1):
                    baseline = factorial_quotient_valuation(
                        T // B, T // (B + 1), prime
                    )
                    scales = enough_scales(T, prime=prime)
                    lower = T // (B + 1)
                    upper = T // B
                    for scale in scales:
                        power = prime**scale
                        assert factorial_layer(B, T, prime, scale) == sum(
                            number % power == 0
                            for number in range(lower + 1, upper + 1)
                        )
                    assert baseline == sum(
                        factorial_layer(B, T, prime, scale) for scale in scales
                    )
                    gain = alpha(B, q, T, prime) - alpha(B + 1, q, T, prime)
                    eta_by_layers = sum(
                        cyclic_layer(gain, scale)
                        - factorial_layer(B, T, prime, scale)
                        for scale in enough_scales(T, gain, prime=prime)
                    )
                    assert eta_by_layers == gain - baseline
                    tested += 1
    assert tested > 1000


def check_local_signed_scale_formula() -> None:
    tested = 0
    for q in range(3, 9):
        for B in range(2, 8):
            for prime in primes_through(B):
                for T in range(2, B * (q // 2) + 1):
                    old_defect = epsilon(B, q, T, prime)
                    new_defect = epsilon(B + 1, q, T, prime)
                    correction = (
                        new_defect
                        - old_defect
                        + factorial_quotient_valuation(
                            (T - 1) // (B - 1), (T - 1) // B, prime
                        )
                        - factorial_quotient_valuation(
                            T // B, T // (B + 1), prime
                        )
                    )
                    scales = enough_scales(
                        T, old_defect, new_defect, prime=prime
                    )
                    assert correction == sum(
                        local_scale_correction(
                            B,
                            T,
                            prime,
                            scale,
                            old_defect,
                            new_defect,
                        )
                        for scale in scales
                    )

                    gain = alpha(B, q, T, prime) - alpha(B + 1, q, T, prime)
                    previous_gain = alpha(B - 1, q, T - 1, prime) - alpha(
                        B, q, T - 1, prime
                    )
                    assert gain - previous_gain == new_defect - old_defect
                    for scale in enough_scales(
                        T, gain, previous_gain, old_defect, new_defect, prime=prime
                    ):
                        carry = filtered_carry(
                            scale, gain, previous_gain, new_defect, old_defect
                        )
                        previous_carry = filtered_carry(
                            scale - 1,
                            gain,
                            previous_gain,
                            new_defect,
                            old_defect,
                        )
                        endpoint_layer_change = cyclic_layer(
                            gain, scale
                        ) - cyclic_layer(previous_gain, scale)
                        vertical_layer_change = cyclic_layer(
                            new_defect, scale
                        ) - cyclic_layer(old_defect, scale)
                        assert endpoint_layer_change == (
                            vertical_layer_change + previous_carry - carry
                        )
                    terminal_scale = max(
                        gain, previous_gain, old_defect, new_defect
                    ) + 1
                    assert filtered_carry(
                        terminal_scale,
                        gain,
                        previous_gain,
                        new_defect,
                        old_defect,
                    ) == 0
                    eta = gain - factorial_quotient_valuation(
                        T // B, T // (B + 1), prime
                    )
                    previous_eta = previous_gain - factorial_quotient_valuation(
                        (T - 1) // (B - 1), (T - 1) // B, prime
                    )
                    assert eta == previous_eta + correction
                    tested += 1
    assert tested > 1000


def check_naive_once_positive_counterpatterns() -> None:
    # One local half-rank square already has scale multiplicity two.
    q, prime, B, T = 8, 2, 2, 7
    assert q == 2 * ceil(T / B)
    old_defect = epsilon(B, q, T, prime)
    new_defect = epsilon(B + 1, q, T, prime)
    assert (old_defect, new_defect) == (0, 0)
    assert local_scale_correction(B, T, prime, 1, old_defect, new_defect) == 2
    assert local_scale_correction(B, T, prime, 2, old_defect, new_defect) == 1

    # The same scale is positive twice on one entirely half-rank diagonal.
    q, prime, diagonal = 10, 2, 16
    observed = []
    for B in (4, 5, 6):
        T = B + diagonal
        assert q >= 2 * ceil(T / B)
        old_defect = epsilon(B, q, T, prime)
        new_defect = epsilon(B + 1, q, T, prime)
        observed.append(
            local_scale_correction(B, T, prime, 1, old_defect, new_defect)
        )
    assert observed == [1, -1, 1]


def check_vertical_once_positive_scan() -> None:
    events: dict[tuple[int, int, int, int], list[tuple[int, int]]] = {}
    tested = 0
    for q in range(3, 13):
        half = q // 2
        for B in range(2, 11):
            max_degree = B * half
            for prime in primes_through(B):
                previous = saturated_characteristic_exponents(
                    q - 1, B - 2, max_degree - 1, prime
                )
                current = saturated_characteristic_exponents(
                    q - 1, B - 1, max_degree, prime
                )
                following = saturated_characteristic_exponents(
                    q - 1, B, max_degree, prime
                )
                for T in range(2, max_degree + 1):
                    old_defect = (
                        valuation(T, prime) + previous[T - 1] - current[T]
                    )
                    new_defect = (
                        valuation(T, prime) + current[T - 1] - following[T]
                    )
                    assert old_defect >= 0 and new_defect >= 0
                    for scale in range(old_defect + 1, new_defect + 1):
                        key = (q, prime, T - B, scale)
                        events.setdefault(key, []).append((B, T))
                    tested += 1

    repeats = {key: value for key, value in events.items() if len(value) > 1}
    assert tested == 6205
    assert repeats == {}


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "lambda_s(R)=#{i:a_i>=s}",
        "kappa_(B,T;s)",
        "(q,p,B,T,s)=(8,2,2,7,1)",
        "kappa_(4,20;1)=+1",
        "tau_s=min(s,g0)+min(s,e)-min(s,g)-min(s,e0)",
        "HALFRANK FILTERED-CARRY TARGET",
        "No finite scan is promoted",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_abstract_smith_and_cyclic_layers()
    check_legendre_and_pointwise_gain_formula()
    check_local_signed_scale_formula()
    check_naive_once_positive_counterpatterns()
    check_vertical_once_positive_scan()
    check_report_contract()
    print("T4_HALFRANK_MOVING_CYCLIC_SCALE_LAYER=PASS")
    print("MOD_P_POWER_SMITH_LAYER_FORMULA=PROVED")
    print("VERTICAL_CYCLIC_LAYER_INDICATOR=PROVED")
    print("GAIN_MINUS_BASELINE_SCALE_SUM=PROVED")
    print("NAIVE_SIGNED_ONCE_POSITIVE_PER_SCALE=FALSE")
    print("HALFRANK_LOCAL_COUNTERPATTERN=q8_p2_B2_T7_s1_multiplicity2")
    print("HALFRANK_REPEATED_COUNTERPATTERN=q10_p2_C16_s1_plus_minus_plus")
    print("VERTICAL_ONCE_POSITIVE_SCAN_6205=PASS")
    print("NUMERICAL_FILTERED_CARRY_FORMULA=PROVED")
    print("FILTERED_BOCKSTEIN_CATEGORICAL_CONTROL=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
