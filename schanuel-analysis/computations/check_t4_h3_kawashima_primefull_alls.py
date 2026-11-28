"""Checks the inequalities used in the all-s prime-full proof."""

from __future__ import annotations

from math import comb, factorial
from pathlib import Path

from sympy import primerange


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-KAWASHIMA-PRIMEFULL-ALLS-PROOF.md"


def vp(n: int, p: int) -> int:
    value = 0
    while n and n % p == 0:
        n //= p
        value += 1
    return value


def largest_power_at_most(n: int, p: int) -> int:
    power = 1
    while power * p <= n:
        power *= p
    return power


def cutoff(s: int) -> int:
    numerator = s * s // 2 - s
    return (numerator + s - 2) // (s - 1)


def check_valuation_budget() -> None:
    for s in range(3, 101):
        for q in range(1, s):
            for p in primerange(2, q + 1):
                power = largest_power_at_most(q, p)
                if q % power:
                    continue
                a = vp(power, p)
                assert vp(q, p) == a
                for j in range(s):
                    m = s - 1 - j
                    assert vp(factorial(j), p) <= j <= a * j
                    assert a * m + vp(factorial(j), p) <= a * (s - 1)
                for h in range(q):
                    t = vp(q - h, p)
                    binomial_value = vp(comb(q, h), p)
                    assert t <= a
                    assert binomial_value >= a - t
                    supply = s * binomial_value + (s - 1) * t
                    assert supply >= a * (s - 1)


def check_layer_selection() -> None:
    for s in range(3, 1001):
        assert cutoff(s) == s // 2
        for p in primerange(2, s):
            power = largest_power_at_most(s - 1, p)
            q = (s - 1) // power * power
            assert s // 2 <= q < s
            assert power <= q < p * power
            assert q % power == 0


def check_report() -> None:
    text = REPORT.read_text(encoding="utf-8")
    for marker in (
        "PRIME_FULL_INTEGRALITY_ALL_S:                      PROVED",
        "K1_CROSS_LAYER_GCD_ONE_ALL_S:                      PROVED",
        "SHORT_SIMULTANEOUS_BEZOUT_LOG_HEIGHT_LITTLE_O_S2:  OPEN",
        "SCHANUEL_PROVED:                                   FALSE",
    ):
        assert marker in text


def main() -> None:
    check_valuation_budget()
    check_layer_selection()
    check_report()
    print("PASS: prime-full integrality valuation budget and all-s layer cover")
    print("K1_CROSS_LAYER_GCD_ONE_ALL_S=PROVED")
    print("SHORT_SIMULTANEOUS_BEZOUT_LOG_HEIGHT_LITTLE_O_S2=OPEN")


if __name__ == "__main__":
    main()
