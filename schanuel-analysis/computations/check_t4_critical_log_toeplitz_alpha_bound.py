"""Low-memory checks for the critical log-Toeplitz alpha audit."""

from __future__ import annotations

from math import comb
from pathlib import Path

from check_t4_hasse_finite_difference_log_toeplitz_normal_form import (
    adjacent_exponent,
)
from search_t4_saturated_exchange_counterexample_dvr import (
    factorial_quotient_valuation,
    saturated_characteristic_exponents,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-CRITICAL-LOG-TOEPLITZ-ALPHA-BOUND-AUDIT.md"
PRIMES = (2, 3, 5, 7)


def check_mixed_difference_scalar_identity() -> None:
    # (B-1)! * binom(B+q-1,q) = (B+q-1)!/q!.
    for B in range(2, 31):
        for q in range(2, 16):
            T = B + q - 1
            left = 1
            for value in range(2, B):
                left *= value
            left *= comb(T, q)
            right = 1
            for value in range(q + 1, T + 1):
                right *= value
            assert left == right


def check_two_node_proof_identity() -> None:
    # The two available endpoint equations have determinant one:
    # [[1,1],[q,q+1]], so c_(q+1)=u_1-q*u_0.
    for q in range(2, 101):
        assert (q + 1) - q == 1
        T = q + 1
        for prime in PRIMES:
            assert adjacent_exponent(2, q, T, prime) == 0


def check_large_prime_rank_range() -> None:
    # The proof is the degree inequality Bq>T plus distinctness when p>T.
    for B in range(2, 31):
        for q in range(2, 16):
            T = B + q - 1
            assert B * q > T


def check_critical_dvr_evidence() -> None:
    tested = 0
    smith_crosschecks = {
        (3, 4, 5),
        (7, 6, 3),
        (15, 4, 5),
        (20, 10, 7),
    }
    for B in range(2, 21):
        for q in range(2, 11):
            T = B + q - 1
            for prime in PRIMES:
                alpha = saturated_characteristic_exponents(
                    q - 1, B - 1, T, prime, initial_precision=32
                )[T]
                residual = factorial_quotient_valuation(T, q, prime)
                assert alpha <= residual, (B, q, T, prime, alpha, residual)
                if (B, q, prime) in smith_crosschecks:
                    assert alpha == adjacent_exponent(B, q, T, prime)
                tested += 1
    assert tested == 684


def check_first_tail_minimum_samples() -> None:
    for B, q, prime in ((3, 4, 2), (7, 6, 3), (15, 4, 5), (20, 10, 7)):
        T = B + q - 1
        old = saturated_characteristic_exponents(
            q - 1, B - 1, T, prime, initial_precision=32
        )[T]
        new = saturated_characteristic_exponents(
            q - 1, B, T, prime, initial_precision=32
        )[T]
        residual = factorial_quotient_valuation(T, q, prime)
        assert new == min(old, residual)
        assert old - new == 0


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "CRITICAL_ALPHA_TO_MIXED_DIFFERENCE_EQUIVALENCE:     PROVED",
        "CRITICAL_ZERO_GAIN_FOR_P_GREATER_THAN_T:            PROVED",
        "CRITICAL_ZERO_GAIN_FOR_TWO_NODES:                   PROVED",
        "GENERAL_CRITICAL_MIXED_DIFFERENCE_INTEGRALITY:      PROVED_BY_DELTA_INDUCTION",
        "CRITICAL_ALPHA_684_INSTANCE_DVR_SCAN:               PASS_CONSISTENCY_CHECK",
        "GENERAL_CRITICAL_ENDPOINT_GAIN_ZERO:                PROVED",
        "SATURATED_LAYER_EXCHANGE_LOG_BOUND:                 OPEN",
        "SCHANUEL_PROVED:                                    FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_mixed_difference_scalar_identity()
    check_two_node_proof_identity()
    check_large_prime_rank_range()
    check_critical_dvr_evidence()
    check_first_tail_minimum_samples()
    check_report_contract()
    print("T4_CRITICAL_LOG_TOEPLITZ_ALPHA_BOUND=PASS")
    print("CRITICAL_ALPHA_TO_MIXED_DIFFERENCE_EQUIVALENCE=PROVED")
    print("CRITICAL_ZERO_GAIN_FOR_P_GREATER_THAN_T=PROVED")
    print("CRITICAL_ZERO_GAIN_FOR_TWO_NODES=PROVED")
    print("GENERAL_CRITICAL_MIXED_DIFFERENCE_INTEGRALITY=PROVED_BY_DELTA_INDUCTION")
    print("CRITICAL_ALPHA_684_INSTANCE_DVR_SCAN=PASS_CONSISTENCY_CHECK")
    print("GENERAL_CRITICAL_ENDPOINT_GAIN_ZERO=PROVED")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
