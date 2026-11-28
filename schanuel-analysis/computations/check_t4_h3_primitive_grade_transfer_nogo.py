"""Low-memory checks for the primitive-grade transfer no-go."""

from __future__ import annotations

from math import gcd, pi
from pathlib import Path

import mpmath as mp


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "T4-H3-PRIMITIVE-GRADE-TRANSFER-NOGO-AUDIT.md"


def check_exact_finite_fourier_counterexample() -> None:
    q = 5
    # W_a has Fourier coefficients c_0=2, c_2=c_(-2)=1.
    coefficients = [2, 0, 1, 1, 0]
    phi = [q * coefficients[(-ell) % q] for ell in range(q)]
    assert phi == [10, 0, 5, 5, 0]
    assert phi[1] == 0
    assert max(phi[ell] for ell in range(q) if gcd(ell, q) == 1) == 5

    # Parseval is checked exactly through Fourier orthogonality.
    sum_phi_squared = sum(value * value for value in phi)
    sum_w_squared_times_q = q * q * sum(value * value for value in coefficients)
    assert sum_phi_squared == sum_w_squared_times_q == 150

    # W_a=4 cos^2(2 pi a/5), so all physical layer masses are nonnegative.
    for residue in range(q):
        weight = 4 * mp.cos(2 * mp.pi * residue / q) ** 2
        assert weight >= 0


def poisson_theta_grade(x: mp.mpf, ell: int, cutoff: int = 8) -> mp.mpf:
    # q=5 and alpha(n)=2n/5.  The Poisson form is positive and converges
    # extremely rapidly for the small x used in the audit.
    shift = mp.mpf(2 * ell) / 5
    return sum(
        mp.exp(-mp.pi * (integer + shift) ** 2 / x**2)
        for integer in range(-cutoff, cutoff + 1)
    ) / x


def check_heat_kernel_exponential_separation() -> None:
    mp.mp.dps = 100
    target = -3 * mp.pi / 25
    previous_error = None
    for scale in (3, 4, 5, 6, 8, 10):
        x = mp.mpf(1) / scale
        first = poisson_theta_grade(x, 1)
        primitive = [
            poisson_theta_grade(x, ell)
            for ell in range(1, 5)
            if gcd(ell, 5) == 1
        ]
        maximum = max(primitive)
        assert first > 0 and maximum > 0
        normalized_log = mp.log(first / maximum) / scale**2
        error = abs(normalized_log - target)
        if previous_error is not None:
            assert error <= previous_error + mp.mpf("1e-40")
        previous_error = error
    assert previous_error < mp.mpf("1e-6")


def check_report_contract() -> None:
    text = REPORT.read_text(encoding="utf-8")
    markers = (
        "PARSEVAL_PRIMITIVE_GRADE_TRANSFER:                   FALSE",
        "POSITIVE_DEFINITE_PRIMITIVE_GRADE_TRANSFER:          FALSE",
        "STRICTLY_POSITIVE_THETA_GRADE_TRANSFER:              FALSE",
        "HEAT_KERNEL_PRIMITIVE_GRADE_TRANSFER_SUBEXP:         FALSE",
        "FIXED_PHASE_ORDER_COUNTEREXAMPLE:                    q_EQUALS_5",
        "CONFLUENT_ENDPOINT_NORM_PHASE_COMPATIBILITY:         REQUIRED_OPEN",
        "ENDPOINT_PHASE_WEIGHTED_THETA_CVP:                   OPEN",
        "SCHANUEL_PROVED:                                     FALSE",
    )
    for marker in markers:
        assert marker in text, marker


def main() -> None:
    check_exact_finite_fourier_counterexample()
    check_heat_kernel_exponential_separation()
    check_report_contract()
    print("PASS: primitive-grade transfer abstract no-go")
    print("fixed q=5 heat kernel has exp(-3*pi*s^2/25+O(1)) grade loss")
    print("confluent norm-phase compatibility remains OPEN")
    print("SCHANUEL_PROVED=False")


if __name__ == "__main__":
    main()
