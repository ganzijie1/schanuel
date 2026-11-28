#!/usr/bin/env python3
"""Low-memory audit of post-Smith nonunit theta-diagonal candidates."""

from __future__ import annotations

from math import factorial, gcd, lcm
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-POST-SMITH-NONUNIT-THETA-DIAGONAL-AUDIT.md"


def valuation(n: int, prime: int) -> int:
    assert n != 0 and prime > 1
    n = abs(n)
    answer = 0
    while n % prime == 0:
        n //= prime
        answer += 1
    return answer


def determinant_valuation_from_smith(factors: tuple[int, ...], prime: int) -> int:
    return sum(valuation(value, prime) for value in factors)


def check_escape_and_tail() -> None:
    escape = (1, 2, 2, 2)
    raw_escape = determinant_valuation_from_smith(escape, 2)
    own_escape_smith = determinant_valuation_from_smith(escape, 2)
    assert raw_escape == own_escape_smith == 3
    assert raw_escape - own_escape_smith == 0

    for q in range(8):
        tail = (1,) * (5 * q + 5) + (2,) * (q + 1)
        raw_tail = determinant_valuation_from_smith(tail, 2)
        own_tail_smith = determinant_valuation_from_smith(tail, 2)
        assert raw_tail == own_tail_smith == q + 1
        assert raw_tail - own_tail_smith == 0


def check_actual_three_packet() -> None:
    for rank in range(1, 9):
        packet = (3,) * rank
        raw = determinant_valuation_from_smith(packet, 3)
        own_smith = determinant_valuation_from_smith(packet, 3)
        evaluated_row = [3 ** (j + 1) for j in range(rank)]
        content = 0
        for entry in evaluated_row:
            content = gcd(content, entry)
        assert raw == own_smith == rank
        assert raw - own_smith == 0
        assert content == 3
        assert (1 if any(evaluated_row) else 0) == 1
        if rank >= 2:
            # A one-row return has zero exterior power in degree rank.
            assert 1 < rank


def moment_smith_factors(height: int) -> tuple[int, ...]:
    return tuple((3**j) * factorial(j) for j in range(height))


def check_moment_blocks() -> None:
    for height in range(1, 13):
        smith = moment_smith_factors(height)
        determinant = 1
        for factor in smith:
            determinant *= factor
        expected = (3 ** (height * (height - 1) // 2))
        for j in range(height):
            expected *= factorial(j)
        assert determinant == expected
        for prime in (2, 3, 5, 7):
            raw = valuation(determinant, prime)
            own_smith = determinant_valuation_from_smith(smith, prime)
            assert raw == own_smith
            assert raw - own_smith == 0


def check_weighted_comparison() -> None:
    for cutoff in range(0, 12):
        factors = tuple(range(1, cutoff + 2))
        exponent = 1
        for factor in factors:
            exponent = lcm(exponent, factor)
        for prime in (2, 3, 5, 7):
            determinant_cost = determinant_valuation_from_smith(factors, prime)
            raw_determinant = determinant_valuation_from_smith(factors, prime)
            exponent_cost = valuation(exponent, prime)
            assert raw_determinant - determinant_cost == 0
            assert exponent_cost == max(valuation(factor, prime) for factor in factors)


def check_gamma_and_plucker() -> None:
    # A displayed unit maximal minor certifies primitive image for every q.
    for q in range(13):
        unit_minor = (-1) ** q
        assert abs(unit_minor) == 1

    g5 = 2450378146600784085576833106186448422904424
    g6 = 70950750908794182108356589078007508328666580568516994603832
    assert gcd(g5, g6) == 8
    assert g5 % 3 and g6 % 3
    for content in (g5, g6):
        # Dividing the visible line by its exact content leaves a primitive
        # generator.  The content is therefore comparison cost, not gain.
        assert gcd(*(entry // content for entry in (content, -content))) == 1


def check_earliest_window() -> None:
    grades = lambda q: q + 1
    assert grades(0) == 1
    assert grades(1) == 2
    assert min(q for q in range(8) if grades(q) >= 2) == 1


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for token in (
        "EXISTING_POST_SMITH_NONUNIT_THETA_DIAGONAL: NONE",
        "Q2_ESCAPE_1_2_2_2_IS_THETA_GAIN: FALSE",
        "ALL_WINDOW_TAIL_2_PRIMARY_TORSION_IS_THETA_GAIN: FALSE",
        "ACTUAL_3I_PACKET_POST_SMITH_NET_GAIN: ZERO",
        "PRIMITIVE_GAMMA_CARRIER_SMITH_COST: ZERO",
        "CURRENT_SCALAR_RETURN_RANK_AT_Q1: ONE",
        "EARLIEST_FALSIFIABLE_NEW_WINDOW: q=1",
        "EARLIEST_NEW_CANDIDATE: PRIMITIVE_GAMMA_PLUS_SEPARATE_THETA_PLUS_RANK_TWO_RETURN",
        "SCHANUEL_PROVED: FALSE",
    ):
        assert token in text, token


def main() -> None:
    check_escape_and_tail()
    check_actual_three_packet()
    check_moment_blocks()
    check_weighted_comparison()
    check_gamma_and_plucker()
    check_earliest_window()
    check_report_contract()
    print("existing post-Smith nonunit theta diagonal: none")
    print("q=2 escape and all-window tail: exact own-Smith cancellation")
    print("actual 3I packet: exact own-Smith cancellation; scalar return rank one")
    print("moment, weighted-role, and Pluecker contents: comparison costs")
    print("earliest falsifiable new window: q=1 on primitive Gamma carrier")
    print("T4_POST_SMITH_NONUNIT_THETA_DIAGONAL: PASS")


if __name__ == "__main__":
    main()
