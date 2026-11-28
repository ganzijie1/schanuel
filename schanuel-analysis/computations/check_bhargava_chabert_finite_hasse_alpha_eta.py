"""Exact checks for the Bhargava--Chabert / finite-Hasse comparison audit."""

from __future__ import annotations

from math import factorial, inf
from pathlib import Path

from check_t4_smallprime_hasse_residual_reduction import (
    characteristic_exponent,
    local_determinantal_exponent,
    valuation,
)
from search_t4_saturated_exchange_counterexample_dvr import (
    factorial_quotient_valuation,
    saturated_characteristic_exponents,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "BHARGAVA-CHABERT-FINITE-HASSE-ALPHA-ETA-AUDIT.md"


def removed_valuation(left: int, right: int, prime: int) -> int | float:
    difference = abs(left - right)
    if difference == 0:
        return inf
    return valuation(difference, prime)


def finite_removed_exponents(
    node_count: int, removed: int, max_degree: int, prime: int
) -> list[int]:
    """Compute one r-removed ordering and its characteristic exponents.

    At stage n, remove the r largest valuations from the n differences;
    equivalently sum the n-r smallest.  Bhargava's theorem makes the resulting
    exponent independent of tie choices.  The deterministic tie rule here is
    only for reproducibility.
    """

    initial_length = min(removed + 1, max_degree + 1)
    sequence = [index % node_count for index in range(initial_length)]
    exponents = [0] * initial_length
    while len(sequence) <= max_degree:
        degree = len(sequence)
        candidates = []
        for node in range(node_count):
            values = sorted(
                removed_valuation(node, old_node, prime) for old_node in sequence
            )
            exponent = sum(values[: degree - removed])
            candidates.append((exponent, node))
        exponent, node = min(candidates)
        assert exponent != inf
        sequence.append(node)
        exponents.append(int(exponent))
    return exponents


def johnson_zp_exponent(removed: int, degree: int, prime: int) -> int:
    if degree < removed or removed == 0:
        # The audit only uses removed>0.  The r=0 case is the usual p-ordering.
        return 0
    level = 0
    power = 1
    while removed * power * prime <= degree:
        power *= prime
        level += 1
    return sum(degree // (prime**k) for k in range(1, level + 1)) - removed * level


def hasse_alpha(q: int, node_count: int, degree: int, prime: int) -> int:
    return saturated_characteristic_exponents(
        q - 1, node_count - 1, degree, prime
    )[degree]


def endpoint_data(q: int, nodes: int, degree: int, prime: int):
    old = hasse_alpha(q, nodes, degree, prime)
    augmented = hasse_alpha(q, nodes + 1, degree, prime)
    gain = old - augmented
    baseline = factorial_quotient_valuation(
        degree // nodes, degree // (nodes + 1), prime
    )
    return old, augmented, gain, baseline, max(0, gain - baseline)


def check_exact_determinantal_formula() -> None:
    samples = ((4, 3, 8, 2), (4, 4, 13, 3), (8, 7, 16, 2))
    for q, nodes, degree, prime in samples:
        delta_next = local_determinantal_exponent(
            q - 1, nodes - 1, degree + 1, prime, ordinary=False
        )
        delta_now = local_determinantal_exponent(
            q - 1, nodes - 1, degree, prime, ordinary=False
        )
        alpha = hasse_alpha(q, nodes, degree, prime)
        assert alpha == delta_next - delta_now


def check_sandwich_and_strict_gaps() -> None:
    expected = (
        (3, 4, 8, 2, 1, 3),
        (4, 4, 13, 3, 2, 3),
        (7, 8, 16, 2, 1, 4),
    )
    for nodes, q, degree, prime, removed_expected, hasse_expected in expected:
        removed = finite_removed_exponents(nodes, q - 1, degree, prime)[degree]
        hasse = hasse_alpha(q, nodes, degree, prime)
        ordinary = characteristic_exponent(
            q - 1, nodes - 1, degree, prime, ordinary=True
        )
        assert (removed, hasse) == (removed_expected, hasse_expected)
        assert removed <= hasse <= ordinary
        assert ordinary - hasse <= valuation(factorial(q - 1), prime)
        assert johnson_zp_exponent(q - 1, degree, prime) <= removed


def check_positive_adjacent_pair() -> None:
    target = endpoint_data(20, 6, 57, 2)
    source = endpoint_data(21, 6, 58, 2)
    assert target == (16, 15, 1, 0, 1)
    assert source == (16, 14, 2, 0, 2)
    assert 20 >= 2 * ((57 + 5) // 6)
    assert 21 >= 2 * ((58 + 5) // 6)


def check_derivative_terminal_map_is_zero() -> None:
    """Check D on the actual leading-ideal endpoint quotients.

    Source M=2^-16 Z_2 / 2^-14 Z_2 and target
    M=2^-16 Z_2 / 2^-15 Z_2.  Multiplication by 58 sends the source
    numerator generator to 29*2^-15, hence into the target denominator.
    """

    target_old, target_augmented, *_ = endpoint_data(20, 6, 57, 2)
    source_old, source_augmented, *_ = endpoint_data(21, 6, 58, 2)
    multiplier_valuation = valuation(58, 2)

    # Relative to canonical old-node generators, D is divisible by 2.
    old_scalar_valuation = (
        multiplier_valuation + target_old - source_old
    )
    assert old_scalar_valuation == 1

    # D(p^-source_old) lies in p^-target_augmented Z_2 exactly when this
    # valuation is nonnegative.  Equality here shows the induced quotient map
    # is zero, not merely nonprimitive.
    into_target_denominator = (
        multiplier_valuation + target_augmented - source_old
    )
    assert into_target_denominator == 0
    assert source_old - source_augmented == 2
    assert target_old - target_augmented == 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "REMOVED_ORDERING_TO_HASSE_INCLUSION:                 PROVED",
        "HASSE_TO_ORDINARY_DERIVATIVE_INCLUSION:              PROVED",
        "BHARGAVA_EXPONENT_EQUALS_HASSE_ALPHA:                FALSE",
        "HASSE_ALPHA_DETERMINANTAL_DIVISOR_FORMULA:            PROVED",
        "HALFRANK_POSITIVE_DIAGONAL_PAIR_EXISTS:               PROVED",
        "POSITIVE_DIAGONAL_PAIRS_OCCUR_INFINITELY_OFTEN:       OPEN",
        "PAIR_20_21_DERIVATIVE_TERMINAL_MAP:                   ZERO",
        "PAIR_20_21_RE2_STRICT_TRANSPORT:                      FALSE",
        "SATURATED_LAYER_EXCHANGE_LOG_BOUND:                   OPEN",
        "SCHANUEL_PROVED:                                      FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_exact_determinantal_formula()
    check_sandwich_and_strict_gaps()
    check_positive_adjacent_pair()
    check_derivative_terminal_map_is_zero()
    check_report_contract()
    print("BHARGAVA_CHABERT_FINITE_HASSE_ALPHA_ETA_AUDIT=PASS")
    print("HALFRANK_POSITIVE_DIAGONAL_PAIR_EXISTS=PROVED")
    print("PAIR_20_21_DERIVATIVE_TERMINAL_MAP=ZERO")
    print("PAIR_20_21_RE2_STRICT_TRANSPORT=FALSE")
    print("INFINITE_POSITIVE_DIAGONAL_PAIRS=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
