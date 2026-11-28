"""Checks for the multi-Bockstein residual annihilator audit."""

from __future__ import annotations

from math import ceil
from pathlib import Path

from check_t4_smallprime_hasse_residual_reduction import (
    local_determinantal_exponent,
)
from search_t4_saturated_exchange_counterexample_dvr import (
    factorial_quotient_valuation,
    primes_through,
    saturated_characteristic_exponents,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-MULTIBOCKSTEIN-LCM-ANNIHILATOR-AUDIT.md"


def floor_log(value: int, prime: int) -> int:
    exponent = 0
    power = prime
    while power <= value:
        exponent += 1
        power *= prime
    return exponent


def ceil_log(value: int, prime: int) -> int:
    exponent = 0
    power = 1
    while power < value:
        exponent += 1
        power *= prime
    return exponent


def exact_four_values(q: int, B: int, T: int, prime: int) -> tuple[int, ...]:
    return (
        local_determinantal_exponent(q - 1, B - 1, T, prime, False),
        local_determinantal_exponent(q - 1, B - 1, T + 1, prime, False),
        local_determinantal_exponent(q - 1, B, T, prime, False),
        local_determinantal_exponent(q - 1, B, T + 1, prime, False),
    )


def residual_from_four_values(
    values: tuple[int, ...], B: int, T: int, prime: int
) -> tuple[int, int, int, int]:
    alpha_old = values[1] - values[0]
    alpha_new = values[3] - values[2]
    gain = alpha_old - alpha_new
    baseline = factorial_quotient_valuation(T // B, T // (B + 1), prime)
    residual = max(0, gain - baseline)
    return alpha_old, alpha_new, gain, residual


def check_exact_multiple_bockstein_counterexample() -> None:
    q, B, prime = 9, 7, 2
    assert q >= 2 * ceil(28 / B)
    data = {}
    for T, expected_values, expected_invariants in (
        (23, (12, 17, 12, 16), (5, 4, 1, 1)),
        (27, (38, 46, 37, 44), (8, 7, 1, 1)),
    ):
        values = exact_four_values(q, B, T, prime)
        assert values == expected_values
        invariants = residual_from_four_values(values, B, T, prime)
        assert invariants == expected_invariants
        data[T] = invariants[-1]

    assert data == {23: 1, 27: 1}
    order_valuation = sum(data.values())
    exponent_valuation = max(data.values())
    assert (order_valuation, exponent_valuation) == (2, 1)
    assert prime**exponent_valuation == 2


def check_declared_lexicographic_minimality() -> None:
    first = None
    for q in range(2, 10):
        for B in range(2, 8):
            max_degree = B * (q // 2)
            for prime in primes_through(B):
                old = saturated_characteristic_exponents(
                    q - 1, B - 1, max_degree, prime
                )
                new = saturated_characteristic_exponents(
                    q - 1, B, max_degree, prime
                )
                positive = []
                for T in range(2, max_degree + 1):
                    gain = old[T] - new[T]
                    baseline = factorial_quotient_valuation(
                        T // B, T // (B + 1), prime
                    )
                    residual = max(0, gain - baseline)
                    if residual:
                        positive.append((T, residual))
                if len(positive) >= 2:
                    first = (q, B, prime, positive)
                    break
            if first:
                break
        if first:
            break
    assert first == (9, 7, 2, [(23, 1), (27, 1)])


def check_bounded_annihilator_scan() -> None:
    tested = 0
    extremal = None
    for q in range(2, 13):
        for B in range(2, 11):
            max_degree = B * (q // 2)
            for prime in primes_through(B):
                old = saturated_characteristic_exponents(
                    q - 1, B - 1, max_degree, prime
                )
                new = saturated_characteristic_exponents(
                    q - 1, B, max_degree, prime
                )
                for T in range(2, max_degree + 1):
                    gain = old[T] - new[T]
                    baseline = factorial_quotient_valuation(
                        T // B, T // (B + 1), prime
                    )
                    residual = max(0, gain - baseline)
                    assert residual <= floor_log(T, prime)
                    assert residual <= ceil_log(T, prime)
                    record = (residual, q, B, T, prime)
                    if extremal is None or record > extremal:
                        extremal = record
                    tested += 1
    assert tested == 6363
    assert extremal == (3, 12, 10, 55, 3)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "C_t=Q_t/N_t",
        "(q,B,p)=(9,7,2)",
        "diag(2,2)",
        "E_(B,p,T)=max",
        "Half-rank Newton multi-Bockstein exponent lemma",
        "finite evidence only",
    )
    for marker in required:
        assert marker in text


def main() -> None:
    check_exact_multiple_bockstein_counterexample()
    check_declared_lexicographic_minimality()
    check_bounded_annihilator_scan()
    check_report_contract()
    print("T4_MULTIBOCKSTEIN_LCM_ANNIHILATOR=PASS")
    print("UNIQUE_INCOMPLETE_BLOCK_BOCKSTEIN=FALSE")
    print("LEX_FIRST_MULTI=(q9,B7,p2,T23_and_T27)")
    print("RESIDUAL_PRESENTATION_AT_COUNTEREXAMPLE=diag(2,2)")
    print("MINIMAL_ANNIHILATOR_P_EXPONENT=MAX_RESIDUAL_NOT_SUM")
    print("BOUNDED_6363_ONE_LCM_SCAN=PASS")
    print("GENERAL_P_CEIL_ANNIHILATOR=OPEN")
    print("GENERAL_ONE_LCM_ANNIHILATOR=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
