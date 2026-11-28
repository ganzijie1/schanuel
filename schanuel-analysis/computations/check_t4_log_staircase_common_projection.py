"""Checks for the log-staircase common-projection audit."""

from __future__ import annotations

from math import comb
from pathlib import Path

import sympy as sp

from search_t4_saturated_exchange_counterexample_dvr import (
    factorial_quotient_valuation,
    primes_through,
    saturated_characteristic_exponents,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-LOG-STAIRCASE-COMMON-PROJECTION-AUDIT.md"


def hasse_jet(poly: sp.Expr, order: int, node: int, x: sp.Symbol) -> sp.Expr:
    return sp.diff(poly, x, order).subs(x, node) / sp.factorial(order)


def forward_difference(poly: sp.Expr, power: int, x: sp.Symbol) -> sp.Expr:
    result = poly
    for _ in range(power):
        result = sp.expand(result.subs(x, x + 1) - result)
    return result


def floor_log(value: int, prime: int) -> int:
    exponent = 0
    power = prime
    while power <= value:
        exponent += 1
        power *= prime
    return exponent


def check_vanishing_factor_and_degree_obstruction() -> None:
    x = sp.symbols("x")
    tested = 0
    for nodes in range(2, 8):
        for q in range(2, 7):
            for lost in range(1, nodes):
                factor = sp.prod(
                    (x - node) ** q for node in range(nodes - lost, nodes)
                )
                assert sp.degree(factor, x) == lost * q
                for node in range(nodes - lost, nodes):
                    for order in range(q):
                        assert hasse_jet(factor, order, node, x) == 0

                cutoff = nodes * (q // 2) + 3
                generic_degree = cutoff - lost + lost * q
                assert generic_degree == cutoff + lost * (q - 1)
                assert generic_degree > cutoff
                tested += 1
    assert tested == sum(nodes - 1 for nodes in range(2, 8)) * 5


def check_minimal_halfrank_failure() -> None:
    x = sp.symbols("x")
    nodes, q, cutoff, lost = 2, 2, 1, 1
    poly = x
    difference = forward_difference(poly, lost, x)
    restoration = (x - (nodes - 1)) ** q * difference
    assert difference == 1
    assert sp.degree(restoration, x) == 2 > cutoff
    assert q == 2 * ((cutoff + nodes - 1) // nodes)
    for order in range(q):
        assert hasse_jet(restoration, order, nodes - 1, x) == 0


def check_translation_cardinality_obstruction() -> None:
    for nodes in range(2, 20):
        target = set(range(nodes))
        for lost in range(1, nodes):
            for shift in range(-nodes, 2 * nodes + 1):
                translated = set(range(shift, shift + nodes - lost))
                assert not target.issubset(translated)


def check_difference_escape_formula() -> None:
    x = sp.symbols("x")
    poly = 7 * x**11 - 3 * x**8 + 5 * x**3 - 2
    tested = 0
    for power in range(1, 6):
        difference = forward_difference(poly, power, x)
        assert sp.degree(difference, x) <= sp.degree(poly, x) - power
        for node in range(6 - power):
            for order in range(4):
                expected = sum(
                    (-1) ** (power - shift)
                    * comb(power, shift)
                    * hasse_jet(poly, order, node + shift, x)
                    for shift in range(power + 1)
                )
                assert sp.expand(hasse_jet(difference, order, node, x) - expected) == 0
                tested += 1
    assert tested == 60


def check_expanded_no_counterexample_scan() -> None:
    tested = 0
    for q in range(13, 18):
        for nodes in range(2, 11):
            max_degree = nodes * (q // 2)
            for prime in primes_through(nodes):
                old = saturated_characteristic_exponents(
                    q - 1, nodes - 1, max_degree, prime
                )
                new = saturated_characteristic_exponents(
                    q - 1, nodes, max_degree, prime
                )
                for degree in range(2, max_degree + 1):
                    gain = old[degree] - new[degree]
                    baseline = factorial_quotient_valuation(
                        degree // nodes, degree // (nodes + 1), prime
                    )
                    margin = baseline + floor_log(degree, prime) - gain
                    assert margin >= 0, (q, nodes, degree, prime, gain, baseline)
                    tested += 1
    assert tested == 6525


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "E_k(T)=I_(B-k)^q(T-k)/I_B^q(T-k)",
        "pi_k:E_k(T) -> C_T",
        "V_(B,k)(x)=product_(a=B-k)^(B-1) (x-a)^q",
        "T+k(q-1)>T",
        "6525",
        "SATURATED_COMMON_PROJECTION: OPEN",
        "SCHANUEL_PROVED: FALSE",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_vanishing_factor_and_degree_obstruction()
    check_minimal_halfrank_failure()
    check_translation_cardinality_obstruction()
    check_difference_escape_formula()
    check_expanded_no_counterexample_scan()
    check_report_contract()
    print("T4_LOG_STAIRCASE_COMMON_PROJECTION=PASS")
    print("TRANSLATION_ONLY_RESTORATION=IMPOSSIBLE")
    print("UNIVERSAL_MULTIPLIER_CUTOFF_RESTORATION=IMPOSSIBLE_FOR_Q_GT_1")
    print("EXPANDED_SCAN_Q_13_TO_17=NO_COUNTEREXAMPLE_6525_INSTANCES")
    print("SATURATED_COMMON_PROJECTION=OPEN")
    print("GENERAL_ONE_LCM_ANNIHILATOR=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
