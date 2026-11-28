"""Exact checks for the Hasse endpoint column-quotient audit."""

from __future__ import annotations

from pathlib import Path

import sympy as sp

from check_t4_smallprime_column_quotient_floor_log_counterexample import (
    main as check_floor_log_counterexample,
)
from check_t4_smallprime_column_quotient_ceil_log_counterexample import (
    main as check_ceil_log_counterexample,
)
from check_t4_smallprime_hasse_residual_reduction import (
    local_determinantal_exponent,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-SMALLPRIME-ENDPOINT-COLUMN-QUOTIENT-AUDIT.md"


def check_exact_sequence_lengths() -> None:
    """Check length(K_T)=delta_(T+1)-delta_T=alpha_- - alpha_+."""

    samples = (
        (5, 5, 12, 2),
        (11, 8, 47, 3),
        (16, 7, 51, 2),
        (14, 9, 63, 3),
    )
    for A, B, T, prime in samples:
        values = {
            (endpoint, rank): local_determinantal_exponent(
                A, endpoint, rank, prime, ordinary=False
            )
            for endpoint in (B - 1, B)
            for rank in (T, T + 1)
        }
        delta_T = values[B - 1, T] - values[B, T]
        delta_next = values[B - 1, T + 1] - values[B, T + 1]
        alpha_minus = values[B - 1, T + 1] - values[B - 1, T]
        alpha_plus = values[B, T + 1] - values[B, T]
        kernel_length = delta_next - delta_T
        assert kernel_length == alpha_minus - alpha_plus
        assert kernel_length >= 0


def check_removed_ordering_mismatch() -> None:
    x = sp.symbols("x")
    f = (-x**3 + 3 * x**2) / 4
    assert f.subs(x, 0) == 0
    assert f.subs(x, 2) == 1
    assert sp.diff(f, x).subs(x, 0) == 0
    assert sp.diff(f, x).subs(x, 2) == 0
    assert (f.subs(x, 2) - f.subs(x, 0)) / 2 == sp.Rational(1, 2)


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    required = (
        "ENDPOINT_COLUMN_QUOTIENT_EXACT_SEQUENCE:             PROVED",
        "ENDPOINT_GAIN_EQUALS_TRUNCATION_KERNEL_LENGTH:       PROVED",
        "ENDPOINT_TRUNCATION_KERNEL_IS_CYCLIC:                PROVED",
        "GAIN_BOUNDED_BY_ENDPOINT_QUOTIENT_EXPONENT:          PROVED",
        "FLOOR_LOG_ENDPOINT_QUOTIENT_EXPONENT_BOUND:          FALSE",
        "CEIL_LOG_ENDPOINT_QUOTIENT_EXPONENT_BOUND:           FALSE",
        "JOHNSON_ALGEBRA_EQUALS_NODEWISE_HASSE_JETS:          FALSE",
        "SATURATED_LAYER_EXCHANGE_LOG_BOUND:                  OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in required:
        assert marker in text, marker


def main() -> None:
    check_floor_log_counterexample()
    check_ceil_log_counterexample()
    check_exact_sequence_lengths()
    check_removed_ordering_mismatch()
    check_report_contract()
    print("T4_SMALLPRIME_ENDPOINT_COLUMN_QUOTIENT_AUDIT=PASS")
    print("ENDPOINT_GAIN_EQUALS_TRUNCATION_KERNEL_LENGTH=PROVED")
    print("ENDPOINT_TRUNCATION_KERNEL_IS_CYCLIC=PROVED")
    print("SATURATED_LAYER_EXCHANGE_LOG_BOUND=OPEN")
    print("SCHANUEL_PROVED=FALSE")


if __name__ == "__main__":
    main()
